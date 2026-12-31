# A API HTTP

Todo agente responde às mesmas solicitações em `/api/v1`. As tabelas vêm do README do agente e da lista de rotas dele. Uma coluna ou frase informa quando uma solicitação foi executada para estas páginas. Os exemplos usam a porta 9500 de [Adicionar o DevFlow ao seu aplicativo](add-to-your-app.md). Os corpos são JSON com o cabeçalho `Content-Type: application/json`.

## Observar {#look}

| Solicitação | Resposta |
|---|---|
| `GET /agent/status` (executada) | Framework, versão, porta e o que o agente pode fazer. |
| `GET /ui/tree` (executada) | As janelas e seus controles como uma árvore. Cada nó tem um `id`, um `type`, `text`, `isVisible`, `isEnabled` e `bounds`. |
| `GET /ui/elements/{id}` | Um controle. |
| `GET /ui/screenshot` (executada no OpenDevelop) | Uma captura de tela. Com `?id=<id>`, é a da janela ou do controle com esse id. |
| `GET /ui/query-selector`, `GET /ui/hit-test`, `POST /ui/assert` | Procurar controles com um seletor no estilo CSS, localizar o controle em um ponto e verificar uma condição. |
| `GET /network/requests` | As solicitações HTTP que o aplicativo fez com `DevFlowHttp.CreateClient()`. |

Os pop-ups abertos, como menus e listas suspensas, são nós de nível superior separados, do tipo `PopupRoot`, na árvore. A captura de tela de uma janela não os inclui; peça o pop-up pelo próprio `id` dele.

## Agir {#act}

| Solicitação | Corpo |
|---|---|
| `POST /ui/actions/tap` | `{"elementId":"<id>"}` |
| `POST /ui/actions/fill` | `{"elementId":"<id>","text":"..."}` |
| `POST /ui/actions/clear`, `focus` | `{"elementId":"<id>"}` |
| `POST /ui/actions/key` | `{"elementId":"<id>","key":"Down"}` ou `"text"` |
| `POST /ui/actions/scroll` | `{"id":"<id>","deltaX":0,"deltaY":600}` |
| `POST /ui/actions/click`, `drag`, `move`, `press`, `drag-move`, `release` | Entrada de ponteiro em coordenadas de tela. `drag` faz um gesto completo em uma única solicitação; `press`, `drag-move` e `release` o dividem. |
| `POST /ui/actions/keydown`, `keyup` | Manter pressionada e soltar uma tecla. |
| `POST /ui/actions/batch` | Várias ações em uma única solicitação. |

Um `elementId` também pode ser o nome de um controle que tenha um, por exemplo `NameBox`. Executados no OpenDevelop para a documentação: `tap` e `fill` com um `elementId`, e a captura de tela de uma janela pelo `id` dela. Não executados: `clear`, `focus`, `key`, `scroll`, as ações de ponteiro, `batch`, as consultas e `assert`, e a lista de rede. Os corpos deles estão no README do agente.

## Ações personalizadas {#custom-actions}

| Solicitação | O que faz |
|---|---|
| `GET /invoke/actions` | Lista as ações que o aplicativo marcou com `[DevFlowAction]`, com os parâmetros delas. |
| `POST /invoke/actions/{name}` | Chama uma delas. Corpo `{"args":[...]}`. A resposta tem `success`, `returnValue` e `returnType`. |

## Concessão (lease) {#lease}

Um agente recusa qualquer solicitação que altere o aplicativo, como um toque ou uma chamada a uma ação personalizada, até que o chamador detenha a **concessão** (lease). Solicitações de leitura não precisam de nenhuma. Sem uma concessão, a resposta é o status 409 com `"reason":"lease"` e o texto "Another DevFlow session is driving this app".

Solicite a concessão com um nome de sua escolha e envie o mesmo nome no cabeçalho `X-DevFlow-Lease` de cada solicitação que altera algo:

```bash
curl -X POST -H 'Content-Type: application/json' \
  -d '{"action":"claim","leaseId":"my-script","holderKind":"script","label":"my test"}' \
  http://localhost:9500/api/v1/agent/lease

curl -X POST -H 'Content-Type: application/json' -H 'X-DevFlow-Lease: my-script' \
  -d '{"args":["New title"]}' http://localhost:9500/api/v1/invoke/actions/tip.rename
```

A resposta à solicitação diz `"youHold": true` e `"expiresInMs": 10000`. A concessão é liberada após dez segundos sem nenhuma solicitação, então uma pausa longa precisa de `{"action":"heartbeat","leaseId":"my-script"}`. Devolva-a com `{"action":"release",...}`. `{"action":"status"}` informa quem a detém. Um segundo chamador só pode tomar a concessão do primeiro com `"force": true`.

O texto da resposta é enganoso quando ninguém detém a concessão: ele também aparece quando você não a solicitou. O seu próprio aplicativo pode desligar a verificação com `AgentOptions.RequireMutationLease = false`.

A concessão impede que dois chamadores, por exemplo dois scripts, operem o mesmo aplicativo ao mesmo tempo.
