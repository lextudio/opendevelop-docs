# Python

Python-tillegget legger til fullføring, kontroller, kjøring, feilsøking og tester for Python-filer og -prosjekter.

> **Nytt og i forhåndsversjon.** Tillegget er en del av utgivelsen `v6.0.2` av [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) og virker med OpenDevelop 6.0.0 og nyere. Installer det fra **Tilleggsadministrasjon**, slik [Ekstra tillegg](extra-addins.md) beskriver.

## Dette trenger du {#what-you-need}

Tillegget inneholder ikke Python eller verktøyene. Installer dem selv:

- **Python.**
- **ty**, for fullføring, typekontroller og navigering: `uv tool install ty`. Uten det fargelegges en Python-fil, og **Feilliste** sier at ty trengs.
- **Ruff**, for lint-rettelser og formatering. Uten det virker ty alene, og ingenting sier at Ruff mangler.
- **debugpy**, for feilsøking, installert i den Python-en som kjører programmet ditt: `python -m pip install debugpy`.
- **pytest**, for tester.

OpenDevelop bruker det virtuelle miljøet (`.venv` eller `venv`) ved siden av filen din eller over den, og ellers `python3` på `PATH`. Velg et annet i **Verktøy > Alternativer > Python**.

## Kjøre og feilsøke en fil {#run-and-debug-a-file}

Åpne en `.py`-fil og velg **Feilsøking > Run Python File** for å kjøre den i terminalen, eller **Feilsøking > Debug Python File** for å feilsøke den med stoppunkter, trinnvis kjøring, **Kallstakk**, **Lokale variabler** og **Overvåking**. Begge finnes også i hurtigmenyen i redigeringsprogrammet.

**Feilsøking > Attach to debugpy...** kobler til et program som du startet med `python -m debugpy --listen 5678 app.py`.

Siden **Verktøy > Alternativer > Python** inneholder tolken, argumentene til programmet ditt, **Just My Code**, hvor utdataene går, og om pakkene til et prosjekt installeres når det åpnes.

## Prosjekter {#projects}

Vinduet New Project har malen **Python Application**. Den lager et `.pyproj`-prosjekt med en `main.py`. **F5** feilsøker det, og **Ctrl+F5** kjører det. På menyen **Prosjekt** lager **Create Python Environment** et virtuelt miljø, og **Select Python Interpreter** velger tolken for prosjektet.

## Tester {#tests}

Panelet **Enhetstester** lister opp pytest-testene i Python-prosjekter og i mapper som har en pytest- eller Python-prosjektfil. Se [Enhetstesting](unit-testing.md).

## Hva som ble prøvd {#what-was-tried}

Utviklerne installerte tillegget med Tilleggsadministrasjon i OpenDevelop 6.0.2 på Ubuntu (ARM64). En `.py`-fil ble åpnet med farger, og uten ty ba **Feilliste** om det. Fullføring, feilsøking, tester og `.pyproj`-malen ble ikke prøvd med denne utgivelsen. Jeg har ikke prøvd dette tillegget.
