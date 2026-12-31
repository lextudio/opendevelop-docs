# OpenProbe {#openprobe}

OpenProbe profiluje programy .NET. To sam dodatek Profiler z OpenDevelop, bez środowiska IDE. Najpierw przeczytaj [Samodzielne narzędzia](README.md), aby wiedzieć, w jakim jest stanie: zbudowano go i wypróbowano tylko w macOS z procesorem Apple silicon i jeszcze nic nie można pobrać.

## Co można zrobić {#what-you-can-do}

- **Profiluj program:** uruchomić program, z jego argumentami i katalogiem roboczym, i rejestrować go od pierwszej instrukcji. Program to plik wykonywalny, host aplikacji lub plik `.dll` .NET. Wybierz profilowanie **CPU** lub **alokacji**. Środowisko IDE też ma już to polecenie, pod **Analiza > Profiler**.
- **Dołączyć do działającego procesu,** aby profilować CPU lub alokacje.
- Użyć **portu diagnostycznego**, aby poczekać na program, który uruchamiasz samodzielnie.
- Utworzyć **migawkę sterty** lub **zrzut pamięci** procesu.
- Otwierać pliki `.nettrace`, `.gcdump` i pliki zrzutów oraz odczytywać je za pomocą Spostrzeżeń.

## Czego nie ma {#what-it-does-not-have}

Polecenia wymagające projektu lub debugera są w OpenProbe ukryte. W środowisku IDE przykładem jest **Profile Selected Tests**.

## Nie wypróbowano {#not-tried}

- Windows i Linux.
- Ta strona nie mówi, które programy i środowiska uruchomieniowe potrafi profilować. Nie przetestowałem tego na potrzeby tej strony.

## Zobacz też {#see-also}

- [Dodatkowe dodatki](../manual/extra-addins.md): Profiler w środowisku IDE i to, co tam działa.
