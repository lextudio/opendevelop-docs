# Kolorowanie i uzupełnianie w plikach Dockerfile

To część dodatku Container Manager, jednego z [dodatkowych dodatków](extra-addins.md), który wymaga OpenDevelop 6.0.0 lub nowszego.

OpenDevelop koloruje pliki Dockerfile za pomocą samego dodatku. Uzupełnianie, podpowiedzi po najechaniu, problemy, formatowanie i konspekt wymagają serwera językowego, którego OpenDevelop nie instaluje. Docker nie jest potrzebny.

## Które pliki {#which-files}

Dodatek przyjmuje te nazwy, bez względu na wielkość liter:

- `Dockerfile` i `Dockerfile.*`
- `Containerfile` i `Containerfile.*`
- `*.dockerfile` i `*.containerfile`

Plik, którego rozszerzenie należy do innego języka, pozostaje przy tym języku. `Dockerfile.cs` to plik C#.

## Co daje serwer językowy {#what-the-language-server-gives-you}

Z serwerem językowym plik Dockerfile ma:

- Problemy na **Liście błędów** i jako podkreślenia faliste. Znikają po poprawieniu tekstu.
- Uzupełnianie na żądanie i podczas pisania.
- Informacje po najechaniu.
- Przejdź do definicji. Na `COPY --from=build` przechodzi do etapu o nazwie `build`.
- Formatowanie, które wcina wiersze kontynuacji.
- Kolorowanie semantyczne.
- Panel **Konspekt**.
- Zmianę nazwy. Umieść kursor na nazwie etapu i naciśnij Ctrl+R albo użyj menu **Szukaj**. Deklaracja i jej użycia, takie jak `COPY --from=...`, zmieniają się razem. Nowa nazwa może zawierać `-` lub `.` tylko wtedy, gdy zawiera je stara.
- Szybkie poprawki. Żarówka przy kursorze oferuje poprawki serwera, na przykład zmianę `from` na wielkie litery.

Znajdź odwołania nie jest dostępne, ponieważ ten serwer tego nie oferuje.

## Instalowanie serwera językowego {#install-the-language-server}

Potrzebujesz dwóch rzeczy:

1. [Node.js](https://nodejs.org).
2. Pakietu npm `dockerfile-language-server-nodejs`, którego poleceniem jest `docker-langserver`. To [dockerfile-language-server](https://github.com/rcjsuen/dockerfile-language-server) na licencji MIT.

Zainstaluj Node.js, a następnie uruchom:

```bash
npm install --global dockerfile-language-server-nodejs
```

Potem otwórz dowolny plik Dockerfile ponownie. Nie trzeba uruchamiać OpenDevelop od nowa.

## Gdzie szuka OpenDevelop {#where-opendevelop-looks}

OpenDevelop szuka serwera w tej kolejności i zatrzymuje się na pierwszym miejscu, które go ma:

1. Zmienna środowiskowa `OD_DOCKERFILE_LSP_BIN`, która zawiera pełną ścieżkę serwera. Gdy jest ustawiona, nic innego nie jest przeszukiwane.
2. `PATH`.
3. W macOS i Linux: `/opt/homebrew/bin`, `/usr/local/bin`, `~/.npm-global/bin` i wersje `nvm`. W Windows: `%APPDATA%\npm` i `Program Files\nodejs`.

OpenDevelop uruchamia serwer za pomocą `node` znalezionego obok niego. Dzięki temu `nvm` działa i nie trzeba uruchamiać OpenDevelop z terminalu.

## Jeśli nie zostanie znaleziony {#if-it-is-not-found}

Otwarcie pliku Dockerfile dodaje wtedy do **Listy błędów** komunikat, a nie błąd. Jego źródłem jest **Container Manager** i informuje on, czy brakuje Node.js, czy pakietu npm. Kolorowanie nadal działa.

Wybierz **Otwórz link pomocy** w menu kontekstowym komunikatu, aby przejść do tej strony. Zainstaluj to, czego brakuje, jak wyżej, i ponownie otwórz plik Dockerfile.

## Co wypróbowano {#what-was-tried}

W systemie macOS z procesorem Apple silicon, z `dockerfile-language-server-nodejs` 0.15.0 znalezionym w `PATH`, w środowisku IDE: problemy, uzupełnianie, informacje po najechaniu, Przejdź do definicji, formatowanie, kolorowanie semantyczne i panel **Konspekt** działały, także w pliku o nazwie `Dockerfile.dev`. Żarówka zastosowała poprawkę w edytorze. Nazwę etapu zmieniono w jego deklaracji i w miejscu użycia. Ta zmiana nazwy przeszła przez usługę językową; samego okna zmiany nazwy nie wypróbowano. Komunikat o braku serwera, jego link i znalezienie serwera bez ponownego uruchamiania wypróbowano z zastępnikiem serwera.

W Linux przeszły tylko testy wyszukiwania serwera, w kontenerze. Środowiska IDE tam nie wypróbowano. W Windows programiści widzieli kolory, ale nikt nie wypróbował serwera językowego.
