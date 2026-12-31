# L'API HTTP

Chaque agent répond aux mêmes requêtes sous `/api/v1`. Les tableaux proviennent du README de l'agent et de sa liste de routes. Une colonne ou une phrase indique quand une requête a été exécutée pour ces pages. Les exemples utilisent le port 9500 de [Ajouter DevFlow à votre application](add-to-your-app.md). Les corps sont en JSON avec l'en-tête `Content-Type: application/json`.

## Observer {#look}

| Requête | Réponse |
|---|---|
| `GET /agent/status` (exécutée) | Framework, version, port et ce que l'agent sait faire. |
| `GET /ui/tree` (exécutée) | Les fenêtres et leurs contrôles sous forme d'arborescence. Chaque nœud a un `id`, un `type`, `text`, `isVisible`, `isEnabled` et `bounds`. |
| `GET /ui/elements/{id}` | Un contrôle. |
| `GET /ui/screenshot` (exécutée dans OpenDevelop) | Une image. Avec `?id=<id>`, il s'agit de la fenêtre ou du contrôle qui porte cet identifiant. |
| `GET /ui/query-selector`, `GET /ui/hit-test`, `POST /ui/assert` | Rechercher des contrôles avec un sélecteur de style CSS, trouver le contrôle situé à un point et vérifier une condition. |
| `GET /network/requests` | Les requêtes HTTP que l'application a effectuées avec `DevFlowHttp.CreateClient()`. |

Les fenêtres contextuelles ouvertes, comme les menus et les listes déroulantes, sont des nœuds de premier niveau distincts de type `PopupRoot` dans l'arborescence. La capture d'écran d'une fenêtre ne les inclut pas ; demandez la fenêtre contextuelle par son propre `id`.

## Agir {#act}

| Requête | Corps |
|---|---|
| `POST /ui/actions/tap` | `{"elementId":"<id>"}` |
| `POST /ui/actions/fill` | `{"elementId":"<id>","text":"..."}` |
| `POST /ui/actions/clear`, `focus` | `{"elementId":"<id>"}` |
| `POST /ui/actions/key` | `{"elementId":"<id>","key":"Down"}` ou `"text"` |
| `POST /ui/actions/scroll` | `{"id":"<id>","deltaX":0,"deltaY":600}` |
| `POST /ui/actions/click`, `drag`, `move`, `press`, `drag-move`, `release` | Entrée du pointeur à des coordonnées d'écran. `drag` effectue un geste complet en une seule requête ; `press`, `drag-move` et `release` le décomposent. |
| `POST /ui/actions/keydown`, `keyup` | Maintenir et relâcher une touche. |
| `POST /ui/actions/batch` | Plusieurs actions en une seule requête. |

Un `elementId` peut aussi être le nom d'un contrôle qui en possède un, par exemple `NameBox`. Exécutés sur OpenDevelop pour la documentation : `tap` et `fill` avec un `elementId`, et la capture d'écran d'une fenêtre à partir de son `id`. Non exécutés : `clear`, `focus`, `key`, `scroll`, les actions du pointeur, `batch`, les recherches et `assert`, ainsi que la liste des requêtes réseau. Leurs corps figurent dans le README de l'agent.

## Actions personnalisées {#custom-actions}

| Requête | Ce qu'elle fait |
|---|---|
| `GET /invoke/actions` | Répertorie les actions que l'application a marquées avec `[DevFlowAction]`, avec leurs paramètres. |
| `POST /invoke/actions/{name}` | En appelle une. Corps `{"args":[...]}`. La réponse contient `success`, `returnValue` et `returnType`. |

## Bail {#lease}

Un agent refuse toute requête qui modifie l'application, comme un appui ou l'appel d'une action personnalisée, tant que l'appelant ne détient pas le **bail**. Les requêtes de lecture n'en ont pas besoin. Sans bail, la réponse est le code d'état 409 avec `"reason":"lease"` et le texte « Another DevFlow session is driving this app ».

Prenez le bail avec un nom de votre choix, et envoyez ce même nom dans l'en-tête `X-DevFlow-Lease` de chaque requête de modification :

```bash
curl -X POST -H 'Content-Type: application/json' \
  -d '{"action":"claim","leaseId":"my-script","holderKind":"script","label":"my test"}' \
  http://localhost:9500/api/v1/agent/lease

curl -X POST -H 'Content-Type: application/json' -H 'X-DevFlow-Lease: my-script' \
  -d '{"args":["New title"]}' http://localhost:9500/api/v1/invoke/actions/tip.rename
```

La réponse à la prise du bail indique `"youHold": true` et `"expiresInMs": 10000`. Le bail est libéré après dix secondes sans requête ; une longue pause nécessite donc `{"action":"heartbeat","leaseId":"my-script"}`. Rendez-le avec `{"action":"release",...}`. `{"action":"status"}` indique qui le détient. Un second appelant ne peut prendre le bail au premier qu'avec `"force": true`.

Le texte de la réponse est trompeur lorsque personne ne détient le bail : il apparaît aussi quand vous n'en avez pas pris. Votre propre application peut désactiver la vérification avec `AgentOptions.RequireMutationLease = false`.

Le bail empêche deux appelants, par exemple deux scripts, de manipuler la même application en même temps.
