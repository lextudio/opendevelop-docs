# AWS Lambda

AWS Lambda 추가 기능은 AWS 명령줄 도구(`aws`)의 상태를 보여 주고, Lambda 함수와 그 로그를 나열하고, 프로젝트를 Lambda에 배포합니다. `aws`와 `dotnet lambda`의 프런트 엔드로, 둘 다 포함하지 않으며 암호, 키, 토큰을 요청하거나 저장하지 않습니다.

> **새 기능이며 미리 보기입니다.** 이 추가 기능은 [opendevelop-addins](https://github.com/lextudio/opendevelop-addins)의 릴리스 `v6.0.2`에 포함되어 있으며 OpenDevelop 6.0.0 이상에서 작동합니다. [별도 추가 기능](extra-addins.md)의 설명대로 **추가 기능 관리자**에서 설치하세요.

## 먼저 필요한 것 {#what-you-need-first}

- 로그인한(예: `aws sso login`) 상태이며 기본 리전이 있는 [AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html). 추가 기능은 `aws`를 `PATH`와 일반적인 설치 폴더에서 찾습니다.
- 배포에는 **Amazon.Lambda.Tools** 전역 도구(`dotnet tool install -g Amazon.Lambda.Tools`), 함수용의 기존 IAM 역할, 신뢰하는 폴더로 연 프로젝트가 필요합니다. Lambda는 사용량이 무료 할당량 안에 있어도 과금 서비스입니다.

## aws의 위치를 OpenDevelop에 알려 주기 {#tell-opendevelop-where-aws-is}

`aws`가 추가 기능이 찾지 않는 곳에 설치되어 있으면 **도구 > 옵션 > 도구 > AWS Lambda**에서 선택합니다. 페이지에는 자동 검색이 찾은 것이 표시됩니다. 선택한 파일은 단독으로 사용됩니다. 파일이 없으면 창이 그렇게 알려 줍니다.

## 함수 살펴보기 {#look-at-your-functions}

1. **도구 > AWS Lambda...**를 선택합니다. 창에는 `aws` 버전, 계정, 리전, 로그인한 ID가 표시됩니다.
2. ID가 없으면 **Sign In (SSO)...**를 선택합니다. **터미널** 패널에서 `aws sso login`을 실행합니다.
3. 목록에는 리전의 Lambda 함수가 표시됩니다. 하나를 선택하면 런타임, 상태, 메모리, ARN이 보이며, **Logs**로 지난 한 시간의 로그를 **출력** 창에 출력하거나 **Copy ARN**을 사용합니다.

권한 누락처럼 `aws`가 오류를 보고하면 창 아래쪽에 메시지가 표시됩니다.

## 프로젝트 배포하기 {#deploy-a-project}

**프로젝트** 패널에서 프로젝트를 선택하고 **도구 > Deploy to Lambda...**를 선택합니다. 추가 기능은 함수 이름, 리전, IAM 역할의 **이름**(ARN이 아님)을 묻고, 실행할 정확한 `dotnet lambda deploy-function` 명령과 사용할 계정을 보여 주며, 확인하면 **터미널** 패널에서 실행합니다. 추가 기능은 역할을 만들지 않고 결과도 확인하지 않습니다. 이후에 **새로 고침**을 선택하세요.

## 시험한 내용 {#what-was-tried}

창, 함수 목록, 로그, 오류 줄은 macOS의 OpenDevelop 6.0에서 고정된 응답을 주는 `aws` 대용품으로 시험했습니다. 실제 `aws`와 `dotnet lambda`의 출력은 확인하지 **않았습니다**. 컴퓨터에 설치되어 있지 않았으므로 구문 분석은 AWS 문서를 따릅니다. **Deploy to Lambda...**는 AWS를 대상으로 실행하지 않았습니다. Windows와 Linux는 시험하지 않았습니다.
