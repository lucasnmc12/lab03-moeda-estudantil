"""Lê apenas os emails da demonstração autorizada, sem expor credenciais."""
import base64
import json
import os
import shutil
import subprocess
import tempfile
import urllib.error
import urllib.parse
import urllib.request
from email import policy
from email.parser import BytesParser
from pathlib import Path

root=Path(__file__).resolve().parents[1]
cred=json.loads((root/'dados/railway-lab05-segredos.json').read_text())
fluxo=json.loads((root/'dados/lab05-nuvem-http.json').read_text())
assert cred['project']=='05d016e7-b7a2-4f18-950e-4b4be56dfc6f'
base='https://mailpit-production-91270e94.up.railway.app'
try:
    urllib.request.urlopen(base+'/api/v1/messages',timeout=15)
    raise AssertionError('Caixa não exige autenticação')
except urllib.error.HTTPError as error:
    assert error.code==401
auth=base64.b64encode((cred['caixaUsuario']+':'+cred['caixaSenha']).encode()).decode()
def get(path):
    request=urllib.request.Request(base+path,headers={'Authorization':'Basic '+auth})
    return urllib.request.urlopen(request,timeout=15).read()
mensagens=json.loads(get('/api/v1/messages'))['messages']
cupons=[m for m in mensagens if m['Subject'] in ['Seu cupom de vantagem','Cupom emitido para conferência']]
java=shutil.which('java')
if Path('/opt/homebrew/opt/openjdk@21/bin/java').exists():java='/opt/homebrew/opt/openjdk@21/bin/java'
classpath=os.pathsep.join(str(Path.home()/'.m2/repository/com/google/zxing'/a/'3.5.4'/(a+'-3.5.4.jar')) for a in ['core','javase'])
codigos=[];destinatarios=[]
with tempfile.TemporaryDirectory(prefix='lab05-qr-nuvem-') as pasta:
    for resumo in cupons:
        raw=get('/api/v1/message/'+urllib.parse.quote(resumo['ID'])+'/raw')
        email=BytesParser(policy=policy.default).parsebytes(raw)
        texto=email.get_body(preferencelist=('plain',)).get_content()
        if fluxo['cupom'] not in texto:continue
        anexos=list(email.iter_attachments())
        assert len(anexos)==1 and anexos[0].get_content_type()=='image/png'
        assert fluxo['cupom'] in anexos[0].get_filename()
        png=Path(pasta)/(resumo['ID']+'.png');png.write_bytes(anexos[0].get_payload(decode=True))
        codigo=subprocess.check_output([java,'--class-path',classpath,str(root/'scripts/LerQrCode.java'),str(png)],text=True).strip()
        assert codigo==fluxo['cupom']
        codigos.append(codigo);destinatarios.append(str(email['To']))
assert len(codigos)==2
assert set(destinatarios)=={cred['alunoEmail'],cred['empresaEmail']}
resultado=dict(status='PASS',caixa=base,acessoAnonimo=401,acessoAutenticado=200,emailsCupom=2,qrDecodificados=codigos,mesmoCodigoTextual=True)
(root/'dados/lab05-nuvem-emails.json').write_text(json.dumps(resultado,ensure_ascii=False))
print(json.dumps(resultado,ensure_ascii=False))
