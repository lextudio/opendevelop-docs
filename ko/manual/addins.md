# 추가 기능

추가 기능은 OpenDevelop에 디자이너나 언어 같은 기능을 더합니다. OpenDevelop에는 많은 추가 기능이 포함되어 있습니다. **추가 기능 관리자**로 더 설치할 수 있으며, 업데이트하고 제거할 수도 있습니다.

**도구 > 추가 기능 관리자**로 엽니다.

![추가 기능 관리자](../../manual/images/addin-manager.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Publish an add-in](walkthroughs/publish-extension.md).
<!-- /walkthroughs -->

## 목록 {#the-lists}

관리자에는 세 가지 목록이 있습니다.

- **설치됨**은 설치한 추가 기능을 보여 줍니다. OpenDevelop에 포함된 것도 보려면 **미리 설치된 추가 기능 보기**를 선택합니다.
- **사용 가능**은 설치할 수 있는 추가 기능을 보여 줍니다.
- **업데이트**는 설치한 추가 기능의 새 버전을 보여 줍니다.

**검색** 상자에 입력하면 목록이 좁혀집니다.

## 추가 기능 설치 {#install-an-addin}

**사용 가능**에서 추가 기능을 선택하고 **설치**를 선택합니다. 파일에서 추가 기능을 설치하려면 **보관 파일에서 설치**를 선택하고 `.odaddin` 또는 `.addin` 파일을 고릅니다. **파일 > 열기 > 파일**로 `.odaddin` 파일을 열어도 OpenDevelop이 설치할지 묻습니다. 이 방법은 시험해 보지 않았습니다. 변경 사항은 OpenDevelop을 다시 시작해야 적용됩니다. 추가 기능은 **비활성화**로 끄고 **제거**로 제거합니다.

## 추가 기능의 출처 {#where-addins-come-from}

관리자는 신뢰하는 리포지토리가 GitHub에 릴리스한 추가 기능을 나열합니다. OpenDevelop 6.0은 처음에 `lextudio/opendevelop-addins`를 신뢰합니다. 다른 리포지토리는 **도구 > 옵션 > 추가 기능 > 신뢰하는 리포지토리**에 `owner/repository` 형식으로 추가합니다. **도구 > 옵션 > 추가 기능 > 일반**에는 업데이트를 자동으로 확인하는 옵션이 있습니다.

추가 기능은 OpenDevelop 안에서 여러분의 모든 권한으로 실행되므로, 여러분이 할 수 있는 모든 일을 할 수 있습니다. 작성자를 아는 리포지토리만 신뢰하세요.

시스템을 지원하지 않는 추가 기능은 설치할 때 거부되며, 지원하는 시스템을 알려 주는 메시지가 표시됩니다.

## opendevelop-addins 리포지토리의 추가 기능 {#addins-from-the-opendevelop-addins-repository}

`lextudio/opendevelop-addins` 리포지토리는 HTTP 클라이언트, 프로파일러, 코드 커버리지, C++ 프로젝트, Workflow Designer처럼 OpenDevelop 패키지에 포함되지 않는 추가 기능을 게시합니다. OpenDevelop에 포함된 추가 기능보다 안정성이 낮고 지원도 적습니다. [별도 추가 기능(미리 보기)](extra-addins.md)에 목록과 시험했을 때 관찰한 내용이 있습니다.

## 직접 작성하기 {#write-your-own}

[확장성 가이드](../extensibility/README.md)를 참조하세요.
