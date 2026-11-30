# Relatório de Análise Crítica do Projeto — StudentCoin

> **Versão inicial — Lab05S02 — 30/11/2026.** Este documento registra a análise parcial realizada até esta data. As refatorações são propostas, não entregas concluídas. Não há Pull Requests de contribuição abertos nesta etapa.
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
- **Escopo realizado:** leitura do README, manifests, Compose, Dockerfiles, configurações selecionadas, serviços de negócio e email, controller de login, modelos e arquivos de teste; inspeção dos commits recentes; validação estática do Compose e compilação do backend.
- **Ainda pendente:** execução integrada isolada, build e testes do frontend, execução dos testes do backend, validação funcional dos fluxos, conferência dos diagramas contra o código e exame do histórico colaborativo no GitHub.

### Pull Requests submetidos

| Integrante | Refatoração candidata | Link do PR | Situação |
|---|---|---|---|
| Lucas Nogueira | Extrair construção da resposta de login | Ainda não aberto | Proposta |
| Lucas Nogueira | Extrair montagem dos textos de email do resgate | Ainda não aberto | Proposta |
| Lucas Nogueira | Extrair configuração comum das mensagens SMTP | Ainda não aberto | Proposta |

O fluxo previsto é criar um fork e três branches independentes a partir da base do grupo avaliado. Cada refatoração terá commit, verificação e PR próprios para a `main` original. A aceitação dos PRs cabe aos autores. Nenhum fork ou PR de contribuição foi criado nesta análise inicial.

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

**Pendente de análise.** Não foi inspecionado o histórico completo de Issues, labels ou milestones. Não é possível concluir que o grupo não utilizou esses recursos.

### 4.3. Pull Requests e branches

O clone foi obtido da `main` e estava sem alterações locais após a compilação. A qualidade dos PRs, as revisões, os vínculos com Issues e a política de branches ainda precisam ser examinados no GitHub. Não há evidência suficiente para avaliar a participação individual dos autores.

### 4.4. Commits e versionamento

Na amostra dos oito commits mais recentes aparecem mensagens como `fixes`, `fix CORS` e `fix frontend`. Mensagens como `fixes` não esclarecem qual parte mudou ou a razão da alteração, dificultando a consulta ao histórico. Essa observação se limita à amostra; tags, releases e o restante do histórico ainda não foram avaliados.

## 5. Dificuldade para configuração do ambiente

### 5.1. Linguagem e ferramentas de build

O projeto declara Java 17. A primeira tentativa local encontrou duas limitações da máquina de avaliação: Java não selecionado no ambiente padrão e bloqueio de escrita do wrapper em `~/.m2`. Esses problemas **não são falhas do projeto**.

Após selecionar o JDK 21 já instalado e permitir ao Maven acessar o cache e baixar dependências, o backend foi compilado com alvo Java 17, conforme o manifest. O comando efetivamente utilizado, a partir de `Codigo/backend`, foi:

```sh
JAVA_HOME=/opt/homebrew/opt/openjdk@21/libexec/openjdk.jdk/Contents/Home \
  bash mvnw -B -DskipTests package
```

Resultado observado: **`BUILD SUCCESS`**, com compilação de 32 arquivos de produção e um arquivo de teste, e geração de `target/student-coin-0.0.1-SNAPSHOT.jar`. O log terminou em **30/11/2026 às 11h57min56s, UTC−3**. O build não comprova execução em Java 17: foi realizado com JDK 21 e alvo 17.

**Os testes foram explicitamente desabilitados.** A compilação do arquivo de teste não significa que o teste passou.

### 5.2. Persistência e variáveis de ambiente

O perfil `dev` aponta para o hostname `db`, compatível com a rede do Compose. Uma execução do JAR diretamente na máquina exigirá configurar o endereço local do PostgreSQL. O Compose fornece as variáveis de banco e ativa o perfil `dev`.

