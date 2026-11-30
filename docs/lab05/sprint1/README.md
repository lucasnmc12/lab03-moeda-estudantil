# Lab05S01 — Release 3

## Entrega e situação atual

O Diagrama de Comunicação foi integrado à `main` pelo PR #4. Esta continuação implementa o QR Code nos emails de cupom e prepara a implantação da Release 3. **Aplicação publicada na Railway:** [abrir sistema](https://web-production-b339710f.up.railway.app). O fluxo público foi verificado com dados fictícios autorizados, incluindo leitura dos dois QR Codes e persistência após reinício. A [caixa protegida](https://mailpit-production-91270e94.up.railway.app) captura os emails de demonstração.

- [Roteiro original fornecido](roteiro-original.txt)
- [Fonte PlantUML](diagramas/comunicacao-trocar-vantagem-qr.puml)
- [Imagem SVG](diagramas/comunicacao-trocar-vantagem-qr.svg)
- [Imagem PNG](diagramas/comunicacao-trocar-vantagem-qr.png)
- [Diagrama de Implantação](diagramas/implantacao.svg) e [fonte](diagramas/implantacao.puml)
- [Configuração e retomada da publicação](IMPLANTACAO.md)
- [Verificações](VERIFICACAO.md)
- [Contribuições de Lucas](../contribuicoes/lucas-nogueira/sprint1.md)

![Diagrama de Comunicação](diagramas/comunicacao-trocar-vantagem-qr.svg)

## Como explicar o diagrama

Os objetos são ligados por setas, e a numeração indica a ordem das mensagens. Diferentemente de um diagrama de sequência, a posição vertical não representa o tempo e não há linhas de vida. As mensagens `1.1.1` a `1.1.10` acontecem dentro da chamada `1.1: resgatar(email, id)`.

1. O aluno autenticado pede o resgate. O controller chama `VantagemService`, que verifica o perfil, bloqueia os registros envolvidos e valida disponibilidade e saldo.
2. O serviço debita o saldo, cria a troca com um único UUID, salva a troca, renderiza os dois textos e grava as duas notificações. Essas alterações pertencem à mesma transação. Só depois do commit o controller retorna o redirecionamento para os cupons.
3. Em outra execução, `RotinasConfig` aciona `NotificacaoService.entregarPendentes()`. O worker consulta e bloqueia as notificações pendentes. A numeração reinicia em `2`, pois essa entrega não é uma chamada interna do resgate.
4. O worker obtém o código persistido da troca, gera um PNG e envia o texto com o QR Code anexado. O processo se repete para a notificação da empresa usando exatamente o mesmo código. Notificações de reconhecimento de moedas continuam fora dessa geração de QR.
5. O worker registra sucesso ou falha. Uma indisponibilidade de SMTP não refaz o débito nem cria outro cupom. O envio é assíncrono e pode sofrer novas tentativas; não se promete entrega de email exatamente uma vez.

O Diagrama de Comunicação foi atualizado para refletir o código implementado. O Diagrama de Implantação mostra os serviços e volumes criados na Railway, com SMTP privado e interface da caixa protegida por autenticação.

## Correspondência com a implementação

