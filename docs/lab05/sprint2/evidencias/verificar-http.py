import json, urllib.request, urllib.error, time, uuid, email, email.policy, pathlib, re
base='http://127.0.0.1:18049/api'
mail='http://127.0.0.1:18039'
run=uuid.uuid4().hex[:8]
pathlib.Path('/tmp/lab05-s02-evidencias').mkdir(parents=True, exist_ok=True)
def req(method,path,data=None, expected=200):
    body=None if data is None else json.dumps(data).encode()
    r=urllib.request.Request(base+path, data=body, method=method,headers={'Content-Type':'application/json'})
    try:
        with urllib.request.urlopen(r,timeout=15) as resp: status=resp.status; content=resp.read().decode()
    except urllib.error.HTTPError as e: status=e.code; content=e.read().decode()
    assert status==expected,(method,path,status,content[:120])
    try: return json.loads(content)
    except ValueError: return content
for i in range(60):
    try: institutions=req('GET','/instituicoes'); break
    except (OSError,AssertionError): time.sleep(1)
else: raise RuntimeError('Aplicação não iniciou')
inst=institutions[0]
a=req('POST','/alunos',dict(nome='Ana Avaliacao',email=f'aluno-{run}@example.test',cpf=run+'111',rg=run,senha='senha-local',curso='ES',instituicaoEnsino={'id':inst['id']}),201)
e=req('POST','/empresas',dict(nome='Loja Avaliacao',email=f'loja-{run}@example.test',cnpj=run+'222',senha='senha-local'),201)
v=req('POST','/vantagens',dict(nome='Livro Avaliacao',descricao='Oferta de teste',urlFoto='https://example.test/livro.png',custoMoedas=40,empresaParceira={'id':e['id']}),201)
for user,kind in [(a,'ALUNO'),(e,'EMPRESA')]:
    result=req('POST','/login',dict(email=user['email'],senha='senha-local'))
    assert result['userType']==kind and result['userData']['id']==user['id']
    assert 'senha' in result['userData']
p=req('POST','/login',dict(email='joao.aramuni@email.com',senha='prof123'))
assert p['userType']=='PROFESSOR'
req('POST','/login',dict(email=a['email'],senha='errada'),401)
assert 'Saldo insuficiente' in req('POST','/negocio/resgatar-vantagem',dict(alunoId=a['id'],vantagemId=v['id']),400)
req('POST','/negocio/enviar-moedas',dict(professorId=p['userData']['id'],alunoEmail=a['email'],quantidade=120,motivo='Reconhecimento de teste'))
req('POST','/negocio/resgatar-vantagem',dict(alunoId=a['id'],vantagemId=v['id']))
assert req('GET',f"/alunos/{a['id']}")['saldoMoedas']==80
hist=req('GET',f"/alunos/{a['id']}/extrato")
assert {'ENVIO','RESGATE'} <= {t['tipo'] for t in hist}
assert any(x['id']==v['id'] for x in req('GET','/vantagens'))
# Recebimento SMTP real no Mailpit isolado.
with urllib.request.urlopen(mail+'/api/v1/messages') as r: messages=json.load(r)['messages']
selected=[]; pngs=[]; codes=[]
for m in messages:
    with urllib.request.urlopen(mail+'/api/v1/message/'+m['ID']+'/raw') as r:
        parsed=email.message_from_bytes(r.read(),policy=email.policy.default)
    if parsed.get('To') not in [a['email'],e['email']]: continue
    selected.append(parsed)
    texts=''.join(str(part.get_content()) for part in parsed.walk() if part.get_content_type()=='text/html')
    found=re.findall(r'<(?:h1[^>]*|strong)>([A-F0-9]{8})</',texts)
    codes.extend(found)
    for part in parsed.walk():
        if part.get_content_type()=='image/png':
            path=pathlib.Path('/tmp/lab05-s02-evidencias')/f'cupom-{run}.png'
            path.write_bytes(part.get_payload(decode=True)); pngs.append(str(path))
assert len(selected)==3,len(selected)
assert len(pngs)==1 and len(codes)==2 and len(set(codes))==1,(pngs,codes)
result={'run':run,'base':'local','resultado':'PASS','logins':3,'login_invalido':401,'saldo_insuficiente':400,'saldo_final':80,'emails_smtp':len(selected),'emails_com_codigo':2,'codigo':codes[0],'png':pngs[0],'resposta_login_contem_senha':True}
pathlib.Path('/tmp/lab05-s02-evidencias/http-'+run+'.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result))
