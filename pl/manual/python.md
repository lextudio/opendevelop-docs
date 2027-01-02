# Python

Dodatek Python dodaje uzupełnianie, sprawdzanie, uruchamianie, debugowanie i testy dla plików i projektów Pythona.

> **Nowość, wersja zapoznawcza.** Dodatek jest częścią wydania `v6.0.2` repozytorium [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) i działa z OpenDevelop 6.0.0 i nowszymi. Zainstaluj go z **Menedżera dodatków**, jak opisuje strona [Dodatkowe dodatki](extra-addins.md).

## Czego potrzebujesz {#what-you-need}

Dodatek nie zawiera Pythona ani jego narzędzi. Zainstaluj je samodzielnie:

- **Python.**
- **ty** do uzupełniania, sprawdzania typów i nawigacji: `uv tool install ty`. Bez niego plik Pythona jest kolorowany, a **Lista błędów** informuje, że potrzebne jest ty.
- **Ruff** do poprawek lintera i formatowania. Bez niego ty działa samo i nic nie informuje o braku Ruff.
- **debugpy** do debugowania, zainstalowany w Pythonie, który uruchamia Twój program: `python -m pip install debugpy`.
- **pytest** do testów.

OpenDevelop używa środowiska wirtualnego (`.venv` lub `venv`) obok Twojego pliku lub wyżej, a w przeciwnym razie `python3` z `PATH`. Inne wybierzesz w **Narzędzia > Opcje > Python**.

## Uruchamianie i debugowanie pliku {#run-and-debug-a-file}

Otwórz plik `.py` i wybierz **Debugowanie > Run Python File**, aby uruchomić go w terminalu, albo **Debugowanie > Debug Python File**, aby debugować go z punktami przerwania, wykonywaniem krokowym, **Call Stack**, **Locals** i **Śledzenie**. Oba polecenia są też w menu kontekstowym edytora.

**Debugowanie > Attach to debugpy...** łączy się z programem uruchomionym poleceniem `python -m debugpy --listen 5678 app.py`.

Strona **Narzędzia > Opcje > Python** zawiera interpreter, argumenty Twojego programu, **Just My Code**, miejsce wyświetlania danych wyjściowych oraz to, czy pakiety projektu są instalowane przy jego otwieraniu.

## Projekty {#projects}

Okno Nowy projekt ma szablon **Python Application**. Tworzy projekt `.pyproj` z plikiem `main.py`. **F5** go debuguje, a **Ctrl+F5** uruchamia. W menu **Projekt** polecenie **Create Python Environment** tworzy środowisko wirtualne, a **Select Python Interpreter** wybiera interpreter projektu.

## Testy {#tests}

Panel **Testy jednostkowe** wyświetla testy pytest z projektów Pythona oraz z folderów, które mają plik projektu pytest lub Pythona. Zobacz [Testowanie jednostkowe](unit-testing.md).

## Co wypróbowano {#what-was-tried}

Programiści zainstalowali dodatek za pomocą Menedżera dodatków w OpenDevelop 6.0.2 w systemie Ubuntu (ARM64). Plik `.py` otworzył się z kolorowaniem, a bez ty **Lista błędów** o niego prosiła. Uzupełniania, debugowania, testów i szablonu `.pyproj` nie wypróbowano w tym wydaniu. Nie wypróbowałem tego dodatku.