| Participante / mensagem | Referência atual e situação |
|---|---|
| `VantagemController.resgatar` | [Controller](../../../src/main/java/br/edu/pucminas/moeda/controller/VantagemController.java): POST com redirecionamento e tratamento de erro de negócio. |
| `VantagemService.resgatar` | [Serviço](../../../src/main/java/br/edu/pucminas/moeda/servico/VantagemService.java): transação, autorização, disponibilidade, débito, troca e duas notificações. |
| `TrocaVantagem` | [Entidade](../../../src/main/java/br/edu/pucminas/moeda/modelo/TrocaVantagem.java): UUID único e dados da vantagem preservados. |
| `EmailReconhecimento` | [Templates](../../../src/main/java/br/edu/pucminas/moeda/servico/EmailReconhecimento.java): `cupomAluno` e `confirmacaoEmpresa` já existem. |
| `RotinasConfig` / `NotificacaoService` | [Agendamento](../../../src/main/java/br/edu/pucminas/moeda/config/RotinasConfig.java) e [worker](../../../src/main/java/br/edu/pucminas/moeda/servico/NotificacaoService.java): entrega pendente a cada 15 segundos, com bloqueio, controle de tentativas e SMTP. |
| Acesso ao código da troca pelo worker | `Notificacao.getTransacao()` expõe a associação existente; o worker gera QR somente para `TrocaVantagem`. Não houve mudança de schema. |
| `GeradorQrCode.gerarPng(codigo)` | [Serviço implementado](../../../src/main/java/br/edu/pucminas/moeda/servico/GeradorQrCode.java), com ZXing 3.5.4 e teste de leitura do PNG. |
| `JavaMailSender.send(MimeMessage)` | Emails de cupom usam `MimeMessageHelper`, texto UTF-8 e anexo PNG. A imagem é reconstruída em memória a partir do código persistido em cada tentativa. Reconhecimentos de moedas continuam usando `SimpleMailMessage`. |

O QR Code representa **somente o código textual já existente**, sem gerar outro identificador. A geração acontece na entrega SMTP, separada da transação de resgate. Falhas de geração mantêm as notificações pendentes; outros fluxos continuam sem QR Code.

## Fluxos de erro considerados

- Perfil diferente de aluno: acesso negado (403), antes do débito.
- Vantagem indisponível ou saldo insuficiente: mensagem no catálogo, sem troca nem notificações.
- Falha na preparação dos textos ou na persistência durante o resgate: rollback de toda a transação.
- Falha SMTP: notificação permanece pendente; não há novo resgate.
- Falha de geração do QR Code: notificação permanece pendente, sem enviar cupom sem imagem. O teste confirma saldo e código inalterados.

## Verificação do artefato

O PlantUML foi validado e renderizado localmente em SVG e PNG, com inspeção visual da imagem. A correspondência das mensagens existentes foi conferida contra o código e o [diagrama de sequência do resgate da Release 2](../../lab04/sprint3/diagramas/trocar-vantagem.puml). A continuação adiciona geração de QR, anexos MIME, exibição na caixa local e perfil de produção. O schema do banco foi preservado; detalhes e evidências estão na [verificação](VERIFICACAO.md).

Para reproduzir com PlantUML e Graphviz instalados, a partir da raiz:

```sh
plantuml -checkonly docs/lab05/sprint1/diagramas/comunicacao-trocar-vantagem-qr.puml
plantuml -tsvg docs/lab05/sprint1/diagramas/comunicacao-trocar-vantagem-qr.puml
plantuml -tpng docs/lab05/sprint1/diagramas/comunicacao-trocar-vantagem-qr.puml
```

## Situação dos critérios

| Critério do roteiro | Peso | Situação desta etapa |
|---|---|---|
| Diagrama de Comunicação | 1,0 | Artefato preparado e verificado; avaliação cabe ao professor. |
| Diagrama de Implantação | 1,0 | Topologia Railway implantada e diagrama renderizado. |
| Cupons por email com QR Code único | 2,0 | Implementado; leitura do PNG nos dois emails validada por SMTP real local. |
| Implantação em nuvem | 2,0 | Front-end e back-end publicados; ciclo completo, SMTP, QR e persistência verificados na nuvem. |
| Histórico de commits durante a aula | 4,0 | Depende dos horários reais de trabalho; o diagrama não comprova presença nem garante pontuação. |

Prazo informado no roteiro: **30/11/2026 às 23h59**. O código e as verificações locais foram concluídos; a aplicação foi implantada e a demonstração funcional na nuvem passou com dados fictícios autorizados. Não houve envio de email externo. Os commits desta continuação ocorreram no domingo, com horários reais, e não comprovam o critério de aula.
