# HTML IntelliSense

OpenDevelop deschide și colorează fișierele HTML fără nicio configurare. Completarea, informațiile la trecerea cu mouse-ul, erorile, formatarea și schița au nevoie de două lucruri pe care OpenDevelop nu le instalează:

1. [Node.js](https://nodejs.org).
2. Pachetul npm `vscode-langservers-extracted`, care conține serverul de limbaj HTML.

Fișierele Razor folosesc același server pentru părțile lor HTML. Suportul lor C# funcționează și fără el.

## Instalare {#install}

Instalați Node.js, apoi rulați:

```bash
npm install --global vscode-langservers-extracted
```

Reporniți OpenDevelop, care le caută pe amândouă la pornire.

## Dacă nu este găsit {#if-it-is-not-found}

Un program pe care îl porniți de pe desktop poate avea un `PATH` diferit de cel din terminal. Acest lucru se întâmplă cu `nvm`, de exemplu. Fie porniți OpenDevelop dintr-un terminal în care funcționează `node`, fie numiți dumneavoastră serverul înainte de a-l porni:

```bash
export OD_HTML_LSP_BIN=/path/to/vscode-html-language-server
```

Pe Windows, setați variabila la calea completă a `vscode-html-language-server.cmd`. `OD_NODE_BIN` numește programul Node.js în același fel.

Jurnalul OpenDevelop spune ce lipsește: `NodeMissing` înseamnă că Node.js nu a fost găsit, iar `LanguageServerMissing` că pachetul nu a fost găsit.
