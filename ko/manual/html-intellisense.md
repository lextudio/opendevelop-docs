# HTML IntelliSense

OpenDevelop은 별도 설정 없이 HTML 파일을 열고 색을 입힙니다. 완성, 호버, 오류, 서식 지정, 개요에는 OpenDevelop이 설치하지 않는 두 가지가 필요합니다.

1. [Node.js](https://nodejs.org).
2. HTML 언어 서버가 들어 있는 npm 패키지 `vscode-langservers-extracted`.

Razor 파일은 HTML 부분에 같은 서버를 사용합니다. C# 지원은 서버 없이도 작동합니다.

## 설치 {#install}

Node.js를 설치한 다음 실행합니다.

```bash
npm install --global vscode-langservers-extracted
```

OpenDevelop은 시작할 때 둘을 찾으므로 OpenDevelop을 다시 시작하세요.

## 찾지 못한 경우 {#if-it-is-not-found}

데스크톱에서 시작한 프로그램은 터미널과 `PATH`가 다를 수 있습니다. 예를 들어 `nvm`에서 그렇습니다. `node`가 작동하는 터미널에서 OpenDevelop을 시작하거나, 시작하기 전에 서버를 직접 지정하세요.

```bash
export OD_HTML_LSP_BIN=/path/to/vscode-html-language-server
```

Windows에서는 변수를 `vscode-html-language-server.cmd`의 전체 경로로 설정합니다. `OD_NODE_BIN`은 같은 방식으로 Node.js 프로그램을 지정합니다.

OpenDevelop의 로그에 무엇이 없는지 표시됩니다. `NodeMissing`은 Node.js를 찾지 못했다는 뜻이고, `LanguageServerMissing`은 패키지를 찾지 못했다는 뜻입니다.
