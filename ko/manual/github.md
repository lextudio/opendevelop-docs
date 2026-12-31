# GitHub

OpenDevelop은 GitHub의 리포지토리를 보여 주고 그중 하나를 복제해 열 수 있습니다. 이 페이지는 데스크톱 버전에 관한 것입니다. [웹 버전](web.md#git)은 로그인 방식이 다릅니다.

OpenDevelop을 사용하는 데 GitHub 계정은 필요 없으며, 스스로 로그인을 요청하지도 않습니다.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Work with GitHub](walkthroughs/use-github.md).
<!-- /walkthroughs -->

## 로그인하면 추가되는 것 {#what-a-sign-in-adds}

| 하려는 일 | 로그인하지 않음 | 로그인함 |
|---|---|---|
| 프로젝트 만들기, 편집, 빌드, 디버그 | 예 | 예 |
| 공개 리포지토리 복제 | 예 | 예 |
| 내 리포지토리 보기 및 검색 | 아니요 | 예 |
| 비공개 리포지토리 복제 | Git이 로그인할 수 있으면 | 예 |
| GitHub에 변경 푸시 | Git이 로그인할 수 있으면 | Git이 로그인할 수 있으면 |

로그인은 목록과 복제를 위한 것입니다. 나중에 풀하거나 푸시할 때 `git`은 터미널에서처럼 자체 로그인을 사용합니다.

## 리포지토리 복제 및 열기 {#clone-and-open-a-repository}

컴퓨터에 `git`이 있어야 합니다.

1. **파일 > GitHub 리포지토리 열기**를 선택하거나 시작 페이지의 단추를 선택합니다.
2. 리포지토리 하나를 선택합니다. **리포지토리 검색**과 소유자 목록으로 목록을 좁힙니다. 다른 리포지토리는 **저장소**에 `owner/name` 또는 github.com의 주소를 입력합니다.
3. 원하면 다른 **Branch** 또는 **폴더**를 선택합니다.
4. **복제**를 선택합니다.

**취소**는 실행 중인 복제를 중지하고 새 폴더를 제거합니다.

OpenDevelop은 서브모듈도 가져옵니다. 그런 다음 솔루션을, 없으면 프로젝트나 `README.md`를 엽니다. 리포지토리가 이미 폴더에 있으면 단추는 **열기**입니다.

OpenDevelop에 처음인 폴더는 먼저 [신뢰](workspace-trust.md)를 요청할 수 있습니다.

## 로그인 {#sign-in}

1. 메뉴 행 오른쪽 끝의 **로그인**을 선택합니다. 표에 로그인하면 추가되는 것이 나옵니다.
2. 거기에서 **로그인**을 선택합니다. OpenDevelop이 코드를 보여 줍니다.
3. **코드 복사 후 GitHub 열기**를 선택합니다. 브라우저가 열립니다.
4. GitHub에서 코드를 입력하고 **OpenDevelop Desktop** 앱을 허용합니다. 이 앱은 리포지토리를 읽기만 할 수 있습니다. 웹 버전은 다른 앱을 사용합니다.

그러면 **로그인** 자리에 사진과 이름이 표시됩니다. OpenDevelop이 보여 주는 코드만 입력하고, 누군가가 보낸 코드는 절대 입력하지 마세요.

OpenDevelop은 암호를 절대 받지 않습니다. 로그인은 시스템의 비밀 저장소에 보관하므로 다시 시작해도 로그인된 상태입니다.

| 시스템 | 저장소 |
|---|---|
| Windows | Credential Manager |
| macOS | 키체인 |
| Linux | 데스크톱의 키링(`secret-tool` 프로그램 사용). 이 프로그램이 없으면 로그인은 OpenDevelop과 함께 끝납니다 |

## 비공개 리포지토리가 보이지 않는 경우 {#if-a-private-repository-is-missing}

OpenDevelop은 앱에 액세스 권한을 준 비공개 리포지토리만 볼 수 있습니다.

1. 메뉴 행의 이름을 클릭하고 **리포지토리 액세스 관리**를 선택합니다.
2. GitHub에서 계정이나 조직을 선택한 다음 리포지토리를 선택합니다. 조직은 승인이 필요할 수 있습니다.
3. **GitHub 리포지토리 열기**로 돌아가 **새로 고침**을 선택합니다.

## 로그아웃 {#sign-out}

이름을 클릭하고 **로그아웃**을 선택합니다. 컴퓨터의 로그인 정보가 삭제됩니다. 권한까지 회수하려면 [GitHub 설정](https://github.com/settings/apps/authorizations)에서 **OpenDevelop Desktop**을 제거하세요.

이 페이지는 소스 코드를 바탕으로 작성했습니다. 아직 아무도 데스크톱 버전에서 실제 계정으로 로그인하지 않았으며, 다른 단계도 시험하지 않았습니다.
