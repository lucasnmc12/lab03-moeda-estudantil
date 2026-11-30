# Contribuições — Lucas Nogueira — Lab05S01

## Primeira etapa: Diagrama de Comunicação

Modelei a troca de vantagem com QR Code a partir do resgate já implementado na Release 2. Usei objetos conectados e mensagens numeradas, preservando os nomes reais do controller, serviços, entidades e repositórios. Separei a transação do resgate da entrega assíncrona dos emails.

Identifiquei explicitamente as partes planejadas: acesso ao código da troca pelo worker, gerador de PNG e email com anexo. O QR Code deve representar o mesmo UUID já salvo no cupom; não criei um identificador paralelo. Registrei os principais erros e o comportamento esperado para tentativas de entrega.

Preparei a fonte PlantUML, as imagens SVG e PNG e uma explicação com referências ao código. Conferi a sintaxe, a renderização e a legibilidade do diagrama. Nesta etapa não implementei QR Code, Diagrama de Implantação ou publicação em nuvem.

Sou o único integrante informado. Usei apoio do Codex/OpenAI na análise e elaboração dos artefatos. O commit registra o horário real da execução; não representa comprovação de presença ou avaliação do professor.

## Continuação: QR Code e preparação da implantação

Implementei o gerador PNG com ZXing e um teste que lê a imagem para conferir o conteúdo. Integrei o anexo aos dois emails do cupom, aproveitando o UUID da troca e a fila transacional existentes. A geração ocorre no worker: se falhar, o saldo e a troca ficam preservados e a notificação continua pendente. Atualizei os templates e a caixa local para mostrar as imagens.

Ampliei o teste SMTP para ler os QR Codes recebidos e rodei um fluxo HTTP completo com banco temporário. Preparei o Dockerfile, a inicialização com usuário sem privilégios, o perfil de produção, o manifesto Railway e o Diagrama de Implantação. Configurei o professor de demonstração por variáveis para evitar a senha local padrão na nuvem.

A suíte chegou a 40 testes aprovados, incluindo o teste do cookie seguro e sua mutação local controlada. Construí a imagem e confirmei que uma empresa continua acessível após reiniciar o container com o volume. Registrei os resultados e as instruções de reprodução.

Autentiquei a CLI Railway com participação do usuário. A primeira tentativa foi recusada por trial expirado; depois que ele ativou o plano, criei o projeto separado, os serviços web e Mailpit e seus volumes. Conferi a região e publiquei a aplicação com resposta HTTPS 200. Migrei a configuração para o formato atual da Railway, preservando os volumes e as variáveis. O SMTP ficou privado e, após autorização específica, publiquei a interface protegida da caixa e executei o ciclo com dados fictícios persistentes. Li os dois QR Codes recebidos, confirmei o mesmo UUID e verifiquei o saldo 80 e o cupom após reiniciar o serviço. Mantive senhas fora do Git e discriminei as provas locais e remotas.

Os commits desta continuação usam `lucasnmc12`, horários reais de domingo e intervalos de pelo menos dez minutos, separados entre gerador, integração de email e preparação da implantação. Isso não comprova participação durante a aula. Continuei usando apoio do Codex/OpenAI e não atribuí essas decisões a correções do professor que não foram fornecidas.
