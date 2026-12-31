# IntelliSense dla HTML

OpenDevelop otwiera i koloruje pliki HTML bez żadnej konfiguracji. Uzupełnianie, informacje po najechaniu, błędy, formatowanie i konspekt wymagają dwóch rzeczy, których OpenDevelop nie instaluje:

1. [Node.js](https://nodejs.org).
2. Pakietu npm `vscode-langservers-extracted`, który zawiera serwer językowy HTML.

Pliki Razor używają tego samego serwera dla swoich części HTML. Ich obsługa C# działa bez niego.

## Instalacja {#install}

Zainstaluj Node.js, a następnie uruchom:

```bash
npm install --global vscode-langservers-extracted
```

Uruchom ponownie OpenDevelop, który szuka obu przy starcie.

## Jeśli nie zostanie znaleziony {#if-it-is-not-found}

Program uruchomiony z pulpitu może mieć inny `PATH` niż terminal. Dzieje się tak na przykład z `nvm`. Uruchom OpenDevelop z terminalu, w którym działa `node`, albo sam wskaż serwer przed jego uruchomieniem:

```bash
export OD_HTML_LSP_BIN=/path/to/vscode-html-language-server
```

W Windows ustaw zmienną na pełną ścieżkę `vscode-html-language-server.cmd`. `OD_NODE_BIN` tak samo wskazuje program Node.js.

Dziennik OpenDevelop mówi, czego brakuje: `NodeMissing` oznacza, że nie znaleziono Node.js, a `LanguageServerMissing`, że nie znaleziono pakietu.
