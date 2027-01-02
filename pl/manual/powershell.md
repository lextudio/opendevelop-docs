# PowerShell

Dodatek PowerShell dodaje uzupełnianie, sprawdzanie, formatowanie, pomoc, uruchamianie i debugowanie skryptów PowerShell.

> **Nowość, wersja zapoznawcza.** Dodatek jest częścią wydania `v6.0.2` repozytorium [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) i działa z OpenDevelop 6.0.0 i nowszymi. Zainstaluj go z **Menedżera dodatków**, jak opisuje strona [Dodatkowe dodatki](extra-addins.md).

## Czego potrzebujesz {#what-you-need}

[PowerShell](https://learn.microsoft.com/powershell/scripting/install/installing-powershell) 7.4.6 lub nowszy (`pwsh`). Dodatek zawiera PowerShell Editor Services, które zapewnia uzupełnianie i sprawdzanie. Jeśli `pwsh` jest zainstalowany tam, gdzie OpenDevelop go nie znajduje, wybierz go w **Narzędzia > Opcje > PowerShell**.

## Pisanie skryptu {#write-a-script}

Otwórz plik `.ps1`, `.psm1` lub `.psd1`. Otrzymasz uzupełnianie, nawigację i uwagi PSScriptAnalyzer na **Liście błędów**. W menu kontekstowym edytora są też **Show PowerShell Help** i **Expand PowerShell Aliases**.

**Format Document** stosuje styl i opcje z **Narzędzia > Opcje > PowerShell**. Na tej samej stronie są argumenty Twoich skryptów i plik ustawień PSScriptAnalyzer.

## Uruchamianie i debugowanie {#run-and-debug}

- **Debugowanie > Run PowerShell Script** uruchamia skrypt w terminalu.
- **F8** uruchamia zaznaczone wiersze.
- **Debugowanie > Debug PowerShell Script** debuguje go. Skrypt działa w konsoli PowerShell w terminalu, w której można wpisywać polecenia, gdy jest wstrzymany.

## Testy Pester {#pester-tests}

W pliku o nazwie `*.Tests.ps1` polecenie **Run Pester Tests** uruchamia blok `Describe`, `Context` lub `It` w miejscu kursora albo cały plik. **Debug Pester Tests** robi to samo w debugerze. Oba wymagają Pester 5 lub nowszego.

## Co wypróbowano {#what-was-tried}

Programiści zainstalowali dodatek za pomocą Menedżera dodatków w OpenDevelop 6.0.2 w systemie Ubuntu (ARM64) i widzieli uzupełnianie w pliku `.ps1` przy zainstalowanym PowerShell. Debugowania i testów Pester nie wypróbowano w tym wydaniu. Nie wypróbowałem tego dodatku.
