# Relatório de Análise Crítica do Projeto — StudentCoin

> **Entrega Lab05S02 — atualizada em 06/12/2026.** Relatório iniciado em 30/11 e concluído com três refatorações publicadas em PRs independentes. Cada contribuição foi testada antes/depois; as três também foram verificadas em conjunto localmente. As falhas preexistentes do frontend estão registradas e não foram corrigidas por estas refatorações.
>
> Estrutura baseada no [template de relatório do professor](https://github.com/joaopauloaramuni/laboratorio-de-desenvolvimento-de-software/blob/main/TEMPLATES/template_report.md). Os exemplos tecnológicos do template foram substituídos pelas tecnologias encontradas no projeto.

## 1. Informações do grupo

- **Curso:** Engenharia de Software — PUC Minas.
- **Disciplina:** Laboratório de Desenvolvimento de Software.
- **Período:** a confirmar; não informado nesta análise.
- **Professor:** Prof. Dr. João Paulo Carneiro Aramuni.
- **Integrante responsável pela análise:** [Lucas Nogueira — lucasnmc12](https://github.com/lucasnmc12).
- **Repositório do grupo avaliador:** [lab03-moeda-estudantil](https://github.com/lucasnmc12/lab03-moeda-estudantil).
- **Uso de IA:** levantamento e redação preparados com apoio do Codex. Os resultados de execução e as limitações estão discriminados neste relatório.

## 2. Identificação do projeto

- **Nome:** StudentCoin — Sistema de Moeda Estudantil.
- **Integrantes, conforme o README:** Arthur Araújo Mendonça, Eddie Christian Pereira e Pedro Queiroz Rolim.
- **Repositório analisado:** [arthur-am/lab03_sistema_moeda_estudantil](https://github.com/arthur-am/lab03_sistema_moeda_estudantil).
- **Branch analisada:** `main`.
- **Commit de referência:** [`2cf2adf0fb07257a2fd21ec1ee4c8f6b92b7c3e8`](https://github.com/arthur-am/lab03_sistema_moeda_estudantil/commit/2cf2adf0fb07257a2fd21ec1ee4c8f6b92b7c3e8), mensagem `fixes`.
- **Escopo realizado:** leitura de documentação, manifests, configurações e código; inspeção dos cinco diagramas disponíveis; consulta a Issues, PRs, branches, tags, releases e workflows; tentativas de instalação/build/testes; execução HTTP com PostgreSQL e Mailpit locais; implementação e publicação de três refatorações independentes.
- **Limites:** o build e os testes originais do frontend falharam, impedindo a demonstração visual integrada. Os fluxos backend/persistência/SMTP foram verificados por HTTP. Não houve teste de carga, medição de cobertura ou validação da implantação pública dos autores.

### Pull Requests submetidos

| Integrante | Refatoração entregue | Link do PR | Situação em 06/12/2026 |
|---|---|---|---|
| Lucas Nogueira | Extrair construção da resposta de login | [PR #1](https://github.com/arthur-am/lab03_sistema_moeda_estudantil/pull/1) | Aberto |
| Lucas Nogueira | Extrair montagem dos textos de email do resgate | [PR #2](https://github.com/arthur-am/lab03_sistema_moeda_estudantil/pull/2) | Aberto |
| Lucas Nogueira | Extrair configuração comum das mensagens SMTP | [PR #3](https://github.com/arthur-am/lab03_sistema_moeda_estudantil/pull/3) | Aberto |

Foi criado o [fork de lucasnmc12](https://github.com/lucasnmc12/lab03_sistema_moeda_estudantil). As branches `refactor/resposta-login`, `refactor/textos-email-resgate` e `refactor/preparacao-smtp` partem individualmente do commit de referência e não dependem umas das outras. Cada PR contém um commit, um arquivo de produção alterado e seu arquivo de testes. O destino dos três é a `main` de `arthur-am`, sem merge ou deploy executados pelo avaliador. A aceitação das contribuições cabe aos autores.

A [consulta final dos PRs](evidencias/pull-requests.json) confirmou os três abertos, sem comentários ou revisões no momento da consulta de 06/12/2026.

## 3. Arquitetura e tecnologias utilizadas

### Backend

O código fica em `Codigo/backend`, com Java 17 declarado no `pom.xml` e Spring Boot 3.5.6. A organização separa os pacotes `controller`, `service`, `repository`, `model` e `config`. Os controllers expõem endpoints HTTP, os repositórios usam Spring Data JPA e os modelos representam alunos, professores, empresas, vantagens, transações e cupons.

As dependências incluem Spring Web, Spring Data JPA, PostgreSQL, Lombok, Actuator, Spring Mail, ZXing 3.5.3 e o SDK Brevo 7.0.0. Existe a interface `EmailService`, com implementações SMTP no perfil `dev` e Brevo no perfil `prod`. Essa separação permite variar o transporte sem reescrever a chamada de negócio.

`NegocioService` reúne envio de moedas e resgate de vantagens. Os dois fluxos possuem `@Transactional`; o resgate valida saldo, debita o aluno, salva cupom e transação, gera o QR Code e aciona os emails. A anotação é um ponto positivo para a persistência, mas não torna o envio externo de email reversível em caso de rollback posterior.

### Frontend e integração

O frontend fica em `Codigo/frontend` e usa **React 19.2 com Create React App (`react-scripts` 5.0.1)**, Material UI e Axios. Não foi encontrado uso de Next.js ou Thymeleaf nos manifests analisados. As páginas incluem login, cadastros e painéis por perfil.

O cliente Axios usa `process.env.REACT_APP_API_URL`, com fallback para `http://localhost:8080/api`. A interface consome o backend por HTTP/JSON.

### Infraestrutura

`Codigo/docker-compose.yml` define PostgreSQL 15 Alpine, backend e frontend, com portas locais 5432, 8080 e 3000. O PostgreSQL tem volume nomeado. Os Dockerfiles usam builds em múltiplos estágios: Maven/Java no backend e Node/Nginx no frontend.

O README descreve Vercel e Render como destinos de implantação. A disponibilidade e a configuração efetiva dessas implantações **não foram verificadas** nesta etapa.

**Evidências:** [pom.xml][pom], [package.json][package], [Compose][compose], [cliente Axios][api], [NegocioService][negocio] e [serviço SMTP][smtp].

### Correspondência dos diagramas com o código

Foram inspecionadas as cinco imagens disponíveis em `Artefatos` na revisão analisada:

- **Listagem de vantagens:** mostra `GET /api/vantagens`, `listarTodas` e `findAll`, correspondentes às chamadas do controller, serviço e repositório.
- **Cadastro de vantagens:** mostra `POST /api/vantagens`, `salvar` e `save`, coerentes com as camadas implementadas. O exemplo de corpo usa `custo`; o modelo real usa `custoMoedas`, diferença que merece alinhamento na documentação do contrato JSON.
- **Sequência de troca:** representa a atualização do aluno, criação do cupom e registro da transação na mesma ordem encontrada no serviço. É uma visão do sucesso; não detalha a validação de saldo, as falhas de email ou o momento efetivo do commit da transação.
- **Comunicação de envio:** usa os nomes existentes `enviarMoedas`, `enviarMoedasPorEmail` e `enviarEmailSimples`, com numeração das chamadas.
- **Comunicação de troca com QR:** representa `resgatarVantagem`, `generateQRCodeImage` e `enviarEmailComQrCode`, existentes na implementação. A imagem resume o caminho do aluno e não mostra a confirmação simples enviada à empresa ou os fluxos alternativos.

Os diagramas ajudam a localizar os fluxos, mas não substituem os testes de erros e a conferência dos contratos. Estão disponíveis como PNG; não foram encontradas fontes editáveis PlantUML na árvore examinada. [Artefatos da revisão analisada](https://github.com/arthur-am/lab03_sistema_moeda_estudantil/tree/2cf2adf0fb07257a2fd21ec1ee4c8f6b92b7c3e8/Artefatos).

## 4. Organização do GitHub e fluxo de trabalho colaborativo

### 4.1. Estrutura do repositório e documentação

A separação entre `Codigo/backend`, `Codigo/frontend` e `Artefatos` permite localizar implementação e diagramas. O README apresenta objetivo, funcionalidades, tecnologias e integrantes.

Há divergências concretas que dificultam reproduzir o ambiente:

- O README orienta executar o Compose na raiz, mas o arquivo está em `Codigo/`. A validação na raiz retornou `no configuration file provided: not found`.
- A instrução de deploy usa `VITE_API_URL`; o código usa `REACT_APP_API_URL`.
- A orientação de email aponta para `application.properties`, enquanto os arquivos versionados são `application-dev.properties` e `application-prod.properties`.
- Os links de frontend e backend na seção “Links Úteis” ainda são exemplos, como `seu-projeto-frontend.vercel.app`.
- O README referencia `LICENSE`, mas não foi localizado esse arquivo na árvore versionada examinada.

**Evidências:** [README da versão analisada][readme], [Compose][compose] e [cliente Axios][api].

### 4.2. Gerenciamento de tarefas — Issues

A consulta `gh issue list --state all --limit 100` retornou lista vazia no levantamento de 06/12/2026. Não há evidência de acompanhamento de tarefas por Issues neste repositório. Isso não permite concluir que os integrantes não usaram outras ferramentas de organização; labels e milestones não foram avaliados individualmente.

### 4.3. Pull Requests e branches

No levantamento anterior às contribuições desta avaliação, `gh pr list --state all --limit 100` retornou lista vazia e a API de branches mostrou somente `main`. Não foi possível avaliar a qualidade de revisões ou descrições de PRs históricos porque não havia PRs disponíveis. Os três PRs agora existentes são os desta avaliação. Não há evidência suficiente para avaliar a divisão de trabalho individual dos autores ou concluir quais proteções administrativas da branch estão configuradas.

### 4.4. Commits e versionamento

Na amostra dos oito commits mais recentes aparecem mensagens como `fixes`, `fix CORS` e `fix frontend`. Mensagens como `fixes` não esclarecem qual parte mudou ou a razão da alteração, dificultando a consulta ao histórico. O histórico da base possui 29 commits e também contém mensagens mais específicas, como `feat: envia moedinha`, `feat: Diagrama de sequência` e `LAB05 - SPRINT 01`; portanto, não é um histórico inteiramente genérico. As consultas de tags e releases retornaram listas vazias. A API de Actions retornou `total_count: 0` para workflows, em concordância com a ausência de arquivos `.github` na base. O badge de workflow do README não é evidência de CI executada.

## 5. Dificuldade para configuração do ambiente

### 5.1. Linguagem e ferramentas de build

O projeto declara Java 17. A primeira tentativa local encontrou duas limitações da máquina de avaliação: Java não selecionado no ambiente padrão e bloqueio de escrita do wrapper em `~/.m2`. Esses problemas **não são falhas do projeto**.

Após selecionar o JDK 21 já instalado e permitir ao Maven acessar o cache e baixar dependências, o backend foi compilado com alvo Java 17, conforme o manifest. O comando efetivamente utilizado, a partir de `Codigo/backend`, foi:

```sh
JAVA_HOME=/opt/homebrew/opt/openjdk@21/libexec/openjdk.jdk/Contents/Home \
  bash mvnw -B -DskipTests package
```

Resultado observado: **`BUILD SUCCESS`**, com compilação de 32 arquivos de produção e um arquivo de teste, e geração de `target/student-coin-0.0.1-SNAPSHOT.jar`. O log terminou em **30/11/2026 às 11h57min56s, UTC−3**. O build não comprova execução em Java 17: foi realizado com JDK 21 e alvo 17.

**Na compilação inicial de 30/11, os testes foram explicitamente desabilitados.** A execução das suítes realizada na continuação de 06/12 está detalhada abaixo.

### 5.2. Persistência e variáveis de ambiente

O perfil `dev` aponta para o hostname `db`, compatível com a rede do Compose. Uma execução do JAR diretamente na máquina exigirá configurar o endereço local do PostgreSQL. O Compose fornece as variáveis de banco e ativa o perfil `dev`.

Foi identificada uma credencial SMTP literal no arquivo de configuração de desenvolvimento. O valor não é reproduzido neste relatório, não foi utilizado e sua validade não foi testada. Para subir o ambiente integrado, foi necessário sobrescrever o transporte de email para uma caixa local isolada. Os autores devem avaliar a revogação da credencial e sua substituição por variável de ambiente. Na continuação, todas as propriedades SMTP relevantes foram sobrescritas: host/porta locais, usuário e senha fictícios, autenticação e STARTTLS desabilitados apenas para a caixa isolada. Nenhum email foi enviado à internet.

### 5.3. Execução e resultados

O Docker estava inicialmente parado. Após iniciá-lo, foram criados dois containers exclusivos de avaliação: PostgreSQL 15 Alpine em `127.0.0.1:15439` e Mailpit 1.34.0 em `127.0.0.1:11039` (SMTP) e `127.0.0.1:18039` (caixa). O JAR foi iniciado na porta 18049 com o perfil `dev` e datasource local. Os recursos de produção e os volumes do nosso sistema não foram utilizados.

O frontend foi avaliado com Node 22.20.0 e npm 10.9.3; o Dockerfile dos autores usa Node 18. Assim, as falhas abaixo descrevem o ambiente efetivamente testado e não comprovam que todo ambiente possível falhará.

| Verificação | Resultado observado | Interpretação |
|---|---|---|
| Compose na raiz | Arquivo não encontrado | Divergência das instruções |
| Compose com `-f Codigo/docker-compose.yml config --quiet` | Configuração válida, aviso de `version` obsoleto | Verificação estática, sem afirmar execução da composição original |
| Backend original: `mvnw test` sem perfil/banco | 1 erro em `student_coinApplicationTests.contextLoads`, datasource sem driver adequado | Falta de configuração de teste padrão; não é falha de compilação |
| `npm ci --ignore-scripts` | EUSAGE, `Missing: yaml@2.9.1 from lock file` | Instalação reprodutível pelo lockfile falhou neste ambiente |
| `npm install --package-lock=false --ignore-scripts --no-audit --no-fund` | Concluído; lockfile preservado | Alternativa apenas local para prosseguir com o diagnóstico |
| `CI=true npm test -- --watchAll=false` | `App.test.js` não carrega: `Cannot find module 'react-router/dom'`; 1 suíte falhou, 0 testes executados | Não foi possível executar o teste de interface original |
| `REACT_APP_API_URL=http://localhost:18049/api npm run build` | Falhou no ESLint: `Environment key "jest/globals" is unknown` | Frontend não foi apresentado como compilado nem funcional |
| 16 testes de caracterização no código original | 16 aprovados, sem banco | Baseline dos contratos alterados |
| Backend original configurado + caracterização: `verify` | 17 aprovados | Inclui o teste de contexto existente com PostgreSQL real |
| PR #1: `clean verify` configurado | 7 aprovados | 6 testes de login + contexto |
| PR #2: `clean verify` configurado | 7 aprovados | 6 testes de resgate + contexto |
| PR #3: `clean verify` configurado | 5 aprovados | 4 testes SMTP + contexto |
| Três refatorações combinadas apenas localmente: `clean verify` | 17 aprovados | Nenhum PR remoto foi integrado para essa prova |
| Suíte final sem perfil/banco | 16 aprovados e o mesmo erro em `contextLoads` | Comparação por caso e causa; não há nova falha identificada |
| Ciclo HTTP + PostgreSQL + SMTP, antes/depois | Aprovado nas duas execuções | Login nos três perfis, rejeição 401, saldo insuficiente 400, envio 120, resgate 40, saldo final 80, extrato, listagem e emails |

Em cada ciclo, o Mailpit recebeu três mensagens: reconhecimento para o aluno, cupom do aluno com PNG inline e confirmação para a empresa. Os dois emails do resgate contêm o mesmo código. O PNG recebido foi decodificado com ZXing: `45D3D794` antes e `04B404D6` depois, cada qual igual ao código textual da respectiva troca. Os códigos diferentes entre execuções são esperados, pois são resgates diferentes.

Os [resultados estruturados](evidencias/testes.json), [logs resumidos](evidencias/README.md) e [verificador HTTP utilizado](evidencias/verificar-http.py) acompanham este relatório. As instruções de reprodução estão em [evidencias/README.md](evidencias/README.md).

## 6. Análise de qualidade do código e testes

### 6.1. Design, coesão e duplicação

- **Resposta de login repetida:** `LoginController.java`, linhas 43–46, 55–58 e 67–70, repete a criação de um mapa com `userType` e `userData`. Um método privado pode reunir essa montagem sem alterar os retornos nem a ordem de busca dos perfis.
- **Método de resgate com responsabilidades distintas:** `NegocioService.java`, linhas 70–135, mistura persistência, geração do cupom e QR Code e construção de HTML. Extrair a montagem dos textos reduz o volume do método, mantendo o fluxo transacional no serviço.
- **Configuração SMTP repetida:** `SmtpEmailService.java`, linhas 29–34 e 45–50, repete remetente, destinatário, assunto e corpo. A extração deve preservar o modo simples/multipart, UTF-8 e o tratamento atual de falhas.

Os três pontos foram refatorados em PRs independentes, conforme a seção 8. Não se atribui conformidade ou violação geral de SOLID a todo o sistema a partir dessa amostra.

**Evidências:** [LoginController][login], [NegocioService][negocio] e [SmtpEmailService][smtp].

### 6.2. Testabilidade e cobertura

A base tem um `contextLoads` com `@SpringBootTest` e um teste de frontend que busca `learn react`. O teste de contexto passou ao fornecer PostgreSQL e perfil `dev`; sem essa configuração, falhou antes e depois com a mesma causa. O teste de frontend não chegou a executar suas asserções, por erro de resolução de módulo.

Foram adicionados **16 testes de caracterização**, executados primeiro no código original:

- **Login — 6:** três perfis válidos, email ausente, senha incorreta e busca de professor quando o email de aluno tem senha diferente. MockMvc standalone verifica status e JSON reais do controller, com repositórios simulados.
- **Resgate — 6:** sucesso com/sem foto, saldo insuficiente, aluno ausente, falha de QR e falha de email. Verificam saldo, transação, ordem das chamadas, conteúdo literal dos emails e leitura do QR com ZXing. Os repositórios e o transporte são simulados; não comprovam isolamento transacional real.
- **SMTP — 4:** HTML simples, MIME multipart/PNG inline e falha em cada caminho. Inspecionam objetos MIME reais, mas simulam `JavaMailSender`; a entrega SMTP real é comprovada pelo ciclo HTTP com Mailpit, não por esses testes unitários.

Com o teste existente, a combinação local executou **17 testes, zero falhas, zero erros, zero ignorados** no ambiente configurado. Cada PR possui apenas os testes da sua responsabilidade e compila isoladamente. Nenhum teste existente foi removido ou enfraquecido. Não foi medida cobertura percentual.

**Evidências:** [teste original do backend][teste-back], [teste original do frontend][teste-front], arquivos de teste nos três PRs e [logs resumidos](evidencias/README.md).

### 6.3. Segurança e tratamento de erros

- **Credencial no versionamento:** há configuração SMTP com credencial literal no perfil de desenvolvimento. Não foi feita autenticação para validar esse segredo. A recomendação é revogar/substituir a credencial e usar variável de ambiente, sem copiar seu conteúdo para outros documentos.
- **Comparação direta de senhas:** `LoginController.java`, linhas 41, 54 e 66, usa `getSenha().equals(request.senha())`. Não há verificação de hash nesse fluxo. Recomenda-se analisar a adoção de hash de senha e a compatibilidade com os cadastros existentes.
- **Retorno das entidades no login:** o controller inclui a entidade em `userData`. O modelo `Aluno` possui campo `senha`, Lombok `@Data` e não declara exclusão JSON nesse campo. O teste HTTP local confirmou o campo `senha` em `userData` para aluno e empresa. O modelo de professor também contém senha sem exclusão JSON, mas essa exposição específica não foi objeto de asserção no verificador HTTP. Um DTO de resposta deve ser avaliado.
- **Falha de notificação não impede retorno do cupom:** `NegocioService.java`, linhas 97–133, captura exceções durante geração do QR/email e retorna o cupom. As implementações de email também registram e absorvem exceções. Assim, o retorno do resgate não comprova entrega da notificação. A política de falhas e recuperação deve ser explicitada.

A exposição da senha de aluno/empresa foi confirmada apenas no ambiente local com dados fictícios; os demais pontos decorrem da inspeção de código e de testes de caracterização. Não foi realizado teste de invasão no sistema hospedado dos autores. Correções de autenticação, dados expostos ou entrega de notificações alteram comportamento e precisam ser tratadas separadamente das refatorações exigidas na sprint.

**Evidências:** [LoginController][login], [modelo Aluno][aluno], [NegocioService][negocio], [SMTP][smtp] e [Brevo][brevo].

## 7. Sugestões de melhorias

1. **Remover credenciais do código e avaliar sua revogação.** Parametrizar SMTP e documentar uma caixa de desenvolvimento que não envie mensagens reais.
2. **Revisar o tratamento de senhas e as respostas de login.** Adotar hash adequado e DTOs sem senha, com testes dos contratos e plano para dados existentes.
3. **Corrigir o roteiro de instalação.** Informar o caminho do Compose, os perfis disponíveis, a variável `REACT_APP_API_URL` e os endereços efetivos de implantação.
4. **Criar testes das regras principais.** Cobrir envio, saldo insuficiente, resgate e QR Code; manter os testes de caracterização entregues e ampliá-los, sem assumir cobertura ainda não medida.
5. **Separar montagem de emails e reduzir duplicação.** Revisar as três contribuições abaixo, já abertas em PRs independentes com os contratos atuais preservados.
6. **Melhorar a rastreabilidade dos commits.** Trocar mensagens genéricas como `fixes` por descrições do efeito da mudança; adotar revisão por PR e automatizar build/testes, uma vez que não foram encontrados workflows na base.
7. **Definir a política de falha de emails.** Documentar como detectar e recuperar notificações não entregues; testar separadamente de mudanças puramente estruturais.

## 8. Refatorações entregues — três partes do código

> Os três PRs estão abertos. Os trechos abaixo são recortes do código original e das mudanças efetivamente publicadas. Os testes passaram antes e depois de cada extração; a aprovação e o merge cabem ao grupo avaliado.

### 8.1. Extrair construção da resposta de login

- **Arquivo/local:** `Codigo/backend/src/main/java/br/pucminas/student_coin/controller/LoginController.java`, linhas 43–46, 55–58 e 67–70.
- **Tipo:** Extract Method / remoção de código duplicado.
- **PR:** [#1 — contribuição independente](https://github.com/arthur-am/lab03_sistema_moeda_estudantil/pull/1).

**Antes — exemplo do ramo aluno:**

```java
Map<String, Object> response = new HashMap<>();
response.put("userType", "ALUNO");
response.put("userData", aluno);
return ResponseEntity.ok(response);
```

**Depois — implementado:**

```java
private ResponseEntity<?> respostaLogin(String userType, Object userData) {
    Map<String, Object> response = new HashMap<>();
    response.put("userType", userType);
    response.put("userData", userData);
    return ResponseEntity.ok(response);
}
// No ramo aluno: return respostaLogin("ALUNO", aluno);
```

**Justificativa:** centralizar a estrutura repetida sem alterar status HTTP, chaves JSON ou precedência das buscas. **Verificação executada:** seis testes de login passaram antes/depois e `clean verify` passou com sete testes nesta branch. A correção de segurança dos dados retornados será uma mudança distinta.

### 8.2. Extrair a montagem do email da empresa no resgate

- **Arquivo/local:** `Codigo/backend/src/main/java/br/pucminas/student_coin/service/NegocioService.java`, linhas 125–129; avaliar também o texto do aluno nas linhas 101–120.
- **Tipo:** Extract Method.
- **PR:** [#2 — contribuição independente](https://github.com/arthur-am/lab03_sistema_moeda_estudantil/pull/2).

**Antes:**

```java
String corpoEmailEmpresa = String.format(
    "<h3>Nova Vantagem Resgatada!</h3><p>O aluno <strong>%s</strong> resgatou a vantagem <strong>'%s'</strong>.</p><p>Código para conferência: <strong>%s</strong></p>",
    aluno.getNome(), vantagem.getNome(), cupom.getCodigo()
);
```

**Depois — implementado:**

```java
private String montarCorpoEmailEmpresa(Aluno aluno, Vantagem vantagem, Cupom cupom) {
    return String.format(
        "<h3>Nova Vantagem Resgatada!</h3><p>O aluno <strong>%s</strong> resgatou a vantagem <strong>'%s'</strong>.</p><p>Código para conferência: <strong>%s</strong></p>",
        aluno.getNome(), vantagem.getNome(), cupom.getCodigo()
    );
}
```

**Justificativa:** dar nome à montagem da mensagem e reduzir o conteúdo de apresentação dentro do fluxo de negócio. **Verificação executada:** seis testes comparam o HTML literalmente, destinatários, assuntos, ordem das chamadas, saldo, transação e código lido no PNG. `clean verify` passou com sete testes nesta branch. Os métodos `montarCorpoEmailAluno` e `montarCorpoEmailEmpresa` foram extraídos; o recorte acima mostra o segundo. O tratamento de exceções e os destinatários do QR foram preservados.

### 8.3. Extrair a configuração comum do helper SMTP

- **Arquivo/local:** `Codigo/backend/src/main/java/br/pucminas/student_coin/service/SmtpEmailService.java`, linhas 29–34 e 45–50.
- **Tipo:** Extract Method / remoção de código duplicado.
- **PR:** [#3 — contribuição independente](https://github.com/arthur-am/lab03_sistema_moeda_estudantil/pull/3).

**Antes — exemplo da mensagem simples:**

```java
MimeMessageHelper helper = new MimeMessageHelper(message, false, "UTF-8");
helper.setFrom(senderEmail);
helper.setTo(para);
helper.setSubject(assunto);
helper.setText(corpoHtml, true);
```

**Depois — implementado:**

```java
private MimeMessageHelper prepararMensagem(
        MimeMessage message, boolean multipart,
        String para, String assunto, String corpoHtml) throws MessagingException {
    MimeMessageHelper helper = new MimeMessageHelper(message, multipart, "UTF-8");
    helper.setFrom(senderEmail);
    helper.setTo(para);
    helper.setSubject(assunto);
    helper.setText(corpoHtml, true);
    return helper;
}
```

**Justificativa:** reunir a preparação comum, mantendo `false` para a mensagem simples e `true` para a mensagem com QR. **Verificação executada:** quatro testes inspecionam MIME, conteúdo HTML, endereços, assunto, bytes PNG e recurso inline `qrCodeImage`, além de preservar os caminhos de falha. `clean verify` passou com cinco testes nesta branch. O HTML e a forma de incluir o QR foram preservados.

## 9. Conclusão

O projeto possui organização compreensível por camadas, frontend separado e uma abstração de email com implementações por perfil. O backend compila e os fluxos centrais funcionaram no ambiente local configurado. As maiores dificuldades de reprodução foram a documentação divergente, a configuração ausente no teste padrão e as falhas de instalação/build/testes do frontend no ambiente avaliado.

As três refatorações entregues reduzem duplicação e deixam explícitas a montagem da resposta de login, a construção dos textos do resgate e a preparação das mensagens SMTP. Elas preservam os contratos existentes, inclusive os comportamentos de falha documentados. Os 16 testes de caracterização passaram na base e nas mudanças; com o contexto configurado, a verificação conjunta chegou a 17 testes aprovados. A execução HTTP confirmou persistência, saldos e SMTP real antes/depois.

### Entrega e limites

| Critério Lab05S02 | Evidência | Situação |
|---|---|---|
| Relatório de análise crítica — 2,0 | Este documento, referências, diagnóstico e sugestões | Preparado; pontuação cabe ao professor |
| Três refatorações via PR — 4,0 | PRs #1, #2 e #3, com um commit e testes próprios por PR | Entregues e abertos; merge não é exigido pelo roteiro |
| Histórico durante a aula — 4,0 | Horários reais dos commits e PRs no GitHub | Não demonstrado por esta execução de domingo |

Commits publicados, todos de `lucasnmc12`, em **06/12/2026, UTC−3**:

- `446ebb1` — 17h03min53s — resposta de login.
- `b65aff9` — 17h04min44s — textos de email do resgate.
- `cdda7c3` — 17h05min32s — preparação SMTP.

Os horários não foram alterados para simular atividade de segunda-feira, das 10h40 às 12h20. A conclusão técnica da entrega não garante os pontos desse critério.

A execução visual do frontend e a implantação pública dos autores não são apresentadas como verificadas. As falhas do frontend, as credenciais versionadas e a exposição de senha permanecem sugestões de correção, sem serem misturadas às refatorações. A política de falha de notificações continua a original. Não houve alteração no sistema hospedado do nosso grupo ou no sistema hospedado dos autores. Ao final, o JAR e os dois containers temporários locais da avaliação foram encerrados/removidos, sem envolver os recursos do projeto hospedado.

Se o grupo avaliado solicitar ajustes nos PRs, as solicitações deverão ser examinadas conforme o prazo da atividade. A aceitação dessas contribuições não está sob controle do avaliador.

## 10. Referências

- [Template oficial do relatório de análise crítica](https://github.com/joaopauloaramuni/laboratorio-de-desenvolvimento-de-software/blob/main/TEMPLATES/template_report.md), consultado na preparação inicial em 30/11/2026.
- Roteiro **Sprint 2 — Lab05S02 — Sistema de Moeda Estudantil (Release 3)**, fornecido pelo professor e compartilhado pelo aluno nesta atividade.
- [Árvore do projeto na revisão analisada](https://github.com/arthur-am/lab03_sistema_moeda_estudantil/tree/2cf2adf0fb07257a2fd21ec1ee4c8f6b92b7c3e8).
- [README do projeto][readme].
- [Manifest do backend][pom] e [manifest do frontend][package].
- [Configuração de execução com Compose][compose].
- Fontes específicas ligadas nas seções 3–6 e nos links abaixo. Todos os links de código apontam para a revisão fixa examinada.

[readme]: https://github.com/arthur-am/lab03_sistema_moeda_estudantil/blob/2cf2adf0fb07257a2fd21ec1ee4c8f6b92b7c3e8/README.md
[pom]: https://github.com/arthur-am/lab03_sistema_moeda_estudantil/blob/2cf2adf0fb07257a2fd21ec1ee4c8f6b92b7c3e8/Codigo/backend/pom.xml
[package]: https://github.com/arthur-am/lab03_sistema_moeda_estudantil/blob/2cf2adf0fb07257a2fd21ec1ee4c8f6b92b7c3e8/Codigo/frontend/package.json
[compose]: https://github.com/arthur-am/lab03_sistema_moeda_estudantil/blob/2cf2adf0fb07257a2fd21ec1ee4c8f6b92b7c3e8/Codigo/docker-compose.yml
[api]: https://github.com/arthur-am/lab03_sistema_moeda_estudantil/blob/2cf2adf0fb07257a2fd21ec1ee4c8f6b92b7c3e8/Codigo/frontend/src/services/api.js#L6
[login]: https://github.com/arthur-am/lab03_sistema_moeda_estudantil/blob/2cf2adf0fb07257a2fd21ec1ee4c8f6b92b7c3e8/Codigo/backend/src/main/java/br/pucminas/student_coin/controller/LoginController.java#L35
[negocio]: https://github.com/arthur-am/lab03_sistema_moeda_estudantil/blob/2cf2adf0fb07257a2fd21ec1ee4c8f6b92b7c3e8/Codigo/backend/src/main/java/br/pucminas/student_coin/service/NegocioService.java#L70
[smtp]: https://github.com/arthur-am/lab03_sistema_moeda_estudantil/blob/2cf2adf0fb07257a2fd21ec1ee4c8f6b92b7c3e8/Codigo/backend/src/main/java/br/pucminas/student_coin/service/SmtpEmailService.java#L27
[brevo]: https://github.com/arthur-am/lab03_sistema_moeda_estudantil/blob/2cf2adf0fb07257a2fd21ec1ee4c8f6b92b7c3e8/Codigo/backend/src/main/java/br/pucminas/student_coin/service/BrevoEmailService.java#L33
[aluno]: https://github.com/arthur-am/lab03_sistema_moeda_estudantil/blob/2cf2adf0fb07257a2fd21ec1ee4c8f6b92b7c3e8/Codigo/backend/src/main/java/br/pucminas/student_coin/model/Aluno.java#L30
[teste-back]: https://github.com/arthur-am/lab03_sistema_moeda_estudantil/blob/2cf2adf0fb07257a2fd21ec1ee4c8f6b92b7c3e8/Codigo/backend/src/test/java/br/pucminas/student_coin/StudentCoinApplicationTests.java
[teste-front]: https://github.com/arthur-am/lab03_sistema_moeda_estudantil/blob/2cf2adf0fb07257a2fd21ec1ee4c8f6b92b7c3e8/Codigo/frontend/src/App.test.js
