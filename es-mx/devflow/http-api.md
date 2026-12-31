# La API HTTP

Todos los agentes responden a las mismas solicitudes en `/api/v1`. Las tablas proceden del README del agente y de su lista de rutas. Una columna o una frase indica cuándo se ejecutó una solicitud para estas páginas. Los ejemplos usan el puerto 9500 de [Agregar DevFlow a su aplicación](add-to-your-app.md). Los cuerpos son JSON con el encabezado `Content-Type: application/json`.

## Consultar {#look}

| Solicitud | Respuesta |
|---|---|
| `GET /agent/status` (ejecutada) | Marco, versión, puerto y lo que puede hacer el agente. |
| `GET /ui/tree` (ejecutada) | Las ventanas y sus controles como un árbol. Cada nodo tiene un `id`, un `type`, `text`, `isVisible`, `isEnabled` y `bounds`. |
| `GET /ui/elements/{id}` | Un control. |
| `GET /ui/screenshot` (ejecutada en OpenDevelop) | Una captura. Con `?id=<id>` es la ventana o el control con ese id. |
| `GET /ui/query-selector`, `GET /ui/hit-test`, `POST /ui/assert` | Buscar controles con un selector de estilo CSS, encontrar el control situado en un punto y comprobar una condición. |
| `GET /network/requests` | Las solicitudes HTTP que hizo la aplicación con `DevFlowHttp.CreateClient()`. |

Las ventanas emergentes abiertas, como los menús y las listas desplegables, son nodos de nivel superior independientes de tipo `PopupRoot` en el árbol. La captura de una ventana no las incluye; pida la ventana emergente por su propio `id`.

## Actuar {#act}

| Solicitud | Cuerpo |
|---|---|
| `POST /ui/actions/tap` | `{"elementId":"<id>"}` |
| `POST /ui/actions/fill` | `{"elementId":"<id>","text":"..."}` |
| `POST /ui/actions/clear`, `focus` | `{"elementId":"<id>"}` |
| `POST /ui/actions/key` | `{"elementId":"<id>","key":"Down"}` o `"text"` |
| `POST /ui/actions/scroll` | `{"id":"<id>","deltaX":0,"deltaY":600}` |
| `POST /ui/actions/click`, `drag`, `move`, `press`, `drag-move`, `release` | Entrada del puntero en coordenadas de pantalla. `drag` hace un gesto completo en una sola solicitud; `press`, `drag-move` y `release` lo dividen. |
| `POST /ui/actions/keydown`, `keyup` | Mantener presionada y soltar una tecla. |
| `POST /ui/actions/batch` | Varias acciones en una sola solicitud. |

Un `elementId` puede ser también el nombre de un control que tenga uno, por ejemplo `NameBox`. Ejecutado contra OpenDevelop para la documentación: `tap` y `fill` con un `elementId`, y la captura de una ventana por su `id`. No ejecutado: `clear`, `focus`, `key`, `scroll`, las acciones del puntero, `batch`, las consultas y `assert`, y la lista de red. Sus cuerpos están en el README del agente.

## Acciones personalizadas {#custom-actions}

| Solicitud | Qué hace |
|---|---|
| `GET /invoke/actions` | Enumera las acciones que la aplicación marcó con `[DevFlowAction]`, con sus parámetros. |
| `POST /invoke/actions/{name}` | Llama a una. Cuerpo `{"args":[...]}`. La respuesta tiene `success`, `returnValue` y `returnType`. |

## Concesión (lease) {#lease}

Un agente rechaza cualquier solicitud que cambie la aplicación, como un toque o una llamada a una acción personalizada, hasta que quien llama tenga la **concesión** (lease). Las solicitudes de lectura no la necesitan. Sin concesión, la respuesta es el estado 409 con `"reason":"lease"` y el texto "Another DevFlow session is driving this app".

Solicite la concesión con un nombre de su elección y envíe el mismo nombre en el encabezado `X-DevFlow-Lease` en cada solicitud que haga cambios:

```bash
curl -X POST -H 'Content-Type: application/json' \
  -d '{"action":"claim","leaseId":"my-script","holderKind":"script","label":"my test"}' \
  http://localhost:9500/api/v1/agent/lease

curl -X POST -H 'Content-Type: application/json' -H 'X-DevFlow-Lease: my-script' \
  -d '{"args":["New title"]}' http://localhost:9500/api/v1/invoke/actions/tip.rename
```

La respuesta a la solicitud indica `"youHold": true` y `"expiresInMs": 10000`. La concesión se libera tras diez segundos sin solicitudes, por lo que una pausa larga necesita `{"action":"heartbeat","leaseId":"my-script"}`. Devuélvala con `{"action":"release",...}`. `{"action":"status"}` indica quién la tiene. Un segundo solicitante solo puede quitar la concesión al primero con `"force": true`.

El texto de la respuesta es engañoso cuando nadie tiene la concesión: también aparece cuando usted no la ha solicitado. Su propia aplicación puede desactivar la comprobación con `AgentOptions.RequireMutationLease = false`.

La concesión impide que dos solicitantes, por ejemplo dos scripts, manejen la misma aplicación al mismo tiempo.
