"""Verifica imagem local, usuário do processo e persistência após reinício. Sem serviços externos."""
import http.cookiejar
import json
import re
import subprocess
import tempfile
import time
import urllib.parse
import urllib.request
import uuid
from pathlib import Path

nome='moeda-qa-'+uuid.uuid4().hex[:10]
volume=nome+'-dados'

def docker(*args):
    return subprocess.check_output(['docker',*args],text=True,stderr=subprocess.STDOUT).strip()

with tempfile.TemporaryDirectory(prefix='lab05-container-') as pasta:
    env=Path(pasta)/'teste.env'
    env.write_text('\n'.join([
        'SPRING_PROFILES_ACTIVE=prod,demo','DB_URL=jdbc:h2:file:/app/dados/moeda','DB_USER=sa','DB_PASSWORD=teste-isolado',
        'SMTP_HOST=127.0.0.1','SMTP_USER=teste','SMTP_PASSWORD=teste','SMTP_FROM=moeda@teste.local','JOBS_ATIVOS=false',
        'DEMO_PROFESSOR_EMAIL=professor@container.local','DEMO_PROFESSOR_PASSWORD=ProfessorIsolado123!'
    ]))
    env.chmod(0o600)
    docker('volume','create',volume)
    try:
        docker('run','-d','--name',nome,'-p','127.0.0.1::8080','--env-file',str(env),'-v',volume+':/app/dados','moeda-estudantil:lab05')
        porta=docker('port',nome,'8080/tcp').rsplit(':',1)[1]
        base='http://127.0.0.1:'+porta
        jar=http.cookiejar.CookieJar()
        class CookieLocal(http.cookiejar.DefaultCookiePolicy):
            def return_ok_secure(self,cookie,request):
                # Apenas esta conexão de teste é HTTP; a UI pública continua exigindo HTTPS.
                return request.host.startswith('127.0.0.1:') or super().return_ok_secure(cookie,request)
        jar.set_policy(CookieLocal())
        op=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))

        def request(path,fields=None,page=None):
            if fields is not None:
                fields=dict(fields,_csrf=re.search(r'name="_csrf"[^>]*value="([^"]+)"',page).group(1))
            response=op.open(base+path,None if fields is None else urllib.parse.urlencode(fields).encode(),timeout=5)
            body=response.read().decode()
            return body,response.headers

        def esperar():
            for _ in range(90):
                try:return request('/entrar')
                except Exception:time.sleep(.5)
            raise RuntimeError('Container não ficou pronto')

        _,headers=esperar()
        assert 'Secure' in headers.get('Set-Cookie','')
        page,_=request('/empresas/novo')
        result,_=request('/empresas',dict(nome='Empresa Persistida QA',email='empresa@container.local',senha='EmpresaIsolada123!'),page)
        assert 'Conta criada' in result
        # Não depende de nova execução de useradd nem do usuário do docker exec: lê o processo Java PID 1.
        status=docker('exec',nome,'cat','/proc/1/status')
        uid=re.search(r'^Uid:\s+(\d+)',status,re.M).group(1)
        assert uid=='10001',uid
        assert 'moeda.mv.db' in docker('exec',nome,'ls','/app/dados')
        docker('restart',nome)
        # O Docker pode reatribuir a porta efêmera ao reiniciar o container.
        porta=docker('port',nome,'8080/tcp').rsplit(':',1)[1]
        base='http://127.0.0.1:'+porta
        jar.clear();esperar()
        page,_=request('/entrar')
        request('/entrar',dict(username='empresa@container.local',password='EmpresaIsolada123!'),page)
        painel,_=request('/painel')
        assert 'Empresa Persistida QA' in painel
        print(json.dumps(dict(status='PASS',http=200,cookieSeguro=True,javaUid=uid,persistenciaAposReinicio=True)))
    except Exception:
        print(docker('logs',nome,'--tail','25'))
        raise
    finally:
        subprocess.run(['docker','rm','-f',nome],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        subprocess.run(['docker','volume','rm',volume],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
