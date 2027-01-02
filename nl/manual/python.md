# Python

De Python-invoegtoepassing voegt codeaanvulling, controles, uitvoeren, foutopsporing en tests toe voor Python-bestanden en -projecten.

> **Nieuw en preview.** De invoegtoepassing is onderdeel van release `v6.0.2` van [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) en werkt met OpenDevelop 6.0.0 en later. Installeer haar via **Beheer van invoegtoepassingen**, zoals [Extra invoegtoepassingen](extra-addins.md) beschrijft.

## Wat u nodig hebt {#what-you-need}

De invoegtoepassing bevat Python en de bijbehorende tools niet. Installeer ze zelf:

- **Python.**
- **ty**, voor codeaanvulling, typecontroles en navigatie: `uv tool install ty`. Zonder ty wordt een Python-bestand gekleurd en zegt de **Foutenlijst** dat ty nodig is.
- **Ruff**, voor lintcorrecties en opmaak. Zonder Ruff werkt ty alleen en meldt niets dat Ruff ontbreekt.
- **debugpy**, voor foutopsporing, geïnstalleerd in de Python die uw programma uitvoert: `python -m pip install debugpy`.
- **pytest**, voor tests.

OpenDevelop gebruikt de virtuele omgeving (`.venv` of `venv`) naast uw bestand of erboven, en anders `python3` op het `PATH`. Kies een andere in **Extra > Opties > Python**.

## Een bestand uitvoeren en fouten opsporen {#run-and-debug-a-file}

Open een `.py`-bestand en kies **Foutopsporing > Run Python File** om het in de terminal uit te voeren, of **Foutopsporing > Debug Python File** om het te debuggen met onderbrekingspunten, stapsgewijs uitvoeren, **Aanroepstack**, **Lokale variabelen** en **Controle**. Beide staan ook in het contextmenu van de editor.

**Foutopsporing > Attach to debugpy...** maakt verbinding met een programma dat u hebt gestart met `python -m debugpy --listen 5678 app.py`.

De pagina **Extra > Opties > Python** bevat de interpreter, de argumenten van uw programma, **Just My Code**, waar de uitvoer heen gaat, en of de pakketten van een project worden geïnstalleerd wanneer het wordt geopend.

## Projecten {#projects}

Het venster New Project heeft een sjabloon **Python Application**. Het maakt een `.pyproj`-project met een `main.py`. **F5** debugt het en **Ctrl+F5** voert het uit. In het menu **Project** maakt **Create Python Environment** een virtuele omgeving, en **Select Python Interpreter** kiest de interpreter van het project.

## Tests {#tests}

Het paneel **Unittests** toont de pytest-tests van Python-projecten en van mappen met een pytest- of Python-projectbestand. Zie [Unittests](unit-testing.md).

## Wat is geprobeerd {#what-was-tried}

De ontwikkelaars hebben de invoegtoepassing met Beheer van invoegtoepassingen geïnstalleerd in OpenDevelop 6.0.2 onder Ubuntu (ARM64). Een `.py`-bestand werd met kleuren geopend, en zonder ty vroeg de **Foutenlijst** erom. Codeaanvulling, foutopsporing, tests en de `.pyproj`-sjabloon zijn niet geprobeerd met deze release. Ik heb deze invoegtoepassing niet geprobeerd.
