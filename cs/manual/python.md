# Python

Doplněk Python přidává doplňování, kontroly, spouštění, ladění a testy pro soubory a projekty Pythonu.

> **Novinka ve verzi Preview.** Doplněk je součástí vydání `v6.0.2` repozitáře [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) a funguje s OpenDevelopem 6.0.0 a novějším. Nainstalujte ho ze **Správce doplňků**, jak popisuje stránka [Další doplňky](extra-addins.md).

## Co potřebujete {#what-you-need}

Doplněk neobsahuje Python ani jeho nástroje. Nainstalujte si je sami:

- **Python.**
- **ty** pro doplňování, kontroly typů a navigaci: `uv tool install ty`. Bez něj se soubor Pythonu obarví a **Seznam chyb** uvede, že je potřeba ty.
- **Ruff** pro opravy z lintu a formátování. Bez něj funguje ty samotný a nic neupozorní, že Ruff chybí.
- **debugpy** pro ladění, nainstalovaný v Pythonu, který spouští váš program: `python -m pip install debugpy`.
- **pytest** pro testy.

OpenDevelop používá virtuální prostředí (`.venv` nebo `venv`) vedle vašeho souboru nebo výše a jinak `python3` z `PATH`. Jiné zvolíte v **Nástroje > Možnosti > Python**.

## Spuštění a ladění souboru {#run-and-debug-a-file}

Otevřete soubor `.py` a zvolte **Ladění > Run Python File** pro spuštění v terminálu, nebo **Ladění > Debug Python File** pro ladění se zarážkami, krokováním, **Call Stack**, **Locals** a **Sledování**. Obojí je také v kontextové nabídce editoru.

**Ladění > Attach to debugpy...** se připojí k programu, který jste spustili příkazem `python -m debugpy --listen 5678 app.py`.

Stránka **Nástroje > Možnosti > Python** obsahuje interpret, argumenty vašeho programu, **Just My Code**, kam jde výstup a zda se balíčky projektu nainstalují při jeho otevření.

## Projekty {#projects}

Okno Nový projekt obsahuje šablonu **Python Application**. Vytvoří projekt `.pyproj` se souborem `main.py`. **F5** ho ladí a **Ctrl+F5** ho spustí. V nabídce **Projekt** vytvoří **Create Python Environment** virtuální prostředí a **Select Python Interpreter** vybere interpret projektu.

## Testy {#tests}

Panel **Testy jednotek** uvádí testy pytest z projektů Pythonu a ze složek, které mají soubor projektu pytest nebo Pythonu. Viz [Testování jednotek](unit-testing.md).

## Co bylo vyzkoušeno {#what-was-tried}

Vývojáři nainstalovali doplněk Správcem doplňků do OpenDevelopu 6.0.2 v Ubuntu (ARM64). Soubor `.py` se otevřel obarvený a bez ty si ho vyžádal **Seznam chyb**. Doplňování, ladění, testy a šablona `.pyproj` nebyly s tímto vydáním vyzkoušeny. Tento doplněk jsem nezkoušel.
