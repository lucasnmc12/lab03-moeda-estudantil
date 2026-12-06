# Evidências da avaliação — Lab05S02

Execução em 06/12/2026, America/Sao_Paulo, com JDK 21 (compilação alvo Java 17), Node 22.20.0, npm 10.9.3, PostgreSQL 15 Alpine e Mailpit 1.34.0. Base dos autores: `2cf2adf0fb07257a2fd21ec1ee4c8f6b92b7c3e8`.

## Resultados

- [Resumo estruturado](testes.json): testes e ciclos HTTP/SMTP antes/depois.
- [Consulta final dos três PRs](pull-requests.json): estado aberto, branches, commits e arquivos; sem comentários ou revisões na consulta de 06/12.
- [Falhas anteriores às refatorações](baseline-falhas.log): Maven sem banco, npm ci, build e testes do frontend.
- [Caracterização antes das mudanças](caracterizacao-antes.log): 16 testes aprovados.
- [Base com ambiente configurado](baseline-configurado.log): 17 testes aprovados.
- [PR #1 — login](pr1-login.log): 7 testes aprovados.
- [PR #2 — resgate](pr2-resgate.log): 7 testes aprovados.
- [PR #3 — SMTP](pr3-smtp.log): 5 testes aprovados.
- [Verificação conjunta local](integracao.log): 17 testes aprovados.
- [Verificador HTTP executado](verificar-http.py): cadastro, três perfis, login inválido, saldo insuficiente, envio, resgate, extrato, listagem e leitura das mensagens recebidas no Mailpit. Usa apenas a biblioteca padrão do Python.

Os logs Maven publicados são recortes dos resultados por classe, totais e encerramento do build. Os logs completos permanecem fora do Git, em `/tmp`, para não publicar dados de configuração ou mensagens extensas de diagnóstico. Não houve medição de cobertura percentual. Os testes com mocks não são apresentados como prova de persistência ou entrega SMTP real; essas fronteiras foram verificadas no ciclo HTTP.

## Reprodução local

Os comandos abaixo são instruções de reprodução, não afirmação de nova execução. Execute em uma cópia do projeto avaliado ou no fork, selecionando a branch desejada. Cada PR parte da base original; para reproduzir a verificação conjunta, combine os três commits numa branch **local** de teste. Não é necessário integrar os PRs remotos.

Crie dois containers exclusivos, sem reutilizar recursos de produção. As credenciais abaixo são fictícias e servem somente ao banco temporário ligado em loopback:

```sh
docker run -d --name lab05s02-avaliacao-db \
  -e POSTGRES_DB=avaliacao -e POSTGRES_USER=avaliacao \
  -e POSTGRES_PASSWORD=avaliacao_local \
  -p 127.0.0.1:15439:5432 postgres:15-alpine
docker run -d --name lab05s02-avaliacao-mail \
  -p 127.0.0.1:11039:1025 -p 127.0.0.1:18039:8025 axllent/mailpit:v1.34.0
```

Em `Codigo/backend`, selecione um JDK compatível e exporte **todos** os overrides de banco e email antes de executar. Isso evita usar a configuração SMTP literal do repositório original:

```sh
export SPRING_PROFILES_ACTIVE=dev
export SPRING_DATASOURCE_URL=jdbc:postgresql://127.0.0.1:15439/avaliacao
export SPRING_DATASOURCE_USERNAME=avaliacao
export SPRING_DATASOURCE_PASSWORD=avaliacao_local
export SPRING_MAIL_HOST=127.0.0.1
export SPRING_MAIL_PORT=11039
export SPRING_MAIL_USERNAME=avaliacao@example.test
export SPRING_MAIL_PASSWORD=local
export SPRING_MAIL_PROPERTIES_MAIL_SMTP_AUTH=false
export SPRING_MAIL_PROPERTIES_MAIL_SMTP_STARTTLS_ENABLE=false
bash mvnw -B clean verify
SERVER_PORT=18049 java -jar target/student-coin-0.0.1-SNAPSHOT.jar
```

No macOS desta execução, o JDK foi selecionado por `JAVA_HOME=/opt/homebrew/opt/openjdk@21/libexec/openjdk.jdk/Contents/Home`. Em outras máquinas, use o caminho correspondente, com `java`/`javac` disponíveis.

Em outro terminal, a partir da raiz **do nosso repositório**, execute:

```sh
python3 docs/lab05/sprint2/evidencias/verificar-http.py
```

O script espera as portas acima, cria dados fictícios no banco temporário e grava seu JSON/PNG em `/tmp/lab05-s02-evidencias`. Utiliza o professor provisionado pelo `DataLoader` e emails em `example.test`. O resultado indica se o corpo HTTP inclui o campo `senha`; não imprime seu valor.

O verificador confirma PNG recebido e código textual. A leitura real do QR foi feita separadamente com `scripts/LerQrCode.java`, ZXing core/javase 3.5.3 no classpath e o PNG indicado no JSON. Compare a saída ao campo `codigo`; o JSON versionado registra os dois resultados observados. O leitor recebe um PNG por execução.

No frontend, os comandos executados foram:

```sh
npm ci --ignore-scripts
# Após a falha registrada, alternativa apenas local, sem mudar o lockfile:
npm install --package-lock=false --ignore-scripts --no-audit --no-fund
CI=true npm test -- --watchAll=false
REACT_APP_API_URL=http://localhost:18049/api npm run build
```

Não foram desligadas as regras do ESLint nem alterados testes ou manifests para obter um resultado aprovado. O frontend não foi considerado validado.

Ao terminar a reprodução, encerre o JAR e remova somente os containers temporários que você criou:

```sh
docker rm -fv lab05s02-avaliacao-db lab05s02-avaliacao-mail
```
