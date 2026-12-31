# Automatisere OpenDevelop

OpenDevelop har en DevFlow-agent innebygd. Et skript kan starte IDE-en, åpne et prosjekt, bygge det og lese resultatet. Dokumentasjonen til OpenDevelop bruker dette til å ta skjermbildene sine og til å kontrollere at alle menykommandoer og hurtigtaster som brukerhåndboken nevner, finnes. Skriptene ligger i `tests`-mappen i [dokumentasjonsrepositoriet](https://github.com/lextudio/opendevelop-docs).

## Starte IDE-en for et skript {#start-the-ide-for-a-script}

Start programmet med disse innstillingene:

| Innstilling | Hvorfor |
|---|---|
| Miljøvariabelen `DEVFLOW_AGENT_PORT=<port>` | Porten til agenten. Standard er 9299. |
| Miljøvariabelen `OD_TEST_MODE=1` | Hopper over velkomstskjermen og spørsmålene ved første kjøring. |
| Argumentet `-configdir:<folder>` | En ny mappe for innstillingene, slik at dine egne innstillinger verken leses eller endres. |
| Argumentet `-addindir:<folder>` | Laster inn ett tillegg til fra en mappe. Valgfritt. |

Velg en ledig port, vent til agenten svarer på `GET /api/v1/agent/status`, og vent noen sekunder til: En forespørsel under oppstarten kan blokkere IDE-en.

## Handlinger i IDE-en {#actions-of-the-ide}

IDE-en tilbyr mer enn 500 egendefinerte handlinger. `GET /api/v1/invoke/actions` viser dem. Navnene begynner med `od.`. Noen av dem som disse sidene har brukt:

| Handling | Hva den gjør |
|---|---|
| `od.new-solution-dialog`, `od.new-solution-dialog.create` | Åpne vinduet Nytt prosjekt, og fyll det ut og send det inn. |
| `od.open-solution`, `od.open-file` | Åpne en løsning og en fil. |
| `od.build-solution` | Bygg, og returner feilene. |
| `od.run-project`, `od.run-output` | Kjør oppstartsprosjektet og les konsollutdataene. |
| `od.debug.set-breakpoint`, `od.debug.start`, `od.debug.locals` | Feilsøk. |
| `od.menu.describe-path` | List opp menyelementene under en bane i AddIn-treet, for eksempel `/SharpDevelop/Workbench/MainMenu/Build`. |
| `od.unit-test.tree`, `od.unit-test.run` | Panelet Enhetstester. |
| `od.forms-designer.*`, `od.wpf-designer.*` | Betjen de visuelle designerne. |

En handling kalles med `POST /api/v1/invoke/actions/<name>` og innholdet `{"args":[...]}`. Kontroller `success` og `returnValue` i svaret; taushet betyr ikke at det gikk bra.

Treet over vinduer og kontroller i IDE-en ligger på `GET /api/v1/ui/tree`. Avgrensningene er relative til innholdet i vinduet. Menyer og andre sprettoppvinduer er egne noder av typen `PopupRoot`. `GET /api/v1/ui/screenshot?id=<id>` tar et bilde av et vindu ut fra id-en. På macOS viser det bare vinduene til selve programmet, og en låst skjerm gir tomme bilder.

## Leien i IDE-en {#the-lease-in-the-ide}

IDE-en krever leien som alle andre agenter: En forespørsel som endrer noe uten en leie du har, får svaret «Another DevFlow session is driving this app», selv når ingen andre har en. Se [HTTP-API-et](http-api.md#lease). IDE-en slår bare av kontrollen når den starter med `OD_TEST_MODE=1`, og det er det dokumentasjonsskriptene bruker, så de gjør aldri krav på en leie. Uten den variabelen må du gjøre krav på leien først.