Foi identificada uma credencial SMTP literal no arquivo de configuração de desenvolvimento. O valor não é reproduzido neste relatório, não foi utilizado e sua validade não foi testada. Antes de subir o ambiente integrado, será necessário sobrescrever o transporte de email para uma caixa local isolada. Os autores devem avaliar a revogação da credencial e sua substituição por variável de ambiente.

### 5.3. Tentativas realizadas e próximos passos

| Verificação | Resultado obtido | Limite da evidência |
|---|---|---|
| Clonar o repositório público | Concluído | Base fixada no commit indicado na seção 2 |
| `docker compose config --quiet`, na raiz | Falhou: arquivo não encontrado | Confirma a divergência de diretório do README |
| `docker compose -f Codigo/docker-compose.yml config --quiet` | Concluído, com aviso de atributo `version` obsoleto | Valida configuração; não inicia containers |
| Consultar o daemon Docker | Acesso ao socket bloqueado pelo ambiente de execução | Não comprova indisponibilidade ou defeito do Docker/projeto |
| Empacotar backend com `-DskipTests` | `BUILD SUCCESS` | Testes e inicialização da aplicação não executados |
| Instalar/buildar/testar frontend | Pendente | Não há resultado a atribuir |
| Executar PostgreSQL + backend + frontend | Pendente | Fluxos funcionais ainda não demonstrados |

Para a próxima etapa, o comando de Compose deverá indicar `Codigo/docker-compose.yml` explicitamente, com isolamento de nomes, portas e volume, além da substituição do SMTP. Nenhuma configuração foi alterada no repositório avaliado.

## 6. Análise de qualidade do código e testes

### 6.1. Design, coesão e duplicação

- **Resposta de login repetida:** `LoginController.java`, linhas 43–46, 55–58 e 67–70, repete a criação de um mapa com `userType` e `userData`. Um método privado pode reunir essa montagem sem alterar os retornos nem a ordem de busca dos perfis.
- **Método de resgate com responsabilidades distintas:** `NegocioService.java`, linhas 70–135, mistura persistência, geração do cupom e QR Code e construção de HTML. Extrair a montagem dos textos reduz o volume do método, mantendo o fluxo transacional no serviço.
- **Configuração SMTP repetida:** `SmtpEmailService.java`, linhas 29–34 e 45–50, repete remetente, destinatário, assunto e corpo. A extração deve preservar o modo simples/multipart, UTF-8 e o tratamento atual de falhas.

São oportunidades de manutenção sustentadas por trechos específicos. Ainda não foi realizada uma avaliação completa dos princípios SOLID em todo o projeto.

**Evidências:** [LoginController][login], [NegocioService][negocio] e [SmtpEmailService][smtp].

### 6.2. Testabilidade e cobertura

No backend foi localizado um teste `contextLoads`, anotado com `@SpringBootTest`, sem asserções específicas das regras de negócio. No frontend, `App.test.js` busca o texto `learn react`, típico do exemplo inicial do Create React App. Seu resultado ainda não foi executado, portanto não se afirma que falha.

Nos arquivos de teste examinados não foram encontrados testes específicos de envio de moedas, saldo insuficiente, resgate ou conteúdo do QR Code. **Não foi medida cobertura** e nenhum percentual é atribuído. A execução das suítes e a definição de testes de caracterização para as três refatorações são pendências.

**Evidências:** [teste de contexto do backend][teste-back] e [teste do frontend][teste-front].

### 6.3. Segurança e tratamento de erros

- **Credencial no versionamento:** há configuração SMTP com credencial literal no perfil de desenvolvimento. Não foi feita autenticação para validar esse segredo. A recomendação é revogar/substituir a credencial e usar variável de ambiente, sem copiar seu conteúdo para outros documentos.
- **Comparação direta de senhas:** `LoginController.java`, linhas 41, 54 e 66, usa `getSenha().equals(request.senha())`. Não há verificação de hash nesse fluxo. Recomenda-se analisar a adoção de hash de senha e a compatibilidade com os cadastros existentes.
- **Retorno das entidades no login:** o controller inclui a entidade em `userData`. O modelo `Aluno` possui campo `senha`, Lombok `@Data` e não declara exclusão JSON nesse campo. A análise estática indica risco de exposição na resposta; a confirmação HTTP e a revisão dos demais perfis ainda estão pendentes. Um DTO de resposta deve ser avaliado.
- **Falha de notificação não impede retorno do cupom:** `NegocioService.java`, linhas 97–133, captura exceções durante geração do QR/email e retorna o cupom. As implementações de email também registram e absorvem exceções. Assim, o retorno do resgate não comprova entrega da notificação. A política de falhas e recuperação deve ser explicitada.

