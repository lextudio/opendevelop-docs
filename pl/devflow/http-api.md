# Interfejs API HTTP

Każdy agent obsługuje te same żądania w ścieżce `/api/v1`. Tabele pochodzą z pliku README agenta i jego listy tras. Kolumna lub zdanie informuje, kiedy żądanie zostało wykonane na potrzeby tych stron. Przykłady używają portu 9500 ze strony [Dodawanie DevFlow do aplikacji](add-to-your-app.md). Treści żądań to JSON z nagłówkiem `Content-Type: application/json`.

## Odczyt {#look}

| Żądanie | Odpowiedź |
|---|---|
| `GET /agent/status` (wykonane) | Platforma, wersja, port i możliwości agenta. |
| `GET /ui/tree` (wykonane) | Okna i ich kontrolki w postaci drzewa. Każdy węzeł ma `id`, `type`, `text`, `isVisible`, `isEnabled` i `bounds`. |
| `GET /ui/elements/{id}` | Jedna kontrolka. |
| `GET /ui/screenshot` (wykonane w OpenDevelop) | Obraz. Z parametrem `?id=<id>` jest to okno lub kontrolka o tym identyfikatorze. |
| `GET /ui/query-selector`, `GET /ui/hit-test`, `POST /ui/assert` | Wyszukiwanie kontrolek za pomocą selektora w stylu CSS, znajdowanie kontrolki w danym punkcie i sprawdzanie warunku. |
| `GET /network/requests` | Żądania HTTP wysłane przez aplikację za pomocą `DevFlowHttp.CreateClient()`. |

Otwarte okienka wyskakujące, takie jak menu i listy rozwijane, są w drzewie osobnymi węzłami najwyższego poziomu typu `PopupRoot`. Zrzut ekranu okna ich nie obejmuje; poproś o okienko wyskakujące według jego własnego `id`.

## Działanie {#act}

| Żądanie | Treść |
|---|---|
| `POST /ui/actions/tap` | `{"elementId":"<id>"}` |
| `POST /ui/actions/fill` | `{"elementId":"<id>","text":"..."}` |
| `POST /ui/actions/clear`, `focus` | `{"elementId":"<id>"}` |
| `POST /ui/actions/key` | `{"elementId":"<id>","key":"Down"}` lub `"text"` |
| `POST /ui/actions/scroll` | `{"id":"<id>","deltaX":0,"deltaY":600}` |
| `POST /ui/actions/click`, `drag`, `move`, `press`, `drag-move`, `release` | Dane wejściowe wskaźnika we współrzędnych ekranu. `drag` wykonuje cały gest w jednym żądaniu; `press`, `drag-move` i `release` dzielą go na części. |
| `POST /ui/actions/keydown`, `keyup` | Przytrzymanie i zwolnienie klawisza. |
| `POST /ui/actions/batch` | Kilka akcji w jednym żądaniu. |

`elementId` może być także nazwą kontrolki, która ją ma, na przykład `NameBox`. Na potrzeby dokumentacji wykonano w OpenDevelop: `tap` i `fill` z `elementId` oraz zrzut ekranu okna według jego `id`. Nie wykonano: `clear`, `focus`, `key`, `scroll`, akcji wskaźnika, `batch`, zapytań i `assert` ani listy żądań sieciowych. Ich treści są w pliku README agenta.

## Akcje niestandardowe {#custom-actions}

| Żądanie | Działanie |
|---|---|
| `GET /invoke/actions` | Zwraca listę akcji, które aplikacja oznaczyła atrybutem `[DevFlowAction]`, wraz z ich parametrami. |
| `POST /invoke/actions/{name}` | Wywołuje jedną z nich. Treść `{"args":[...]}`. Odpowiedź zawiera `success`, `returnValue` i `returnType`. |

## Dzierżawa {#lease}

Agent odrzuca każde żądanie, które zmienia aplikację, na przykład stuknięcie lub wywołanie akcji niestandardowej, dopóki wywołujący nie ma **dzierżawy** (lease). Żądania odczytu jej nie wymagają. Bez dzierżawy odpowiedzią jest stan 409 z `"reason":"lease"` i tekstem „Another DevFlow session is driving this app”.

Zajmij dzierżawę pod wybraną przez siebie nazwą i wysyłaj tę samą nazwę w nagłówku `X-DevFlow-Lease` każdego żądania zmieniającego:

```bash
curl -X POST -H 'Content-Type: application/json' \
  -d '{"action":"claim","leaseId":"my-script","holderKind":"script","label":"my test"}' \
  http://localhost:9500/api/v1/agent/lease

curl -X POST -H 'Content-Type: application/json' -H 'X-DevFlow-Lease: my-script' \
  -d '{"args":["New title"]}' http://localhost:9500/api/v1/invoke/actions/tip.rename
```

Odpowiedź na zajęcie zawiera `"youHold": true` i `"expiresInMs": 10000`. Dzierżawa jest zwalniana po dziesięciu sekundach bez żądania, dlatego przy dłuższej przerwie potrzebne jest `{"action":"heartbeat","leaseId":"my-script"}`. Oddaj ją za pomocą `{"action":"release",...}`. `{"action":"status"}` informuje, kto ją ma. Drugi wywołujący może przejąć dzierżawę od pierwszego tylko z `"force": true`.

Tekst odpowiedzi jest mylący, gdy nikt nie ma dzierżawy: pojawia się także wtedy, gdy jej nie zajęto. Twoja własna aplikacja może wyłączyć to sprawdzanie za pomocą `AgentOptions.RequireMutationLease = false`.

Dzierżawa zapobiega temu, aby dwóch wywołujących, na przykład dwa skrypty, obsługiwało tę samą aplikację w tym samym czasie.
