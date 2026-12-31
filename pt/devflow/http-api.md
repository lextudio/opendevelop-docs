# A API HTTP

Todos os agentes respondem aos mesmos pedidos em `/api/v1`. As tabelas vêm do README do agente e da sua lista de rotas. Uma coluna ou uma frase indica quando um pedido foi executado para estas páginas. Os exemplos utilizam a porta 9500 de [Adicionar o DevFlow à sua aplicação](add-to-your-app.md). Os corpos são JSON com o cabeçalho `Content-Type: application/json`.

## Observar {#look}

| Pedido | Resposta |
|---|---|
| `GET /agent/status` (executado) | Framework, versão, porta e o que o agente consegue fazer. |
| `GET /ui/tree` (executado) | As janelas e os respetivos controlos em árvore. Cada nó tem um `id`, um `type`, `text`, `isVisible`, `isEnabled` e `bounds`. |
| `GET /ui/elements/{id}` | Um controlo. |
| `GET /ui/screenshot` (executado no OpenDevelop) | Uma captura. Com `?id=<id>` é a janela ou o controlo com esse id. |
| `GET /ui/query-selector`, `GET /ui/hit-test`, `POST /ui/assert` | Procurar controlos com um seletor ao estilo CSS, encontrar o controlo num ponto e verificar uma condição. |
| `GET /network/requests` | Os pedidos HTTP que a aplicação fez com `DevFlowHttp.CreateClient()`. |

Os popups abertos, como menus e listas pendentes, são nós de nível superior separados, do tipo `PopupRoot`, na árvore. Uma captura de ecrã de uma janela não os inclui; peça o popup pelo seu próprio `id`.

## Atuar {#act}

| Pedido | Corpo |
|---|---|
| `POST /ui/actions/tap` | `{"elementId":"<id>"}` |
| `POST /ui/actions/fill` | `{"elementId":"<id>","text":"..."}` |
| `POST /ui/actions/clear`, `focus` | `{"elementId":"<id>"}` |
| `POST /ui/actions/key` | `{"elementId":"<id>","key":"Down"}` ou `"text"` |
| `POST /ui/actions/scroll` | `{"id":"<id>","deltaX":0,"deltaY":600}` |
| `POST /ui/actions/click`, `drag`, `move`, `press`, `drag-move`, `release` | Entrada de ponteiro em coordenadas do ecrã. `drag` faz um gesto completo num só pedido; `press`, `drag-move` e `release` dividem-no. |
| `POST /ui/actions/keydown`, `keyup` | Manter premida e largar uma tecla. |
| `POST /ui/actions/batch` | Várias ações num só pedido. |

Um `elementId` também pode ser o nome de um controlo que o tenha, por exemplo `NameBox`. Executados contra o OpenDevelop para a documentação: `tap` e `fill` com um `elementId`, e a captura de ecrã de uma janela pelo respetivo `id`. Não executados: `clear`, `focus`, `key`, `scroll`, as ações de ponteiro, `batch`, as consultas e `assert`, e a lista de rede. Os respetivos corpos estão no README do agente.

## Ações personalizadas {#custom-actions}

| Pedido | O que faz |
|---|---|
| `GET /invoke/actions` | Apresenta as ações que a aplicação marcou com `[DevFlowAction]`, com os respetivos parâmetros. |
| `POST /invoke/actions/{name}` | Chama uma delas. Corpo `{"args":[...]}`. A resposta tem `success`, `returnValue` e `returnType`. |

## Lease {#lease}

Um agente recusa qualquer pedido que altere a aplicação, como um toque ou uma chamada a uma ação personalizada, até que o chamador detenha o **lease**. Os pedidos de leitura não precisam dele. Sem um lease, a resposta é o estado 409 com `"reason":"lease"` e o texto "Another DevFlow session is driving this app".

Reclame o lease com um nome à sua escolha e envie o mesmo nome no cabeçalho `X-DevFlow-Lease` de cada pedido que altere algo:

```bash
curl -X POST -H 'Content-Type: application/json' \
  -d '{"action":"claim","leaseId":"my-script","holderKind":"script","label":"my test"}' \
  http://localhost:9500/api/v1/agent/lease

curl -X POST -H 'Content-Type: application/json' -H 'X-DevFlow-Lease: my-script' \
  -d '{"args":["New title"]}' http://localhost:9500/api/v1/invoke/actions/tip.rename
```

A resposta à reclamação diz `"youHold": true` e `"expiresInMs": 10000`. O lease é libertado após dez segundos sem um pedido, pelo que uma pausa longa precisa de `{"action":"heartbeat","leaseId":"my-script"}`. Devolva-o com `{"action":"release",...}`. `{"action":"status"}` indica quem o detém. Um segundo chamador só pode tirar o lease ao primeiro com `"force": true`.

O texto da resposta é enganador quando ninguém detém o lease: também aparece quando não reclamou nenhum. A sua própria aplicação pode desativar a verificação com `AgentOptions.RequireMutationLease = false`.

O lease impede que dois chamadores, por exemplo dois scripts, operem a mesma aplicação ao mesmo tempo.
