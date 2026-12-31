# HTTP API

Все агенты отвечают на одни и те же запросы по адресу `/api/v1`. Таблицы взяты из README агента и его списка маршрутов. В столбце или предложении указано, выполнялся ли запрос при подготовке этих страниц. В примерах используется порт 9500 из статьи [Добавление DevFlow в ваше приложение](add-to-your-app.md). Тела запросов — JSON с заголовком `Content-Type: application/json`.

## Просмотр {#look}

| Запрос | Ответ |
|---|---|
| `GET /agent/status` (выполнялся) | Фреймворк, версия, порт и возможности агента. |
| `GET /ui/tree` (выполнялся) | Окна и их элементы управления в виде дерева. У каждого узла есть `id`, `type`, `text`, `isVisible`, `isEnabled` и `bounds`. |
| `GET /ui/elements/{id}` | Один элемент управления. |
| `GET /ui/screenshot` (выполнялся в OpenDevelop) | Снимок. С `?id=<id>` это окно или элемент управления с таким id. |
| `GET /ui/query-selector`, `GET /ui/hit-test`, `POST /ui/assert` | Поиск элементов управления по селектору в стиле CSS, поиск элемента в точке и проверка условия. |
| `GET /network/requests` | HTTP-запросы, которые приложение выполнило с помощью `DevFlowHttp.CreateClient()`. |

Открытые всплывающие окна, например меню и раскрывающиеся списки, — это отдельные узлы верхнего уровня типа `PopupRoot` в дереве. Снимок окна их не включает; запрашивайте всплывающее окно по его собственному `id`.

## Действия {#act}

| Запрос | Тело |
|---|---|
| `POST /ui/actions/tap` | `{"elementId":"<id>"}` |
| `POST /ui/actions/fill` | `{"elementId":"<id>","text":"..."}` |
| `POST /ui/actions/clear`, `focus` | `{"elementId":"<id>"}` |
| `POST /ui/actions/key` | `{"elementId":"<id>","key":"Down"}` или `"text"` |
| `POST /ui/actions/scroll` | `{"id":"<id>","deltaX":0,"deltaY":600}` |
| `POST /ui/actions/click`, `drag`, `move`, `press`, `drag-move`, `release` | Ввод указателем по экранным координатам. `drag` выполняет весь жест одним запросом; `press`, `drag-move` и `release` разделяют его. |
| `POST /ui/actions/keydown`, `keyup` | Удержание и отпускание клавиши. |
| `POST /ui/actions/batch` | Несколько действий в одном запросе. |

`elementId` может быть и именем элемента управления, у которого оно есть, например `NameBox`. При подготовке документации против OpenDevelop выполнялись: `tap` и `fill` с `elementId`, а также снимок окна по его `id`. Не выполнялись: `clear`, `focus`, `key`, `scroll`, действия указателя, `batch`, запросы поиска, `assert` и список сетевых запросов. Их тела описаны в README агента.

## Пользовательские действия {#custom-actions}

| Запрос | Что он делает |
|---|---|
| `GET /invoke/actions` | Перечисляет действия, которые приложение пометило атрибутом `[DevFlowAction]`, вместе с их параметрами. |
| `POST /invoke/actions/{name}` | Вызывает одно действие. Тело — `{"args":[...]}`. В ответе есть `success`, `returnValue` и `returnType`. |

## Аренда {#lease}

Агент отклоняет любой запрос, изменяющий приложение, например касание или вызов пользовательского действия, пока вызывающая сторона не получит **аренду**. Запросы на чтение её не требуют. Без аренды приходит ответ со статусом 409, `"reason":"lease"` и текстом «Another DevFlow session is driving this app».

Получите аренду с выбранным вами именем и передавайте это же имя в заголовке `X-DevFlow-Lease` каждого изменяющего запроса:

```bash
curl -X POST -H 'Content-Type: application/json' \
  -d '{"action":"claim","leaseId":"my-script","holderKind":"script","label":"my test"}' \
  http://localhost:9500/api/v1/agent/lease

curl -X POST -H 'Content-Type: application/json' -H 'X-DevFlow-Lease: my-script' \
  -d '{"args":["New title"]}' http://localhost:9500/api/v1/invoke/actions/tip.rename
```

В ответе на получение аренды есть `"youHold": true` и `"expiresInMs": 10000`. Аренда освобождается после десяти секунд без запросов, поэтому при долгой паузе нужен `{"action":"heartbeat","leaseId":"my-script"}`. Верните её с помощью `{"action":"release",...}`. `{"action":"status"}` сообщает, кто её держит. Второй клиент может забрать аренду у первого только с `"force": true`.

Текст ответа вводит в заблуждение, когда аренду никто не держит: он появляется и тогда, когда вы её просто не получили. Ваше собственное приложение может отключить эту проверку с помощью `AgentOptions.RequireMutationLease = false`.

Аренда не позволяет двум клиентам, например двум скриптам, одновременно управлять одним и тем же приложением.
