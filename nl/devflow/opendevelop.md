# OpenDevelop automatiseren

OpenDevelop bevat een DevFlow-agent. Een script kan de IDE starten, een project openen, het bouwen en het resultaat lezen. De documentatie van OpenDevelop gebruikt dit om de schermafbeeldingen te maken en om te controleren of elke menuopdracht en sneltoets die de handleiding noemt ook echt bestaat. De scripts staan in de map `tests` van de [documentatie-opslagplaats](https://github.com/lextudio/opendevelop-docs).

## De IDE voor een script starten {#start-the-ide-for-a-script}

Start het programma met deze instellingen:

| Instelling | Waarom |
|---|---|
| Omgevingsvariabele `DEVFLOW_AGENT_PORT=<port>` | De poort van de agent. De standaardwaarde is 9299. |
| Omgevingsvariabele `OD_TEST_MODE=1` | Slaat het welkomstscherm en de vragen bij de eerste keer starten over. |
| Argument `-configdir:<folder>` | Een nieuwe map voor de instellingen, zodat uw eigen instellingen niet worden gelezen of gewijzigd. |
| Argument `-addindir:<folder>` | Laadt nog een invoegtoepassing uit een map. Optioneel. |

Kies een vrije poort, wacht tot de agent antwoordt op `GET /api/v1/agent/status`, en wacht dan nog een paar seconden: een aanvraag tijdens het opstarten kan de IDE blokkeren.

## Acties van de IDE {#actions-of-the-ide}

De IDE biedt meer dan 500 aangepaste acties. `GET /api/v1/invoke/actions` geeft er een lijst van. Hun namen beginnen met `od.`. Enkele acties die deze pagina’s hebben gebruikt:

| Actie | Wat deze doet |
|---|---|
| `od.new-solution-dialog`, `od.new-solution-dialog.create` | Het venster Nieuw project openen, en het invullen en verzenden. |
| `od.open-solution`, `od.open-file` | Een oplossing en een bestand openen. |
| `od.build-solution` | Bouwen en de fouten teruggeven. |
| `od.run-project`, `od.run-output` | Het startproject uitvoeren en de console-uitvoer ervan lezen. |
| `od.debug.set-breakpoint`, `od.debug.start`, `od.debug.locals` | Fouten opsporen. |
| `od.menu.describe-path` | De menu-items onder een pad in de AddIn-structuur weergeven, zoals `/SharpDevelop/Workbench/MainMenu/Build`. |
| `od.unit-test.tree`, `od.unit-test.run` | Het venster Unittests. |
| `od.forms-designer.*`, `od.wpf-designer.*` | De visuele designers bedienen. |

Een actie wordt aangeroepen met `POST /api/v1/invoke/actions/<name>` en de body `{"args":[...]}`. Controleer in het antwoord `success` en `returnValue`; stilte betekent niet dat het gelukt is.

De boom met vensters en besturingselementen van de IDE staat op `GET /api/v1/ui/tree`. De grenzen zijn relatief ten opzichte van de inhoud van het venster. Menu’s en andere pop-ups zijn afzonderlijke knooppunten van het type `PopupRoot`. `GET /api/v1/ui/screenshot?id=<id>` maakt een afbeelding van een venster op basis van zijn id. Op macOS toont deze alleen de vensters van het programma zelf, en een vergrendeld scherm levert lege afbeeldingen op.

## De lease in de IDE {#the-lease-in-the-ide}

De IDE vereist de lease net als elke andere agent: een wijzigende aanvraag zonder lease die u hebt, krijgt het antwoord "Another DevFlow session is driving this app", zelfs wanneer niemand anders er een heeft. Zie [De HTTP-API](http-api.md#lease). De IDE schakelt de controle alleen uit wanneer deze start met `OD_TEST_MODE=1`; dat is wat de documentatiescripts gebruiken, dus die claimen nooit een lease. Claim zonder die variabele eerst de lease.
