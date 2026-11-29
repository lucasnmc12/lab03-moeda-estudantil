# Verificação na implantação própria: cria dados fictícios persistentes. Executar apenas com autorização.
import base64,http.cookiejar,json,os,re,time,urllib.parse,urllib.request,tempfile,secrets
from pathlib import Path
root=Path(__file__).resolve().parents[1]
credpath=root/'dados/railway-lab05-segredos.json'
cred=json.loads(credpath.read_text())
assert cred['project']=='05d016e7-b7a2-4f18-950e-4b4be56dfc6f'
from uuid import uuid4
tag=uuid4().hex[:8]
cred['empresaEmail']='empresa-'+tag+'@sprint5.local'
cred['alunoEmail']='aluno-'+tag+'@sprint5.local'
cred.setdefault('empresaSenha',secrets.token_urlsafe(18));cred.setdefault('alunoSenha',secrets.token_urlsafe(18))
credpath.write_text(json.dumps(cred));credpath.chmod(0o600)
base='https://web-production-b339710f.up.railway.app'
work=Path(tempfile.mkdtemp(prefix='lab05-nuvem-'))
class Client:
 def __init__(self):self.op=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
 def get(self,p):return self.op.open(base+p,timeout=5).read().decode()
 def token(self,page):return re.search(r'name="_csrf"[^>]*value="([^"]+)"',page).group(1)
 def post(self,p,fields,page):
  fields=dict(fields,_csrf=self.token(page));return self.op.open(base+p,urllib.parse.urlencode(fields).encode(),timeout=5).read().decode()
 def login(self,email,password):return self.post('/entrar',dict(username=email,password=password),self.get('/entrar'))
try:
 for i in range(50):
  try:urllib.request.urlopen(base,timeout=1);break
  except Exception:time.sleep(.5)
 else:raise RuntimeError('Aplicação não iniciou')
 company=Client();student=Client();teacher=Client()
 assert 'Conta criada' in company.post('/empresas',dict(nome='Livraria Sprint 5',email=cred['empresaEmail'],senha=cred['empresaSenha']),company.get('/empresas/novo'))
 page=student.get('/alunos/novo');inst=re.search(r'<option value="(\d+)"',page).group(1)
 assert 'Conta criada' in student.post('/alunos',dict(nome='Ana Sprint 5',email=cred['alunoEmail'],senha=cred['alunoSenha'],cpf='52998224725',rg='RG TESTE',endereco='Rua Ficticia 1',curso='Computacao',instituicaoId=inst),page)
 credpath.write_text(json.dumps(cred));credpath.chmod(0o600)
 company.login(cred['empresaEmail'],cred['empresaSenha']);student.login(cred['alunoEmail'],cred['alunoSenha']);teacher.login(cred['professorEmail'],cred['professorSenha'])
 page=company.get('/vantagens/nova');boundary='----Sprint3Form';fields={'descricao':'Desconto em livros Sprint 5','custo':'40','_csrf':company.token(page)};parts=[]
 for key,val in fields.items():parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="{key}"\r\n\r\n{val}\r\n'.encode())
 png=base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+aD1sAAAAASUVORK5CYII=')
 parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="foto"; filename="foto.png"\r\nContent-Type: image/png\r\n\r\n'.encode()+png+b'\r\n');parts.append(f'--{boundary}--\r\n'.encode())
 req=urllib.request.Request(base+'/vantagens/nova',data=b''.join(parts),headers={'Content-Type':'multipart/form-data; boundary='+boundary});assert 'Vantagem salva' in company.op.open(req).read().decode()
 catalog=student.get('/vantagens');vid=re.search(r'/vantagens/(\d+)/resgatar',catalog).group(1)
 assert 'Saldo de moedas insuficiente' in student.post('/vantagens/'+vid+'/resgatar',{},catalog)
 page=teacher.get('/moedas/enviar');aid=re.search(r'<option value="(\d+)"',page).group(1)
 assert '−120' in teacher.post('/moedas/enviar',dict(alunoId=aid,quantidade='120',motivo='Colaboracao na Sprint 5'),page)
 cupom=student.post('/vantagens/'+vid+'/resgatar',{},student.get('/vantagens'))
 code=re.search(r'<code[^>]*>\s*([0-9a-f-]{36})',cupom).group(1)
 extrato=student.get('/extrato');assert '−40' in extrato and '+120' in extrato
 saldo=int(re.search(r'class="saldo-linha"[^>]*>\s*<strong[^>]*>\s*(\d+)',extrato).group(1));assert saldo==80
 (work/'cupons-aluno.html').write_text(cupom);(work/'extrato-aluno.html').write_text(extrato)
 page=company.get('/cupons');assert code in page
 assert 'Uso do cupom confirmado' in company.post('/cupons/'+code+'/utilizar',{},page)
 assert 'Este cupom já foi utilizado' in company.post('/cupons/'+code+'/utilizar',{},company.get('/cupons'))

 result=dict(status='PASS',url=base,saldoFinalAluno=saldo,cupom=code,confirmacaoUnica=True,saldoInsuficienteRejeitado=True)
 (root/'dados/lab05-nuvem-http.json').write_text(json.dumps(result))
 print(json.dumps(result))
finally:pass
