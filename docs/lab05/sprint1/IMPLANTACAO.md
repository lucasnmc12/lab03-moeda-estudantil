# Implantação — Railway

## Ambiente publicado

A aplicação está em [web-production-b339710f.up.railway.app](https://web-production-b339710f.up.railway.app), com front-end Thymeleaf e back-end Spring no mesmo JAR. A resposta HTTPS de `/entrar` foi verificada. A [caixa Mailpit](https://mailpit-production-91270e94.up.railway.app) tem interface HTTPS protegida por autenticação; sem credenciais, respondeu HTTP 401. O SMTP permanece na rede privada. Ela captura emails de demonstração e não entrega a Gmail/Outlook.

| Destino | Valor confirmado |
|---|---|
| Projeto | `moeda-estudantil-lab05` — `05d016e7-b7a2-4f18-950e-4b4be56dfc6f` |
| Ambiente | `production` — `e481f2ce-76f9-49c3-a160-4f3875161ea4` |
| Região | `us-east4-eqdc4a` — US East/Virginia |
| Web | `b05a572a-2dd7-4042-8f0f-85a9490355cd` |
| Mailpit | `e076f732-2a96-4d5a-9d8b-89894ee74b58`, imagem `axllent/mailpit:v1.34.0` |
| Volume web | `fbd50fa5-576d-4baf-b1d6-a2afe9378cd1`, `/app/dados`, 5000 MB configurados |
| Volume Mailpit | `4f7b4f7f-679f-4611-8f32-7daaf7d75daf`, `/data`, 5000 MB configurados |

[Estado registrado dos deploys](evidencias/implantacao.json). O usuário autorizou especificamente o domínio da caixa protegida e o teste funcional público com dados fictícios persistentes. Ambos foram executados: aluno recebeu 120 moedas, resgatou por 40, ficou com 80 e a empresa confirmou uma única vez. Os dois QR Codes recebidos foram lidos e continham o mesmo UUID textual. O saldo e o cupom utilizado sobreviveram ao reinício remoto. [Evidências](evidencias/fluxo-nuvem.json). Nenhuma chave SSH foi criada ou registrada.

A primeira tentativa de criação foi recusada por trial expirado. Após o usuário ativar o plano, o projeto separado foi criado. A região padrão inicial foi ajustada e conferida em Virginia antes do upload do aplicativo. A primeira inicialização recebeu variáveis incompletas e foi refeita com a configuração concluída.

## Topologia

![Diagrama de Implantação](diagramas/implantacao.svg)

O serviço web tem uma réplica e usa H2 no volume persistente. O entrypoint ajusta o proprietário do diretório montado e inicia Java como UID 10001. O Mailpit mantém as mensagens em `/data/mailpit.db`. SMTP na porta 1025 é exclusivamente privado; não foi criado proxy TCP público. O desenho do H2 em arquivo não permite escalar o banco horizontalmente.

## Infraestrutura como código

A CLI 5.77.0 avisou que o suporte a `railway.json`/`railway.toml` termina em 01/12/2026. O arquivo inicial foi convertido para [`.railway/railway.ts`](../../../.railway/railway.ts), usando o SDK oficial instalado somente na pasta de infraestrutura. O arquivo antigo não faz parte da entrega final. O plano foi revisado para preservar os dois volumes; nenhum plano com remoção foi aplicado. As variáveis são **unmanaged** e permanecem no provedor, sem credenciais versionadas.

A partir da raiz, com Railway CLI autenticada:

```sh
npm ci --prefix .railway
railway link --project 05d016e7-b7a2-4f18-950e-4b4be56dfc6f --environment e481f2ce-76f9-49c3-a160-4f3875161ea4
railway config plan --environment e481f2ce-76f9-49c3-a160-4f3875161ea4
```

Conferir projeto, ambiente, região, volumes e prévia antes de aplicar. Nunca aceitar remoção de volume para eliminar uma divergência. O nome do projeto e a região também estão explícitos na declaração de infraestrutura.

```sh
railway config apply --environment e481f2ce-76f9-49c3-a160-4f3875161ea4 --yes
railway up --project 05d016e7-b7a2-4f18-950e-4b4be56dfc6f --environment e481f2ce-76f9-49c3-a160-4f3875161ea4 --service b05a572a-2dd7-4042-8f0f-85a9490355cd --ci
```

O deploy usa Dockerfile, executa os testes e verifica `/entrar`. Publicar uma nova imagem pode interromper temporariamente a instância com volume. Não há autodeploy GitHub configurado: push e merge não substituem `railway up`.

## Variáveis de runtime

| Variável | Configuração |
|---|---|
| `SPRING_PROFILES_ACTIVE` | `prod,demo` |
| `DB_URL` | `jdbc:h2:file:/app/dados/moeda` |
| `DB_USER`, `DB_PASSWORD` | Credenciais próprias no provedor. |
| `PORT` | Porta fornecida pela Railway; HTTPS termina no proxy. |
| `SMTP_HOST` | Referência ao domínio privado efetivo do Mailpit. |
| `SMTP_PORT` | `1025` |
| `SMTP_USER`, `SMTP_PASSWORD` | Vazios no capturador privado. |
| `SMTP_AUTH`, `SMTP_TLS` | `false` somente nesse SMTP privado; SMTP externo deve usar autenticação e STARTTLS. |
| `SMTP_FROM` | Remetente fictício de demonstração. |
| `DEMO_PROFESSOR_EMAIL`, `DEMO_PROFESSOR_PASSWORD` | Credenciais exclusivas nas variáveis, sem usar a senha local padrão na nuvem. |
| `JOBS_ATIVOS` | `true`, entrega pendente a cada 15 segundos. |
| `MP_DATABASE` | `/data/mailpit.db`, no serviço Mailpit. |
| `MP_UI_AUTH` | Usuário e senha exclusivos da caixa, somente no provedor. |
| `MP_UI_BIND_ADDR`, `MP_SMTP_BIND_ADDR` | `[::]:8025` e `[::]:1025`, compatíveis com a rede privada. |

As credenciais geradas também estão em `dados/railway-lab05-segredos.json`, arquivo local com permissão 0600, ignorado pelo Git. Não publicar esse arquivo nem copiar valores em PRs, slides ou logs. Os acessos da apresentação estão organizados em `dados/ACESSOS-RAILWAY.txt`, também com permissão 0600 e fora do Git. O professor é criado apenas se o email não existir; alterar a variável depois não modifica uma senha já persistida. Alunos e empresas se cadastram pelas telas com dados fictícios.

## Verificação e operação

```sh
docker build -t moeda-estudantil:lab05 .
python3 scripts/verificar-container.py
```

O build executa 40 testes. O verificador usa container e volume temporários e confirma HTTP, cookie seguro, UID do Java e login de uma empresa após reinício; limpa apenas os recursos criados por ele. O [verificador público](../../../scripts/verificar-lab05-nuvem.py) cria dados fictícios persistentes e foi executado com autorização específica. O [verificador de emails](../../../scripts/verificar-lab05-emails-nuvem.py) consulta a caixa protegida e usa ZXing para ler os PNGs recebidos. Os scripts leem as credenciais somente do arquivo local ignorado pelo Git. Uma nova execução do fluxo cria novas contas e consome outras 120 moedas do professor; não é um simples check de leitura.

Flyway criou/validou o schema V1 na inicialização remota; esta sprint não acrescenta migration. Para rollback, usar a imagem anterior mantendo o mesmo volume e variáveis. Antes de substituir ou restaurar o banco, fazer backup com a aplicação parada. A persistência também foi verificada após reinício na nuvem, com saldo 80 e cupom já utilizado preservados.

## Referências

[Deploy pela CLI](https://docs.railway.com/cli/up), [infraestrutura como código](https://docs.railway.com/infrastructure-as-code), [regiões](https://docs.railway.com/deployments/regions), [volumes](https://docs.railway.com/volumes/reference), [Mailpit](https://mailpit.axllent.org/docs/install/docker/) e [autenticação da caixa](https://mailpit.axllent.org/docs/configuration/http/).
