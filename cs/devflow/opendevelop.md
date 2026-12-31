# Automatizace OpenDevelopu

OpenDevelop hostuje agenta DevFlow. Skript může spustit IDE, otevřít projekt, sestavit ho a přečíst výsledek. Dokumentace OpenDevelopu to využívá k pořizování snímků obrazovky a ke kontrole, že každý příkaz nabídky a každá zkratka uvedené v příručce existují. Skripty jsou ve složce `tests` [dokumentačního repozitáře](https://github.com/lextudio/opendevelop-docs).

## Spuštění IDE pro skript {#start-the-ide-for-a-script}

Spusťte program s tímto nastavením:

| Nastavení | Proč |
|---|---|
| Proměnná prostředí `DEVFLOW_AGENT_PORT=<port>` | Port agenta. Výchozí je 9299. |
| Proměnná prostředí `OD_TEST_MODE=1` | Přeskočí úvodní obrazovku a otázky při prvním spuštění. |
| Argument `-configdir:<folder>` | Nová složka pro nastavení, aby se vaše vlastní nastavení nečetlo ani neměnilo. |
| Argument `-addindir:<folder>` | Načte z jedné složky další doplněk. Volitelné. |

Zvolte volný port, počkejte, až agent odpoví na `GET /api/v1/agent/status`, a počkejte ještě několik sekund: požadavek během spouštění může IDE zablokovat.

## Akce IDE {#actions-of-the-ide}

IDE nabízí více než 500 vlastních akcí. `GET /api/v1/invoke/actions` je vypíše. Jejich názvy začínají na `od.`. Některé z těch, které tyto stránky použily:

| Akce | Co dělá |
|---|---|
| `od.new-solution-dialog`, `od.new-solution-dialog.create` | Otevře okno Nový projekt, vyplní ho a odešle. |
| `od.open-solution`, `od.open-file` | Otevře řešení a soubor. |
| `od.build-solution` | Sestaví a vrátí chyby. |
| `od.run-project`, `od.run-output` | Spustí spouštěný projekt a přečte jeho výstup z konzoly. |
| `od.debug.set-breakpoint`, `od.debug.start`, `od.debug.locals` | Ladění. |
| `od.menu.describe-path` | Vypíše položky nabídky pod cestou ve stromu AddIn, například `/SharpDevelop/Workbench/MainMenu/Build`. |
| `od.unit-test.tree`, `od.unit-test.run` | Panel Testy jednotek. |
| `od.forms-designer.*`, `od.wpf-designer.*` | Ovládání vizuálních návrhářů. |

Akce se volá pomocí `POST /api/v1/invoke/actions/<name>` s tělem `{"args":[...]}`. V odpovědi zkontrolujte `success` a `returnValue`; ticho neznamená úspěch.

Strom oken a ovládacích prvků IDE je na `GET /api/v1/ui/tree`. Jeho meze jsou relativní vůči obsahu okna. Nabídky a další vyskakovací okna jsou samostatné uzly typu `PopupRoot`. `GET /api/v1/ui/screenshot?id=<id>` pořídí snímek okna podle jeho id. V macOS ukazuje jen okna samotného programu a při uzamčené obrazovce jsou snímky prázdné.

## Rezervace v IDE {#the-lease-in-the-ide}

IDE vyžaduje rezervaci jako každý jiný agent: požadavek, který něco mění, bez rezervace, kterou držíte, dostane odpověď „Another DevFlow session is driving this app“, i když ji nedrží nikdo jiný. Viz [Rozhraní HTTP API](http-api.md#lease). IDE kontrolu vypne jen tehdy, když se spustí s `OD_TEST_MODE=1`, což používají dokumentační skripty, takže si rezervaci nikdy nevyžadují. Bez této proměnné si nejdřív vyžádejte rezervaci.