Esses pontos são observações de código, não resultados de um teste de invasão. Correções de autenticação, dados expostos ou entrega de notificações alteram comportamento e precisam ser tratadas separadamente das refatorações exigidas na sprint.

**Evidências:** [LoginController][login], [modelo Aluno][aluno], [NegocioService][negocio], [SMTP][smtp] e [Brevo][brevo].

## 7. Sugestões de melhorias

1. **Remover credenciais do código e avaliar sua revogação.** Parametrizar SMTP e documentar uma caixa de desenvolvimento que não envie mensagens reais.
2. **Revisar o tratamento de senhas e as respostas de login.** Adotar hash adequado e DTOs sem senha, com testes dos contratos e plano para dados existentes.
3. **Corrigir o roteiro de instalação.** Informar o caminho do Compose, os perfis disponíveis, a variável `REACT_APP_API_URL` e os endereços efetivos de implantação.
4. **Criar testes das regras principais.** Cobrir envio, saldo insuficiente, resgate e QR Code; caracterizar o comportamento antes de refatorar, sem assumir cobertura ainda não medida.
5. **Separar montagem de emails e reduzir duplicação.** Aplicar as três propostas abaixo em PRs independentes, preservando os contratos atuais.
6. **Melhorar a rastreabilidade dos commits.** Trocar mensagens genéricas como `fixes` por descrições do efeito da mudança; avaliar PRs e automação após concluir a inspeção desses recursos.
7. **Definir a política de falha de emails.** Documentar como detectar e recuperar notificações não entregues; testar separadamente de mudanças puramente estruturais.

## 8. Refatorações propostas — três partes do código

> As três opções abaixo são **candidatas**, sujeitas à conclusão do levantamento e à caracterização do comportamento. Os trechos “depois” são propostas ilustrativas, ainda não aplicadas nem testadas. Não devem ser apresentados como implementações concluídas.

### 8.1. Extrair construção da resposta de login

- **Arquivo/local:** `Codigo/backend/src/main/java/br/pucminas/student_coin/controller/LoginController.java`, linhas 43–46, 55–58 e 67–70.
- **Tipo:** Extract Method / remoção de código duplicado.
- **PR:** ainda não aberto.

**Antes — exemplo do ramo aluno:**

```java
Map<String, Object> response = new HashMap<>();
response.put("userType", "ALUNO");
response.put("userData", aluno);
return ResponseEntity.ok(response);
```

**Depois — proposta:**

```java
private ResponseEntity<?> respostaLogin(String userType, Object userData) {
    Map<String, Object> response = new HashMap<>();
    response.put("userType", userType);
    response.put("userData", userData);
    return ResponseEntity.ok(response);
}
// No ramo aluno: return respostaLogin("ALUNO", aluno);
```

**Justificativa:** centralizar a estrutura repetida sem alterar status HTTP, chaves JSON ou precedência das buscas. **Verificação planejada:** comparar respostas nos três perfis e no caso inválido. A correção de segurança dos dados retornados será uma mudança distinta.

### 8.2. Extrair a montagem do email da empresa no resgate

- **Arquivo/local:** `Codigo/backend/src/main/java/br/pucminas/student_coin/service/NegocioService.java`, linhas 125–129; avaliar também o texto do aluno nas linhas 101–120.
- **Tipo:** Extract Method.
- **PR:** ainda não aberto.

**Antes:**

