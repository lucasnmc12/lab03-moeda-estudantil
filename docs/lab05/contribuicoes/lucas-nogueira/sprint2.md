# Contribuições — Lucas Nogueira — Lab05S02

Analisei o projeto StudentCoin do grupo de Arthur Araújo Mendonça, Eddie Christian Pereira e Pedro Queiroz Rolim. Registrei a arquitetura, os diagramas, as práticas visíveis no GitHub e as dificuldades de instalação no relatório baseado no template da disciplina. Separei os resultados observados das limitações do ambiente e dos pontos que não foram verificados.

Criei um fork e entreguei três refatorações em branches independentes: construção da resposta de login, montagem dos textos de resgate e preparação comum das mensagens SMTP. Cada contribuição tem seu próprio commit e PR para a main dos autores: [#1](https://github.com/arthur-am/lab03_sistema_moeda_estudantil/pull/1), [#2](https://github.com/arthur-am/lab03_sistema_moeda_estudantil/pull/2) e [#3](https://github.com/arthur-am/lab03_sistema_moeda_estudantil/pull/3). Não integrei esses PRs nem alterei a implantação dos autores.

Preparei 16 testes de caracterização e executei-os antes das refatorações. Cada branch passou no clean verify com o PostgreSQL local e o teste de contexto existente. Também combinei as mudanças apenas numa branch local, com 17 testes aprovados. Repeti o fluxo HTTP antes/depois usando PostgreSQL e Mailpit temporários: login, envio de 120 moedas, resgate de 40, saldo 80 e emails capturados. Li os PNGs recebidos com ZXing para comparar com o código dos cupons.

Documentei as falhas anteriores do frontend, o erro do teste de contexto sem configuração e os pontos de segurança encontrados. Não alterei esses comportamentos para apresentá-los como refatorações. Não medi cobertura percentual nem afirmei ter validado a interface visual que não compilou no ambiente avaliado.

Sou o único integrante informado nesta execução. Usei apoio do Codex/OpenAI na análise, implementação, testes e redação. Os commits e PRs têm horários reais de domingo, 06/12/2026, e não comprovam participação durante o horário de aula.
