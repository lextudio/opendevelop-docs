# Automatisera OpenDevelop

OpenDevelop har en inbyggd DevFlow-agent. Ett skript kan starta utvecklingsmiljön, öppna ett projekt, bygga det och läsa resultatet. Dokumentationen för OpenDevelop använder detta för att ta sina skärmbilder och för att kontrollera att varje menykommando och kortkommando som handboken nämner finns. Skripten finns i mappen `tests` i [dokumentationens lagringsplats](https://github.com/lextudio/opendevelop-docs).

## Starta utvecklingsmiljön för ett skript {#start-the-ide-for-a-script}

Starta programmet med dessa inställningar:

| Inställning | Varför |
|---|---|
| Miljövariabeln `DEVFLOW_AGENT_PORT=<port>` | Agentens port. Standard är 9299. |
| Miljövariabeln `OD_TEST_MODE=1` | Hoppar över startskärmen och frågorna vid första körningen. |
| Argumentet `-configdir:<folder>` | En ny mapp för inställningarna, så att dina egna inställningar varken läses eller ändras. |
| Argumentet `-addindir:<folder>` | Läser in ytterligare ett tillägg från en mapp. Valfritt. |

Välj en ledig port, vänta tills agenten svarar på `GET /api/v1/agent/status` och vänta några sekunder till: en förfrågan under starten kan blockera utvecklingsmiljön.

## Utvecklingsmiljöns åtgärder {#actions-of-the-ide}

Utvecklingsmiljön erbjuder fler än 500 anpassade åtgärder. `GET /api/v1/invoke/actions` listar dem. Deras namn börjar med `od.`. Några av dem som dessa sidor har använt:

| Åtgärd | Vad den gör |
|---|---|
| `od.new-solution-dialog`, `od.new-solution-dialog.create` | Öppnar fönstret Nytt projekt, respektive fyller i och skickar det. |
| `od.open-solution`, `od.open-file` | Öppnar en lösning och en fil. |
| `od.build-solution` | Bygger och returnerar felen. |
| `od.run-project`, `od.run-output` | Kör startprojektet och läser dess konsolutdata. |
| `od.debug.set-breakpoint`, `od.debug.start`, `od.debug.locals` | Felsöker. |
| `od.menu.describe-path` | Listar menyobjekten under en sökväg i tilläggsträdet, till exempel `/SharpDevelop/Workbench/MainMenu/Build`. |
| `od.unit-test.tree`, `od.unit-test.run` | Panelen Enhetstester. |
| `od.forms-designer.*`, `od.wpf-designer.*` | Styr de visuella designerna. |

En åtgärd anropas med `POST /api/v1/invoke/actions/<name>` och brödtexten `{"args":[...]}`. Kontrollera `success` och `returnValue` i svaret; tystnad betyder inte att det lyckades.

Utvecklingsmiljöns fönster- och kontrollträd finns på `GET /api/v1/ui/tree`. Dess gränser är relativa till fönstrets innehåll. Menyer och andra popupfönster är separata noder av typen `PopupRoot`. `GET /api/v1/ui/screenshot?id=<id>` tar en bild av ett fönster utifrån dess id. På macOS visar den bara programmets egna fönster, och en låst skärm ger tomma bilder.

## Lånet i utvecklingsmiljön {#the-lease-in-the-ide}

Utvecklingsmiljön kräver lånet som vilken annan agent som helst: en förfrågan som ändrar något utan att du har ett lån får svaret "Another DevFlow session is driving this app", även när ingen annan har något. Se [HTTP-API:et](http-api.md#lease). Utvecklingsmiljön stänger av kontrollen endast när den startas med `OD_TEST_MODE=1`, vilket dokumentationsskripten gör, så de tar aldrig något lån. Utan den variabeln tar du lånet först.
