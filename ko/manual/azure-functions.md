# Azure Functions

Azure Functions 추가 기능은 Azure Functions Core Tools(`func`)로 Azure Functions 프로젝트를 만들고, 함수를 추가하고, 컴퓨터에서 실행하고, Azurite 저장소 에뮬레이터를 시작합니다. 모든 것이 로컬에서 실행됩니다. Azure 계정이 필요 없으며 Azure에 배포되는 것도 없습니다.

> **새 기능이며 미리 보기입니다.** 이 추가 기능은 [opendevelop-addins](https://github.com/lextudio/opendevelop-addins)의 릴리스 `v6.0.2`에 포함되어 있으며 OpenDevelop 6.0.0 이상에서 작동합니다. [별도 추가 기능](extra-addins.md)의 설명대로 **추가 기능 관리자**에서 설치하세요.

## 먼저 필요한 것 {#what-you-need-first}

- [Azure Functions Core Tools](https://learn.microsoft.com/azure/azure-functions/functions-run-local) 버전 4. 추가 기능은 .NET 8, .NET 9 또는 .NET 10의 격리 작업자(isolated worker) 모델 프로젝트를 만듭니다.
- 선택한 프레임워크용 [.NET SDK](dotnet-sdks.md).
- 저장소 연결이 필요한 타이머, 큐, Blob 함수를 실행하려면 [Azurite](https://learn.microsoft.com/azure/storage/common/storage-use-azurite)가 필요합니다(예: `npm install -g azurite`로 설치). HTTP 함수에는 필요하지 않습니다.

## 도구의 위치를 OpenDevelop에 알려 주기 {#tell-opendevelop-where-the-tools-are}

`func`나 Azurite가 추가 기능이 찾지 않는 곳에 설치되어 있으면 **도구 > 옵션 > 도구 > Azure Functions**에서 선택합니다. 각 상자에는 자동 검색이 찾은 것이 표시되며, 그것을 사용하려면 비워 둡니다. 선택한 파일은 단독으로 사용됩니다. 파일이 없으면 Azure Functions 창이 그렇게 알려 줍니다.

## 프로젝트 만들기 {#create-a-project}

1. **도구 > Azure Functions...**를 선택합니다. 상태 줄에는 `func`, .NET SDK, Azurite 중 무엇을 찾았는지 표시됩니다.
2. **새 프로젝트...**를 선택하고 폼을 채웁니다. 프로젝트를 만들 폴더(**찾아보기...**로 선택), 프로젝트 이름, 대상 프레임워크(`net8.0`, `net9.0` 또는 `net10.0`), 첫 번째 함수의 트리거 템플릿입니다. **확인**을 선택합니다.
3. 기다리세요. Apple Silicon Mac에서 실제 `func init`과 `func new`는 각각 약 30초가 걸렸습니다. 완료되면 창 아래쪽 줄에 프로젝트 폴더와 함께 "Created"가 표시됩니다.
4. **파일 > 열기 > 솔루션**으로 새 `.csproj`를 엽니다.

**New Function...**은 열려 있는 솔루션에서 `host.json`이 있는 프로젝트에 함수를 추가합니다.

## 실행하기 {#run-it}

**Run (func start)**을 선택합니다. 프로젝트 폴더의 **터미널** 패널에서 `func start`를 시작하며, 신뢰하는 폴더가 필요합니다. 터미널에는 함수와 주소가 나열되며, HTTP 함수는 `http://localhost:7071/api/<name>`에서 응답합니다.

**Start Azurite**는 OpenDevelop의 로컬 애플리케이션 데이터 폴더에 데이터를 두고 터미널에서 Azurite를 실행합니다. **Use Azurite Storage**는 프로젝트의 `local.settings.json`에서 `AzureWebJobsStorage`를 `UseDevelopmentStorage=true`로 설정합니다. `func init`으로 만든 프로젝트에는 이미 그 값이 있으므로, 다른 곳을 가리키는 프로젝트를 위한 것입니다.

## 시험한 내용 {#what-was-tried}

macOS의 OpenDevelop 6.0에서 Core Tools 4.17.0과 .NET 11 SDK로, IDE를 구동하는 테스트를 사용해 전 과정을 따라 했습니다. **New Project...**로 HTTP 함수가 있는 .NET 10 프로젝트를 만들고 열었으며, **New Function...**으로 타이머 함수를 추가하고, **Use Azurite Storage**가 설정을 유지했고, **Run (func start)**이 터미널에서 프로젝트를 시작해 `http://localhost:7071/api/Function1`이 "Welcome to Azure Functions!"로 응답했습니다. 약 3분 30초가 걸렸습니다. 두 번째 실행에서는 Azurite와 함께 타이머 함수가 있는 프로젝트를 만들고, **Start Azurite**로 Azurite를 시작하고, 프로젝트를 실행했습니다. 호스트는 실행 중이라고 보고했습니다. 세 번째 실행에서는 큐 함수가 있는 프로젝트를 만들고 큐에 메시지를 넣은 뒤 프로젝트를 실행했고, 함수가 큐에서 메시지를 가져갔습니다. Azurite가 없으면 같은 종류의 프로젝트는 시작할 때 10000 포트에서 "Connection refused"로 멈춥니다. 다른 템플릿은 IDE 밖에서 직접 시험했을 뿐이며, Windows와 Linux는 시험하지 않았습니다.