```java
String corpoEmailEmpresa = String.format(
    "<h3>Nova Vantagem Resgatada!</h3><p>O aluno <strong>%s</strong> resgatou a vantagem <strong>'%s'</strong>.</p><p>Código para conferência: <strong>%s</strong></p>",
    aluno.getNome(), vantagem.getNome(), cupom.getCodigo()
);
```

**Depois — proposta:**

```java
private String montarCorpoEmailEmpresa(Aluno aluno, Vantagem vantagem, Cupom cupom) {
    return String.format(
        "<h3>Nova Vantagem Resgatada!</h3><p>O aluno <strong>%s</strong> resgatou a vantagem <strong>'%s'</strong>.</p><p>Código para conferência: <strong>%s</strong></p>",
        aluno.getNome(), vantagem.getNome(), cupom.getCodigo()
    );
}
```

**Justificativa:** dar nome à montagem da mensagem e reduzir o conteúdo de apresentação dentro do fluxo de negócio. **Verificação planejada:** comparar o HTML literalmente e preservar destinatários, assuntos, ordem das chamadas, saldo, transações e código do cupom. Não mudar o tratamento de exceções ou adicionar envio de QR para outro destinatário nesta refatoração.

### 8.3. Extrair a configuração comum do helper SMTP

- **Arquivo/local:** `Codigo/backend/src/main/java/br/pucminas/student_coin/service/SmtpEmailService.java`, linhas 29–34 e 45–50.
- **Tipo:** Extract Method / remoção de código duplicado.
- **PR:** ainda não aberto.

**Antes — exemplo da mensagem simples:**

```java
MimeMessageHelper helper = new MimeMessageHelper(message, false, "UTF-8");
helper.setFrom(senderEmail);
helper.setTo(para);
helper.setSubject(assunto);
helper.setText(corpoHtml, true);
```

**Depois — proposta:**

```java
private MimeMessageHelper prepararMensagem(
        MimeMessage message, boolean multipart,
        String para, String assunto, String corpoHtml) throws jakarta.mail.MessagingException {
    MimeMessageHelper helper = new MimeMessageHelper(message, multipart, "UTF-8");
    helper.setFrom(senderEmail);
    helper.setTo(para);
    helper.setSubject(assunto);
    helper.setText(corpoHtml, true);
    return helper;
}
```

**Justificativa:** reunir a preparação comum, mantendo `false` para a mensagem simples e `true` para a mensagem com QR. **Verificação planejada:** inspecionar MIME, conteúdo HTML, endereços, assunto e recurso inline `qrCodeImage`, além de preservar os caminhos de falha. Não modificar o HTML ou a forma de exibir o QR nesta extração.

## 9. Conclusão parcial

O projeto apresenta separação entre frontend e backend, organização do backend em camadas, transporte de email intercambiável por perfil e build do backend concluído no ambiente de avaliação. Os principais achados iniciais são divergências nas instruções de instalação, repetição de código e concentração de responsabilidades no resgate, além de pontos de atenção no tratamento de credenciais e senhas.

A aplicação ainda não foi executada de ponta a ponta nesta avaliação. Não há resultados de testes funcionais, percentual de cobertura, refatorações implementadas ou PRs de contribuição. A conclusão final dependerá dessas verificações e do exame das práticas colaborativas no GitHub.

### Pendências para concluir a sprint

- Executar o ambiente com banco e SMTP isolados e registrar os passos reproduzíveis.
- Executar e documentar builds e testes de backend e frontend, distinguindo falhas anteriores de regressões.
- Examinar Issues, PRs, revisões, branches, tags, releases e os diagramas.
- Confirmar as três refatorações, criar testes de caracterização e implementá-las em branches independentes.
- Abrir os três PRs no repositório original e substituir as propostas pelos diffs e resultados reais.
- Atualizar este relatório no próprio repositório com links e evidências finais.
- Registrar os horários reais de commits e PRs; este relatório não garante a pontuação do critério de atividade em aula.

## 10. Referências

- [Template oficial do relatório de análise crítica](https://github.com/joaopauloaramuni/laboratorio-de-desenvolvimento-de-software/blob/main/TEMPLATES/template_report.md), consultado em 30/11/2026.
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
