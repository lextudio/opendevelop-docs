# Google Cloud

Google Cloud 추가 기능은 Google Cloud 명령줄 도구(`gcloud`)의 상태를 보여 주고, Cloud Run 서비스와 로그를 나열하고, 프로젝트를 Cloud Run에 배포합니다. `gcloud`의 프런트 엔드로, 도구를 포함하지 않으며 암호나 토큰을 요청하거나 저장하지 않습니다.

> **새 기능이며 미리 보기입니다.** 이 추가 기능은 [opendevelop-addins](https://github.com/lextudio/opendevelop-addins)의 릴리스 `v6.0.2`에 포함되어 있으며 OpenDevelop 6.0.0 이상에서 작동합니다. [별도 추가 기능](extra-addins.md)의 설명대로 **추가 기능 관리자**에서 설치하세요.

## 먼저 필요한 것 {#what-you-need-first}

- [Google Cloud CLI](https://cloud.google.com/sdk/docs/install). 추가 기능은 `gcloud`를 `PATH`와 일반적인 설치 폴더에서 찾습니다.
- 서비스를 나열하거나 배포하려면 결제가 사용 설정된 Google Cloud 프로젝트. Cloud Run은 사용량이 무료 할당량 안에 있어도 과금 서비스입니다.
- 배포에는 해당 프로젝트에서 사용 설정한 **Cloud Run Admin API**와 신뢰하는 폴더로 연 프로젝트가 필요합니다.

## gcloud의 위치를 OpenDevelop에 알려 주기 {#tell-opendevelop-where-gcloud-is}

`gcloud`가 추가 기능이 찾지 않는 곳에 설치되어 있으면 **도구 > 옵션 > 도구 > Google Cloud**에서 선택합니다. 페이지에는 자동 검색이 찾은 것이 표시됩니다. 그것을 사용하려면 상자를 비워 둡니다. 선택한 파일은 단독으로 사용됩니다. 파일이 없으면 Google Cloud 창이 다른 `gcloud`를 사용하는 대신 그렇게 알려 줍니다.

## 서비스 살펴보기 {#look-at-your-services}

OpenDevelop 6.0.2 이하에서는 창을 처음 열 때 오래된 힌트가 표시될 수 있습니다. OpenDevelop 6.0.3에서 수정됩니다.

1. **도구 > Google Cloud...**를 선택합니다. 창에는 `gcloud` 버전, 계정, 프로젝트, 리전, 애플리케이션 기본 사용자 인증 정보의 존재 여부가 표시됩니다.
2. 계정이 없으면 **Sign In (gcloud)...**를 선택합니다. **터미널** 패널에서 `gcloud auth login`을 실행하며, `gcloud`의 안내에 따라 브라우저에서 로그인합니다.
3. 목록에는 프로젝트의 Cloud Run 서비스가 표시됩니다. 하나를 선택하면 URL, 준비 상태, 최신 버전(revision)이 보이며, **Logs**로 최신 로그 줄을 **출력** 창에 출력하거나 **Copy URL**을 사용합니다.

권한 누락이나 사용 설정되지 않은 API처럼 `gcloud`가 오류를 보고하면 창 아래쪽에 메시지가 표시됩니다.

## 프로젝트 배포하기 {#deploy-a-project}

**프로젝트** 패널에서 프로젝트를 선택하고 **도구 > Deploy to Cloud Run...**을 선택합니다. 추가 기능은 서비스 이름과 리전을 묻고, 정확한 `gcloud run deploy` 명령을 보여 주며, 확인하면 **터미널** 패널에서 실행합니다. 인증되지 않은 요청을 허용할지 같은 `gcloud` 자체의 질문에는 거기에서 답하세요. 추가 기능은 결과를 확인하지 않습니다. 이후에 Google Cloud 창에서 **새로 고침**을 선택하세요.

Cloud Run이 제공하는 포트에서 수신 대기하는 ASP.NET Core 최소 API용 **Cloud Run Web** 프로젝트 템플릿도 있습니다.

## 시험한 내용 {#what-was-tried}

창, 서비스 목록, 로그, 오류 줄은 macOS의 OpenDevelop 6.0에서 고정된 응답을 주는 `gcloud` 대용품으로 시험했습니다. `gcloud` 596.0.0의 실제 출력 구문 분석은 프로젝트에 로그인한 실제 `gcloud`로 확인했으며, 실제 Cloud Run 서비스를 나열하고 같은 명령으로 로그를 읽었습니다. **Deploy to Cloud Run...**은 IDE에서 Google Cloud를 대상으로 실행하지 않았습니다. Windows와 Linux는 시험하지 않았습니다.
