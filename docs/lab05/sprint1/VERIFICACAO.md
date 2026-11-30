# Verificação — Lab05S01

## Resultado

**Implementação e verificações da Lab05S01 concluídas, incluindo demonstração funcional na nuvem com dados fictícios autorizados.** Após ativar o plano, o usuário autorizou a criação do projeto separado e a aplicação foi publicada na Railway. O domínio HTTPS respondeu 200. A caixa Mailpit tem HTTPS e autenticação: acesso anônimo retorna 401. O ciclo público, a leitura dos QR Codes dos dois emails e a persistência após reinício remoto passaram. Os testes locais e as provas remotas estão discriminados abaixo. Não houve envio a caixas externas nem apresentação ao professor.

## Matriz dos critérios

| Critério | Implementação / artefato | Verificação executada | Estado |
|---|---|---|---|
| Comunicação | Objetos e mensagens numeradas do resgate e worker; [PlantUML](diagramas/comunicacao-trocar-vantagem-qr.puml), SVG e PNG. | Sintaxe e renderização PlantUML; inspeção visual e comparação com métodos reais. | Entregue localmente. |
| Implantação | [Topologia Railway](diagramas/implantacao.puml), SVG, PNG e [instruções](IMPLANTACAO.md). | Sintaxe, renderização e inspeção visual; modelo atualizado para a topologia criada. | Artefato preparado. |
| QR Code | `GeradorQrCode` com ZXing 3.5.4; `NotificacaoService` envia texto e PNG nos dois emails do cupom. | Leitura real do QR em teste e em anexos recebidos por servidor SMTP local; falhas mantêm pendência e saldo original. | Implementado e verificado localmente. |
| Nuvem | Dockerfile, entrypoint, perfil `prod`, `.railway/railway.ts`, volumes e credenciais configuráveis. | Build Docker, 40 testes, HTTP em container, UID 10001 e login após reinício com volume preservado. | Publicação, HTTPS, ciclo completo, leitura dos QR Codes e reinício remoto verificados com autorização. |
| Commits na aula | Commits por responsabilidade com horários reais e intervalos de pelo menos 10 minutos. | Histórico Git. | Execução em domingo; não comprova presença nem garante pontuação de aula. |

## Provas obtidas

- `./mvnw clean verify`: suíte ampliada sem falhas; a verificação final dentro do Docker executou **40 testes, zero falhas, erros ou testes ignorados**. [Registro das suítes](evidencias/testes.json).
- `GeradorQrCodeTest`: gera PNG, lê com ZXing e confirma o mesmo conteúdo, inclusive em nova tentativa. Um código diferente produz conteúdo diferente; entrada ausente é rejeitada.
- `NotificacaoSmtpTest`: abre um servidor SMTP real local, recebe quatro mensagens, confere os dois reconhecimentos sem anexo e percorre o MIME dos dois cupons. Cada PNG decodifica para o código textual persistido. O teste também cobre falha SMTP e nova tentativa sem novo débito.
- `NotificacaoQrCodeTest`: simula falha no gerador; as duas notificações continuam pendentes, a troca é única e o aluno permanece com saldo 60 depois de resgatar por 40 a partir de 100. O mesmo UUID é preservado.
- `python3 scripts/verificar-lab05-http.py`: fluxo real com sessões e CSRF, JAR, H2 temporário e SMTP local. Cadastra vantagem por 40, rejeita saldo insuficiente, envia 120, resgata e mostra saldo 80. A empresa confirma uma vez e a repetição é rejeitada. Os dois emails contêm PNGs iguais, a caixa local mostra as imagens e os dois destinatários recebem o mesmo texto de código. [Resultado](evidencias/fluxo-http.json).
- `ProducaoConfigTest`: servidor HTTP real com perfil `prod,demo`, sessão com `Secure` e `HttpOnly`, professor provisionado com credenciais configuradas, sem criar o professor local padrão.
- Mutação local da política de cookie: alterei temporariamente `server.servlet.session.cookie.secure` para `false`. O teste falhou na asserção esperada; restaurei a configuração e o teste voltou a passar. Não houve publicação dessa mutação.
- `docker build -t moeda-estudantil:lab05 .`: imagem construída com `mvn -B verify`, incluindo os 40 testes.
- `python3 scripts/verificar-container.py`: HTTP 200, cookie seguro, processo Java UID 10001 e autenticação da empresa persistida após reinício. O script usa volume novo e limpa apenas o container e volume criados para o teste. [Resultado](evidencias/container.json).
- Infraestrutura: o formato antigo foi inicialmente validado por JSON Schema e depois substituído por `.railway/railway.ts`, conforme orientação da CLI atual. O plano final não remove recursos nem altera variáveis; preserva os dois volumes e foi aplicado. O volume está declarado em `/app/dados`, com uma réplica em Virginia. O plano pós-aplicação ficou sem mudanças pendentes.
- `plantuml -checkonly`, `-tsvg` e `-tpng`: ambos os diagramas renderizados e inspecionados visualmente.

