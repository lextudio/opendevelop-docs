# Python

A Python kiegészítő kiegészítést, ellenőrzéseket, futtatást, hibakeresést és teszteket ad a Python-fájlokhoz és -projektekhez.

> **Új és előzetes.** A kiegészítő az [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) `v6.0.2` kiadásának része, és az OpenDevelop 6.0.0-s és újabb verzióival működik. Telepítse a **Kiegészítőkezelőből**, az [Extra kiegészítők](extra-addins.md) leírása szerint.

## Amire szüksége van {#what-you-need}

A kiegészítő nem tartalmazza a Pythont és annak eszközeit. Telepítse őket saját maga:

- **Python.**
- **ty** a kiegészítéshez, a típusellenőrzéshez és a navigációhoz: `uv tool install ty`. Nélküle a Python-fájl színezve jelenik meg, és a **Hibalista** jelzi, hogy a ty szükséges.
- **Ruff** a lint-javításokhoz és a formázáshoz. Nélküle a ty egyedül működik, és semmi nem jelzi, hogy a Ruff hiányzik.
- **debugpy** a hibakereséshez, abban a Pythonban telepítve, amely a programját futtatja: `python -m pip install debugpy`.
- **pytest** a tesztekhez.

Az OpenDevelop a fájl mellett vagy fölötte lévő virtuális környezetet (`.venv` vagy `venv`) használja, egyébként a `PATH`-on lévő `python3`-at. Másikat az **Eszközök > Beállítások > Python** oldalon választhat.

## Fájl futtatása és hibakeresése {#run-and-debug-a-file}

Nyisson meg egy `.py` fájlt, és válassza a **Hibakeresés > Run Python File** parancsot a terminálban való futtatáshoz, vagy a **Hibakeresés > Debug Python File** parancsot a töréspontokkal, léptetéssel, **Call Stack**, **Locals** és **Figyelő** panelekkel végzett hibakereséshez. Mindkettő megtalálható a szerkesztő helyi menüjében is.

A **Hibakeresés > Attach to debugpy...** a `python -m debugpy --listen 5678 app.py` paranccsal indított programhoz kapcsolódik.

Az **Eszközök > Beállítások > Python** oldal tartalmazza az értelmezőt, a program argumentumait, a **Just My Code** beállítást, a kimenet helyét és azt, hogy a projekt csomagjai a megnyitásakor települjenek-e.

## Projektek {#projects}

Az Új projekt ablakban van egy **Python Application** sablon. Egy `.pyproj` projektet hoz létre `main.py` fájllal. Az **F5** hibakereséssel indítja, a **Ctrl+F5** futtatja. A **Projekt** menüben a **Create Python Environment** virtuális környezetet hoz létre, a **Select Python Interpreter** pedig kiválasztja a projekt értelmezőjét.

## Tesztek {#tests}

Az **Egységtesztek** panel a Python-projektek, valamint a pytest- vagy Python-projektfájllal rendelkező mappák pytest-tesztjeit sorolja fel. Lásd: [Egységtesztelés](unit-testing.md).

## Amit kipróbáltak {#what-was-tried}

A fejlesztők Ubuntun (ARM64) a Kiegészítőkezelővel telepítették a kiegészítőt az OpenDevelop 6.0.2-be. Egy `.py` fájl színezve nyílt meg, és ty nélkül a **Hibalista** kérte azt. A kiegészítést, a hibakeresést, a teszteket és a `.pyproj` sablont ezzel a kiadással nem próbálták ki. Ezt a kiegészítőt én nem próbáltam ki.
