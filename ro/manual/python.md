# Python

Suplimentul Python adaugă completare, verificări, rulare, depanare și teste pentru fișiere și proiecte Python.

> **Nou și în previzualizare.** Suplimentul face parte din lansarea `v6.0.2` a [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) și funcționează cu OpenDevelop 6.0.0 și mai nou. Instalați-l din **Managerul de suplimente**, după cum descrie [Suplimente adiționale](extra-addins.md).

## De ce aveți nevoie {#what-you-need}

Suplimentul nu conține Python și nici instrumentele sale. Instalați-le dumneavoastră:

- **Python.**
- **ty**, pentru completare, verificări de tip și navigare: `uv tool install ty`. Fără el, un fișier Python este colorat, iar **Lista erorilor** spune că este nevoie de ty.
- **Ruff**, pentru corecturi de lint și formatare. Fără el, ty funcționează singur și nimic nu spune că Ruff lipsește.
- **debugpy**, pentru depanare, instalat în Python-ul care vă rulează programul: `python -m pip install debugpy`.
- **pytest**, pentru teste.

OpenDevelop folosește mediul virtual (`.venv` sau `venv`) de lângă fișier sau de mai sus, iar în caz contrar `python3` din `PATH`. Alegeți altul în **Instrumente > Opțiuni > Python**.

## Rulați și depanați un fișier {#run-and-debug-a-file}

Deschideți un fișier `.py` și alegeți **Depanare > Run Python File** pentru a-l rula în terminal sau **Depanare > Debug Python File** pentru a-l depana cu puncte de întrerupere, execuție pas cu pas, **Call Stack**, **Locals** și **Urmărire**. Ambele sunt și în meniul de clic dreapta al editorului.

**Depanare > Attach to debugpy...** se conectează la un program pornit cu `python -m debugpy --listen 5678 app.py`.

Pagina **Instrumente > Opțiuni > Python** conține interpretorul, argumentele programului, **Just My Code**, unde merge ieșirea și dacă pachetele unui proiect sunt instalate când acesta se deschide.

## Proiecte {#projects}

Fereastra Proiect nou are un șablon **Python Application**. Creează un proiect `.pyproj` cu un `main.py`. **F5** îl depanează, iar **Ctrl+F5** îl rulează. În meniul **Proiect**, **Create Python Environment** creează un mediu virtual, iar **Select Python Interpreter** alege interpretorul proiectului.

## Teste {#tests}

Panoul **Teste unitare** listează testele pytest din proiectele Python și din dosarele care au un fișier de proiect pytest sau Python. Consultați [Testarea unitară](unit-testing.md).

## Ce s-a încercat {#what-was-tried}

Dezvoltatorii au instalat suplimentul cu Managerul de suplimente în OpenDevelop 6.0.2 pe Ubuntu (ARM64). Un fișier `.py` s-a deschis în culori, iar fără ty **Lista erorilor** l-a cerut. Completarea, depanarea, testele și șablonul `.pyproj` nu au fost încercate cu această lansare. Eu nu am încercat acest supliment.