## Ajustes durante a verificação

O primeiro teste de container usava a porta efêmera anterior ao reinício; foi corrigido para consultar novamente a porta atribuída pelo Docker. O cliente HTTP de teste também precisou permitir o cookie seguro somente na conexão de loopback para acompanhar redirecionamentos; o servidor continuou emitindo `Secure`. Essas correções foram no verificador, sem reduzir a política de produção. A execução corrigida passou.

## Operação e limites

O QR Code é gerado em memória na entrega SMTP, usando `Notificacao.transacao` e o UUID da `TrocaVantagem`. Isso preserva a transação do resgate, o texto dos dois destinatários e os emails dos outros fluxos. Não há nova coluna nem migration. Notificações antigas de resgate ainda pendentes também receberão o QR ao serem entregues pela versão nova; mensagens já enviadas não são reenviadas automaticamente.

O worker pode repetir uma entrega em caso de falha entre a aceitação SMTP e a confirmação no banco; não se garante email exatamente uma vez. H2 em arquivo exige uma instância e volume persistente. O perfil local e o capturador Python continuam disponíveis, agora com exibição dos anexos PNG. A captura local não entrega à internet.

O teste do container verifica o runtime local, não a rede privada Railway, DNS, domínio HTTPS, SMTP na nuvem ou sobrevivência de dados em um redeploy real. A publicação e a resposta HTTPS foram verificadas separadamente. Após as autorizações específicas, também foram verificados o ciclo público, a leitura dos dois QR Codes recebidos pela caixa da nuvem e a persistência após reinício remoto.

## Evidência remota e autorizações

[Metadados da implantação](evidencias/implantacao.json) registram IDs e estados, sem valores de variáveis. Os logs do Mailpit confirmaram a autenticação básica. A revisão automática recusou criar um domínio público para a caixa e executar o teste com dados persistentes sem autorização específica; essas perguntas foram encaminhadas ao usuário. Também foi recusado registrar uma chave SSH: nenhuma foi criada. Nenhuma recusa foi contornada por execução indireta. Depois das autorizações específicas do usuário, o domínio protegido e o teste com dados persistentes foram executados diretamente. Nenhuma chave SSH foi registrada.

## Demonstração pública executada

[Resultado consolidado](evidencias/fluxo-nuvem.json): cadastro de empresa e aluno fictícios, oferta por 40 com foto, rejeição de saldo insuficiente, envio de 120 pelo professor, resgate com saldo 80, extrato, cupom e confirmação única. A caixa recebeu quatro mensagens; os dois PNGs dos emails de cupom foram decodificados com ZXing e ambos resultaram em `ab847587-bc21-49e5-94c9-fa9d09776587`, o mesmo texto salvo na troca. O acesso à caixa sem credenciais retornou 401 e o autenticado retornou 200. Após reiniciar o serviço web, as contas, o saldo, o cupom e a utilização permaneceram. Os dados fictícios ficaram no projeto para apresentação; senhas não foram incluídas nas evidências.
