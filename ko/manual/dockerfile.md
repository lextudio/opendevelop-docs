# Dockerfile 강조 표시와 완성

이는 [별도 추가 기능](extra-addins.md) 중 하나인 Container Manager 추가 기능의 일부이며, OpenDevelop 6.0.0 이상이 필요합니다.

OpenDevelop은 추가 기능만으로 Dockerfile에 색을 입힙니다. 완성, 호버, 문제 표시, 서식 지정, 개요에는 언어 서버가 필요하며 OpenDevelop은 설치하지 않습니다. Docker는 필요 없습니다.

## 대상 파일 {#which-files}

추가 기능은 대소문자에 관계없이 다음 이름을 처리합니다.

- `Dockerfile` 및 `Dockerfile.*`
- `Containerfile` 및 `Containerfile.*`
- `*.dockerfile` 및 `*.containerfile`

확장명이 다른 언어에 속하는 파일은 그 언어로 남습니다. `Dockerfile.cs`는 C# 파일입니다.

## 언어 서버가 제공하는 것 {#what-the-language-server-gives-you}

언어 서버가 있으면 Dockerfile에는 다음이 있습니다.

- **오류 목록**과 물결선으로 표시되는 문제. 텍스트를 고치면 사라집니다.
- 요청할 때와 입력하는 동안의 완성.
- 호버.
- 정의로 이동. `COPY --from=build`에서는 `build`라는 이름의 단계로 이동합니다.
- 서식 지정. 이어지는 줄을 들여씁니다.
- 의미 체계 색 지정.
- **개요** 패널.
- 이름 바꾸기. 캐럿을 단계 이름에 두고 Ctrl+R을 누르거나 **검색** 메뉴를 사용합니다. 선언과 `COPY --from=...` 같은 사용 위치가 함께 바뀝니다. 새 이름은 이전 이름에 `-`나 `.`가 있을 때만 이를 포함할 수 있습니다.
- 빠른 수정. 캐럿 위치의 전구가 서버의 수정 사항을 제안합니다. 예를 들어 `from`을 대문자로 바꿉니다.

이 서버가 제공하지 않으므로 참조 찾기는 사용할 수 없습니다.

## 언어 서버 설치 {#install-the-language-server}

두 가지가 필요합니다.

1. [Node.js](https://nodejs.org).
2. 명령이 `docker-langserver`인 npm 패키지 `dockerfile-language-server-nodejs`. MIT 라이선스의 [dockerfile-language-server](https://github.com/rcjsuen/dockerfile-language-server)입니다.

Node.js를 설치한 다음 실행합니다.

```bash
npm install --global dockerfile-language-server-nodejs
```

그런 다음 Dockerfile을 다시 엽니다. OpenDevelop을 다시 시작할 필요는 없습니다.

## OpenDevelop이 찾는 위치 {#where-opendevelop-looks}

OpenDevelop은 다음 순서로 서버를 찾고, 처음 발견한 곳에서 멈춥니다.

1. 서버의 전체 경로를 담은 환경 변수 `OD_DOCKERFILE_LSP_BIN`. 설정되어 있으면 다른 곳은 검색하지 않습니다.
2. `PATH`.
3. macOS와 Linux: `/opt/homebrew/bin`, `/usr/local/bin`, `~/.npm-global/bin`, `nvm` 버전. Windows: `%APPDATA%\npm`과 `Program Files\nodejs`.

OpenDevelop은 서버 옆에서 찾은 `node`로 서버를 실행합니다. 따라서 `nvm`이 작동하며, 터미널에서 OpenDevelop을 시작할 필요가 없습니다.

## 찾지 못한 경우 {#if-it-is-not-found}

그러면 Dockerfile을 열 때 **오류 목록**에 오류가 아닌 메시지가 추가됩니다. 원본은 **Container Manager**이며, Node.js와 npm 패키지 중 무엇이 없는지 알려 줍니다. 색 지정은 계속 작동합니다.

메시지의 상황에 맞는 메뉴에서 **도움말 링크 열기**를 선택하면 이 페이지로 옵니다. 위와 같이 없는 것을 설치하고 Dockerfile을 다시 여세요.

## 시험한 내용 {#what-was-tried}

Apple Silicon의 macOS에서 `PATH`에서 찾은 `dockerfile-language-server-nodejs` 0.15.0으로 IDE에서 시험했습니다. 문제 표시, 완성, 호버, 정의로 이동, 서식 지정, 의미 체계 색 지정, **개요** 패널이 `Dockerfile.dev`라는 파일에서도 작동했습니다. 전구는 편집기에서 수정을 적용했습니다. 단계 이름을 선언과 사용 위치에서 바꾸었습니다. 이 이름 바꾸기는 언어 서비스를 통해 했으며, 이름 바꾸기 대화 상자 자체는 시험하지 않았습니다. 서버가 없을 때의 메시지, 그 링크, 재시작 없이 서버를 찾는 것은 서버 대용품으로 시험했습니다.

Linux에서는 서버 검색 테스트만 컨테이너에서 통과했습니다. IDE는 거기에서 시험하지 않았습니다. Windows에서는 개발자들이 색을 확인했지만 언어 서버는 아무도 시험하지 않았습니다.
