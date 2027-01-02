# Python

Python-tillägget lägger till komplettering, kontroller, körning, felsökning och tester för Python-filer och -projekt.

> **Nytt och i förhandsversion.** Tillägget ingår i utgåva `v6.0.2` av [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) och fungerar med OpenDevelop 6.0.0 och senare. Installera det från **Tilläggshanteraren**, enligt beskrivningen i [Extra tillägg](extra-addins.md).

## Det här behöver du {#what-you-need}

Tillägget innehåller inte Python eller dess verktyg. Installera dem själv:

- **Python.**
- **ty**, för komplettering, typkontroller och navigering: `uv tool install ty`. Utan det färgläggs en Python-fil, och **Fellista** säger att ty behövs.
- **Ruff**, för lint-korrigeringar och formatering. Utan det fungerar ty ensamt och inget talar om att Ruff saknas.
- **debugpy**, för felsökning, installerat i den Python som kör ditt program: `python -m pip install debugpy`.
- **pytest**, för tester.

OpenDevelop använder den virtuella miljön (`.venv` eller `venv`) bredvid din fil eller ovanför den, och annars `python3` på `PATH`. Välj en annan i **Verktyg > Inställningar > Python**.

## Köra och felsöka en fil {#run-and-debug-a-file}

Öppna en `.py`-fil och välj **Felsök > Run Python File** för att köra den i terminalen, eller **Felsök > Debug Python File** för att felsöka den med brytpunkter, stegning, **Anropsstack**, **Lokala variabler** och **Bevakning**. Båda finns även på redigerarens snabbmeny.

**Felsök > Attach to debugpy...** ansluter till ett program som du startade med `python -m debugpy --listen 5678 app.py`.

Sidan **Verktyg > Inställningar > Python** innehåller tolken, argumenten för ditt program, **Just My Code**, vart utdata går och om paketen för ett projekt installeras när det öppnas.

## Projekt {#projects}

Fönstret Nytt projekt har en mall **Python Application**. Den skapar ett `.pyproj`-projekt med en `main.py`. **F5** felsöker det och **Ctrl+F5** kör det. På menyn **Projekt** skapar **Create Python Environment** en virtuell miljö, och **Select Python Interpreter** väljer projektets tolk.

## Tester {#tests}

Panelen **Enhetstester** listar pytest-testerna i Python-projekt och i mappar som har en pytest- eller Python-projektfil. Se [Enhetstestning](unit-testing.md).

## Vad som har provats {#what-was-tried}

Utvecklarna installerade tillägget med Tilläggshanteraren i OpenDevelop 6.0.2 på Ubuntu (ARM64). En `.py`-fil öppnades med färger, och utan ty efterfrågade **Fellista** det. Komplettering, felsökning, tester och `.pyproj`-mallen har inte provats med den här utgåvan. Jag har inte provat det här tillägget.
