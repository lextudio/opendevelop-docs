# Aspire

[Aspire](https://aspire.dev/)는 하나의 C# 프로젝트인 **AppHost**에서 일련의 서비스를 시작합니다. Aspire 추가 기능은 그런 앱을 만들고, 여러분의 `aspire` 명령줄 도구를 사용해 OpenDevelop에서 실행합니다.

> **새 기능이며 미리 보기입니다.** 이 추가 기능은 [opendevelop-addins](https://github.com/lextudio/opendevelop-addins)의 릴리스 `v6.0.2`에 포함되어 있으며 OpenDevelop 6.0.0 이상에서 작동합니다. [별도 추가 기능](extra-addins.md)의 설명대로 **추가 기능 관리자**에서 설치하세요.

## 필요한 것 {#what-you-need}

- **Aspire CLI**. [설치 방법](https://aspire.dev/get-started/install-cli/)을 참조하세요. 저는 버전 17.0.2를 사용했습니다.
- .NET SDK.
- Redis 캐시처럼 컨테이너에서 실행되는 리소스에만 Docker 또는 Podman이 필요합니다.

OpenDevelop은 `aspire`를 **도구 > 옵션 > 도구 > Aspire**의 경로, 그다음 `OD_ASPIRE` 변수, 그다음 `PATH`와 일반적인 설치 폴더에서 찾습니다. CLI는 **도구 > 옵션 > .NET SDK**에서 선택한 .NET SDK를 사용합니다. 신뢰하지 않는 폴더에서는 **Add Aspire Support**, **Run**, **Add an Integration**이 실행되지 않습니다.

## Aspire 시작하기 {#start-with-aspire}

**새 앱.** **파일 > New Aspire App...**을 선택하거나 Aspire 창의 같은 단추를 선택합니다. 폴더와 이름을 지정합니다. OpenDevelop이 Aspire 시작 솔루션(AppHost, 서비스 기본값, 웹 프런트 엔드, API)을 만들고 열어 AppHost를 시작 프로젝트로 지정합니다. 처음에는 템플릿도 다운로드합니다.

**기존 솔루션.** 솔루션이나 웹 프로젝트의 상황에 맞는 메뉴에서 **Add Aspire Support...**를 선택하고 Aspire가 시작할 프로젝트를 선택합니다. 새 AppHost 프로젝트가 솔루션에 추가되고 시작 프로젝트가 됩니다. 솔루션에 이미 AppHost가 있으면 프로젝트가 거기에 추가됩니다. 서비스 프로젝트는 바뀌지 않습니다. 한 서비스를 다른 서비스에 연결하려면 AppHost 소스에서 직접 `WithReference`를 사용하세요.

## F5로 실행 {#run-with-f5}

AppHost가 시작 프로젝트이면 **F5**는 `aspire` 명령 없이 IDE에서 AppHost와 그 .NET 서비스를 시작합니다. 컨테이너와 다른 프로그램은 여전히 Aspire가 시작합니다.

- 디버거는 중단점이 있거나 중단점이 있는 라이브러리를 사용하는 모든 서비스에 프로그램 시작 시점부터 연결됩니다. AppHost에 중단점이 있으면 AppHost를 디버그합니다. 중단점이 없으면 아무것도 디버그하지 않으며 Aspire 창이 이를 알려 줍니다.
- 프로젝트 하나만 디버그하려면 Aspire 창에서 마우스 오른쪽 단추로 클릭하고 **Debug This Project on F5**를 선택합니다.
- 둘 이상의 프로그램을 디버그하는 경우 [여러 프로그램 디버그](debugging.md#debug-several-programs)를 참조하세요.
- **Ctrl+F5**는 디버거 없이 모두 실행합니다. **Shift+F5**는 AppHost와 모든 서비스를 중지합니다.
- 솔루션 밖의 서비스나 단일 C# 파일은 실행되지만 디버그되지 않습니다.
- 브라우저는 저절로 열리지 않습니다. Aspire 창의 **Open the Aspire Dashboard**를 사용하세요.
- AppHost의 출력은 출력 패널의 **Aspire** 범주에 있습니다. AppHost를 디버그하면 디버그 출력에도 대시보드의 로그인 토큰과 함께 표시됩니다. 그 출력을 공유하기 전에 토큰을 제거하세요.

## Aspire 창 {#the-aspire-window}

**도구 > Aspire...**로 엽니다. 도구 모음 아래 줄에는 CLI 버전, AppHost, 실행 여부가 표시됩니다.

| 단추 또는 메뉴 항목 | 하는 일 |
|---|---|
| **Run** | 터미널에서 `aspire run`을 실행합니다. 그러면 목록에 리소스의 상태, 정상 여부, 엔드포인트가 표시됩니다. |
| **Stop** | AppHost와 그 리소스를 중지합니다. |
| **Attach the Debugger** | 선택한 .NET 프로젝트에 연결합니다. 중단점은 프로그램 시작이 아니라 그 이후부터 작동합니다. |
| **Follow the Selected Resource's Logs** | 로그가 있는 터미널 탭을 엽니다. |
| **Add an Integration** | 터미널에서 `aspire add`를 실행합니다. |
| **Check Environment** | `aspire doctor`를 실행하고 결과를 메시지로 표시합니다. |
| **Open the Aspire Dashboard** | 브라우저에서 대시보드를 엽니다. |

리소스의 상황에 맞는 메뉴에서도 브라우저에서 열고, 시작, 중지, 다시 시작, 다시 빌드할 수 있습니다.

## HTTPS 개발 인증서 {#the-https-development-certificate}

**Run**은 컴퓨터가 신뢰하는 항목을 절대 바꾸지 않습니다. 터미널에 HTTPS 개발 인증서가 신뢰되지 않는다고 표시되고 신뢰하려면 직접 다음을 실행하세요. 시스템이 암호를 요청합니다.

```bash
aspire certs trust
```

## 비밀 {#secrets}

`aspire describe` 명령은 비밀을 포함해 모든 리소스의 전체 환경을 출력합니다. 버그 보고에 복사하기 전에 출력을 읽으세요.

## 시험한 내용 {#what-was-tried}

Apple Silicon의 macOS에서 6.0.0 테스트 버전과 Aspire CLI 17.0.2로, 컨테이너 런타임 없이 IDE 자동화를 통해 시험했습니다. 검사 스크립트는 `tests/check-aspire.py`에 있습니다.

- 웹 프로젝트 두 개가 있는 솔루션에서 **Add Aspire Support**, **Run**, 디버거 연결과 중단점에서 멈추기, **Stop**.
- **File > New Aspire App**은 마우스로 클릭하지 않고 명령으로 실행했습니다.
- **Follow Logs**와 **Add an Integration**은 터미널 탭을 열었습니다. 로그를 읽거나 통합을 추가하지는 않았습니다.

이후의 테스트 버전에서는 두 서비스 각각에 중단점을 두고 F5도 시험했습니다. 둘 다 디버그되어 해당 줄에서 멈추었고 **Stop**으로 종료되었습니다. [F5로 실행](#run-with-f5)의 나머지는 시험하지 않았습니다.

시험하지 않음: 새 앱 단추, 프로젝트 하나의 메뉴, 대시보드 및 엔드포인트 단추, **Check Environment**의 결과, 개별 리소스의 시작과 중지, 옵션 페이지, 컨테이너의 리소스, Windows와 Linux.
