---
description: 설치 없이 Chrome이나 Edge에서 무료 OpenDevelop IDE를 사용합니다. 작동하는 것, 작동하지 않는 것, 브라우저가 파일을 보관하는 곳, 파일을 잃지 않는 방법.
---

# 브라우저의 OpenDevelop

웹 버전은 웹 페이지 안의 IDE입니다. [ide.opendevelop.net](https://ide.opendevelop.net/). .NET조차 설치할 것이 없습니다. 편집기, 컴파일러, 여러분의 프로그램은 여러분의 컴퓨터에서 브라우저 안에서 실행됩니다. 아이디어를 시험하고 싶을 때마다 [새 프로젝트를 만드세요](#make-a-project). 주소로 [GitHub 리포지토리를 열](#open-a-repository) 수도 있습니다.

::: warning 미리 보기입니다
개발 빌드입니다. 최신 릴리스보다 새로울 수 있으며 데스크톱 버전만큼 안정적이지 않습니다. 중요한 프로젝트는 [컴퓨터의 폴더](#where-your-files-are)에 보관하거나 GitHub에 푸시하세요. 일상 작업에는 [OpenDevelop을 설치](installation.md)하세요.
:::

## 데스크톱 버전을 사용해야 하는 경우 {#desktop-version}

웹 버전은 언제든 새 프로젝트에서 아이디어를 시험하고, 리포지토리를 살펴보고, 작은 프로그램을 만드는 데 좋습니다. 다음을 원하면 [데스크톱 버전을 설치](installation.md)하세요.

- ASP.NET Core 프로그램이나 단위 테스트 실행
- Hot Reload로 프로그램 실행 중에 코드 변경
- 프로그램 게시
- **채팅** 패널에서 코딩 에이전트와 작업하거나 추가 기능 설치
- GitHub 이외의 Git 서버 사용

[이 표](../features/mobile-and-web.md#at-a-glance)는 모든 버전을 비교하며, [아래 목록](#what-does-not-work)에 자세한 내용이 있습니다.

## 숨겨진 서버가 없는 오픈 소스 {#open-source}

- **누구나 코드를 받을 수 있습니다.** OpenDevelop은 웹 버전을 포함해 MIT 라이선스의 오픈 소스입니다. [소스](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Launchers/Browser)와 [완성된 사이트](https://github.com/lextudio/opendevelop-web)가 있습니다. 읽고, 빌드하고, 바꾸고, [자신의 서버에 올릴](web-server.md) 수 있습니다. 사이트 리포지토리의 기록에는 각 업데이트가 빌드된 OpenDevelop 커밋이 명시됩니다.
- **프로그램에 대한 모든 작업이 한 페이지에서.** 프로젝트를 만들거나 복제하고, 편집하고, 창을 디자인하고, 빌드, 실행, 디버그하고, 변경 내용을 푸시합니다. [아래 표](#project-types)는 어떤 프로젝트에서 무엇이 작동하는지 알려 줍니다.
- **모든 것이 브라우저의 샌드박스에서 실행됩니다.** IDE, 컴파일러, 프로그램은 Chrome 또는 Edge의 WebAssembly입니다. 저희 계정은 없습니다.
- **서버는 두 가지 일을 합니다.** 사이트의 파일을 보냅니다. 그리고 GitHub에서 Git을 사용할 때는 GitHub가 다른 사이트의 페이지에 응답하지 않으므로 Git의 요청을 전달합니다. 그때 복제하거나 푸시하는 것은 서버를 거치지만, 저장하는 코드는 없습니다. [개인정보 페이지](../privacy.md#opendevelop-in-the-browser)에 Cloudflare가 기록할 수 있는 것이 나와 있습니다. [그 프로그램](https://github.com/lextudio/opendevelop-web/blob/master/server.js)도 읽을 수 있습니다.

저희 말을 그대로 믿을 필요는 없습니다. 브라우저의 개발자 도구를 열고 **Network** 탭을 보세요. 사이트 자체를 제외하면, IDE는 패키지를 검색하거나 복원할 때 nuget.org와 여러분이 추가한 패키지 소스에 연결합니다. Git의 요청은 `/github/`로 시작하는 주소의 사이트로 갑니다. 실행하는 프로그램은 스스로 다른 서버에 연결할 수 있습니다. [개인정보 페이지](../privacy.md#opendevelop-in-the-browser)를 참조하세요.

## 필요한 것 {#what-you-need}

- 그래픽 가속이 켜진 컴퓨터의 최신 Chrome 또는 Edge. Firefox, Safari, 휴대폰은 작동하지 않습니다.
- 1440 × 900 이상의 화면. 디자이너에는 1920 × 1080이 더 좋습니다. 이는 시스템의 배율을 적용한 후의 크기입니다. 200%의 2880 × 1800 화면은 1440 × 900으로 계산됩니다. 짧은 변이 500 미만인 화면에서는 페이지가 시작되지 않습니다.
- 첫 방문에는 좋은 연결. 창이 보이기 전에 약 90 MB, 첫 프로젝트를 열 때 .NET SDK, 빌드, C# 서비스를 위해 약 130 MB가 더 필요합니다. 이 수치는 사이트의 파일로 계산한 것입니다. 브라우저가 파일을 보관하므로 이후 방문은 더 빨리 시작됩니다.

화면이 작으면 디자이너를 위한 공간을 만드세요. **출력**과 **Git 변경 내용** 같은 패널에 [자동 숨기기](windows.md)를 켜거나 닫으세요.

브라우저나 화면이 OpenDevelop을 실행할 수 없으면, 큰 다운로드가 시작되기 전에 페이지가 무엇이 부족한지 알려 주고 데스크톱 버전 링크를 제공합니다.

## 새 프로젝트에서 아이디어 시험하기 {#make-a-project}

무언가 시험하고 싶으면 새 프로젝트를 만드세요. 로그인, 설치, 컴퓨터의 폴더가 필요 없습니다. 알맞은 템플릿을 고르세요.

| 시험할 것 | 템플릿 |
|---|---|
| 코드 조각, 알고리즘 또는 NuGet 패키지 | **Console App** |
| XAML 창 | **OpenAvalon WPF Application** |
| 컨트롤이 있는 폼 | **OpenAvalon Windows Forms App** |
| 여러 프로그램이 공유하는 코드 | **Class Library** |

각각 C#, Visual Basic, F#용이 있습니다. [이 표](#project-types)에 각각 무엇이 작동하는지 나와 있습니다.

콘솔 프로그램의 단계는 다음과 같습니다. [데스크톱 버전의 단계](first-project.md)와 다릅니다.

1. **파일 > 새로 만들기 > 솔루션**을 선택하고 **Console App**을 선택한 다음 **다음**을 선택합니다. 목록이 짧으면 이전에 사용한 템플릿만 있는 것이므로 **모든 프로젝트 형식**을 선택하세요.
2. 이름 `HelloWorld`를 입력합니다. 위치는 브라우저 안의 `/home/OpenDevelop Projects`를 그대로 두거나, `/folders` 아래의 컴퓨터 폴더를 입력합니다. [아래](#open-a-folder-of-your-computer)를 참조하세요.
3. **솔루션용 디렉터리 만들기**를 선택한 채로 두고 **만들기**를 선택합니다. `/home`이나 `/folders`에 바로 있는 프로젝트는 빌드되지 않습니다.
4. 첫 프로젝트에서 페이지는 .NET SDK를 다운로드하며 **Loading the .NET SDK…**라고 표시합니다. 프로젝트가 **프로젝트** 패널에 나타날 때까지 기다리세요. 그러면 주 소스 파일이 열립니다.
5. Ctrl+F5를 누릅니다. 콘솔 창이 없으므로 프로그램은 빌드되어 **터미널** 패널에서 실행됩니다.
6. F5를 누르면 디버그합니다. 디버거는 브라우저용으로 만든 것이며 데스크톱 버전의 디버거보다 [할 수 있는 일이 적습니다](#what-does-not-work).

Chrome과 Edge는 Ctrl+N, Ctrl+T, Ctrl+W 같은 일부 바로 가기 키를 자체적으로 사용합니다. 그런 명령은 메뉴를 사용하세요.

WPF나 Windows Forms 프로젝트도 같은 방식으로 시작합니다. F#의 폼을 제외하면 창이나 폼이 디자이너에서 열리고, [프로그램은 자체 탭에서 실행됩니다](#run-a-wpf-program).

패키지를 시험하려면 **프로젝트 > 패키지 관리...**를 선택합니다. 프로젝트를 보관하려면 [디스크에 복사하거나 푸시](#where-your-files-are)하세요.

### C#을 배우는 경우 {#learn-csharp}

컴퓨터를 따로 설정하지 않고 첫 프로그램을 작성하고 실행할 수 있습니다. Visual Studio, Visual Studio Code, .NET SDK, 계정이 모두 필요 없습니다. 페이지를 열고 **Console App**을 만든 다음 Ctrl+F5를 누르세요. 완성, 오류 표시, 중단점이 있는 디버거가 처음부터 있습니다. Chrome이나 Edge가 있다면 프로그램을 설치할 수 없는 컴퓨터에서도 도움이 됩니다.

Visual Studio Code에도 웹 버전이 있지만 읽기와 편집을 위한 것입니다. 그 [설명서](https://code.visualstudio.com/docs/setup/vscode-web)에는 거기에서 터미널과 디버거를 사용할 수 없다고 되어 있으며, 코드를 실행하려면 데스크톱 애플리케이션, GitHub Codespaces 또는 다른 컴퓨터로의 터널을 권장합니다. OpenDevelop은 뒤에 컴퓨터 없이 페이지 자체에서 프로그램을 빌드, 실행, 디버그합니다.

시작하기 전에 알아 두세요. 첫 방문은 [큰 다운로드](#what-you-need)이며, 프로그램은 [다른 곳에 저장](#where-your-files-are)하기 전까지 이 브라우저에만 있습니다.

## 샘플 시험 {#try-a-sample}

1. **파일 > 열기 > 프로젝트/솔루션**을 선택합니다. 창은 `samples` 폴더에서 시작합니다.
2. `Menu`를 열고 `Menu.csproj`를 선택합니다. OpenDevelop이 폴더를 신뢰하는지 묻습니다. **폴더 신뢰**를 선택하세요.
3. Ctrl+F5를 누릅니다. 프로그램이 빌드되어 **터미널** 패널에서 실행되며 이름을 묻습니다.
4. 디버그하려면 `Program.cs`에 중단점을 설정하고 F5를 누릅니다. [디버깅](debugging.md)을 참조하세요.

다른 샘플은 `FSharp`, `VisualBasic`, `Mouse`입니다.

## GitHub 리포지토리 열기 {#open-a-repository}

### IDE에서 {#from-the-ide}

1. **파일 > GitHub 리포지토리 열기**를 선택하거나 시작 페이지의 단추를 선택합니다.
2. [로그인](#github-sign-in)합니다. 그러면 창에 리포지토리가 나열됩니다.
3. 하나를 선택하거나 **저장소**에 `owner/name` 또는 github.com의 주소를 입력합니다. 다른 브랜치를 선택할 수 있습니다.
4. **복제**를 선택합니다. OpenDevelop은 서브모듈과 함께 리포지토리를 복제하고 엽니다.

### 주소로 {#by-an-address}

`https://ide.opendevelop.net/open/` 뒤에 리포지토리의 소유자와 이름을 붙입니다.

```text
https://ide.opendevelop.net/open/<owner>/<repository>
https://ide.opendevelop.net/open/<owner>/<repository>/tree/<branch>
```

1. 그 주소를 Chrome이나 Edge에서 엽니다. IDE가 로드되는 동안 페이지가 GitHub 로그인을 요청합니다. **Sign in**을 선택하고, 열리는 창에서 **OpenDevelop Web** 앱을 허용합니다. [GitHub 로그인](#github-sign-in)을 참조하세요.
2. 리포지토리가 서브모듈과 함께 복제되고 페이지에 진행 상황이 표시됩니다. **취소**하면 중지됩니다.
3. OpenDevelop은 폴더를 신뢰하는지 묻습니다. 그런 다음 솔루션을 엽니다. 없으면 프로젝트나 README를 엽니다.

복제본은 브라우저의 `/home/repos/<owner>/<repository>`에 있습니다. 같은 주소를 다시 열면 OpenDevelop은 변경 내용이 있는 그 복제본을 열고 다시 다운로드하지 않습니다. 새 커밋을 받으려면 `git pull`을 사용하세요.

### 자신의 리포지토리에 연결 {#link-to-your-repository}

README에 이런 주소를 넣으면 다른 사람이 아무것도 설치하지 않고 프로젝트를 열 수 있습니다. 다음 줄을 복사하고 리포지토리의 소유자와 이름을 넣으세요.

```markdown
[Open in OpenDevelop](https://ide.opendevelop.net/open/<owner>/<repository>)
```

- 방문자에게는 컴퓨터의 Chrome 또는 Edge가 필요하며, 공개 리포지토리라도 GitHub에 로그인해야 합니다. 링크 옆에 그렇게 적으세요.
- 먼저 직접 링크를 열고 거기에서 프로젝트를 빌드해 보세요. [모든 프로젝트가 작동하지는 않습니다](#project-types).

## Git 사용 {#git}

[Git 변경 내용과 Git Workbench](git.md)는 데스크톱 버전처럼 작동합니다. 거기에서 스테이징, 커밋, 파일 비교, 기록 보기를 합니다. **터미널** 패널에서 `git` 명령을 입력할 수도 있습니다. 페이지 안의 2.98 버전 [Git 자체](https://github.com/lextudio/web-git)입니다. 첫 커밋 전에 자신이 누구인지 Git에 알려 주고, 커밋에 표시될 이름과 주소를 사용하세요.

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

그런 다음 리포지토리의 폴더에서:

```bash
git status
git add .
git commit -m "Describe the change"
git push
```

브랜치, `merge`, `rebase`, `stash`, `tag`, `submodule`, `--depth` 복제도 작동합니다. 다른 프로그램이 필요한 것은 작동하지 않습니다. 훅, SSH, Git LFS, 페이저, 편집기입니다. 따라서 커밋 메시지는 `-m`으로 지정하세요.

여러분과 다른 사람이 모두 커밋한 경우 `git pull`은 어떻게 합칠지 묻습니다. `git pull --rebase` 또는 `git pull --no-rebase`를 사용하세요.

새 프로젝트에서 Git을 사용하려면 폴더에서 `git init`을 입력합니다. 새 프로젝트에는 `.gitignore`가 없으므로, 첫 `git add .` 전에 `bin/`, `obj/`, `.od/` 줄로 하나 만드세요.

- HTTPS를 통한 github.com 리포지토리만 작동합니다. GitHub의 SSH 주소는 HTTPS 주소로 사용됩니다.
- [컴퓨터의 폴더](#open-a-folder-of-your-computer)에는 `.git`이 페이지 밖에 남으므로 Git이 없습니다. 거기에서는 컴퓨터의 Git을 사용하세요.
- 리포지토리 전체가 브라우저의 메모리에 들어가야 하며, 한 번의 푸시는 최대 약 100 MB입니다.
- 열리는 리포지토리도 빌드되지 않을 수 있습니다. Uno Platform 프로젝트에서는 패키지 복원이 메모리 부족이 되었습니다.

### GitHub 로그인 {#github-sign-in}

GitHub로 가는 모든 것에는 로그인이 필요합니다. 공개 리포지토리를 포함한 복제, `git pull`, `git push`입니다. 필요할 때 페이지가 요청하며, GitHub의 자체 페이지에서 로그인합니다. 직접 로그인할 수도 있습니다. 메뉴 행 오른쪽 끝의 **로그인**을 선택하세요. 표에 로그인 없이 작동하는 것과 로그인하면 작동하는 것이 나옵니다. 그 후에는 거기에 사진과 이름이 표시되며, 액세스를 관리하고 로그아웃하는 메뉴가 있습니다.

**OpenDevelop Web**은 GitHub App이며, 사이트는 계정도 암호도 보관하지 않습니다. 로그인은 페이지의 메모리에만 있습니다. 페이지를 닫거나 새로 고칠 때 끝나며, 길어도 8시간 후에는 끝납니다.

| 하려는 일 | 필요한 것 |
|---|---|
| 공개 리포지토리 복제 | 로그인 |
| 비공개 리포지토리 복제 | 로그인, 그리고 해당 리포지토리에 설치된 앱 |
| 푸시 | 로그인, 해당 리포지토리에 설치된 앱, 그리고 쓰기 권한 |

리포지토리에 앱이 설치되어 있지 않으면 이름 아래 메뉴에서 **리포지토리 액세스 관리**를 선택합니다. `git`의 오류 메시지에도 주소가 있습니다. GitHub에서는 앱이 사용할 수 있는 리포지토리를 선택할 수 있습니다. 다른 사람의 리포지토리를 바꾸려면 먼저 GitHub에서 포크하고 자신의 포크를 여세요.

새 프로젝트, 컴퓨터의 폴더, 커밋, 편집, 빌드, 실행, 디버그에는 로그인이 필요 없습니다.

개발자들은 **로그인**과 **GitHub 리포지토리 열기**를 GitHub 대신 동작하는 프로그램으로 시험했으며, 아직 GitHub 자체로는 시험하지 않았습니다.

## 어떤 프로젝트가 작동하는가 {#project-types}

**파일 > 새로 만들기 > 솔루션**은 이 표의 마지막 두 가지를 제외한 모든 형식을 제공합니다. 새 콘솔 프로그램이나 라이브러리는 .NET 11용이고, 새 WPF 프로그램은 다른 **Framework**를 선택하지 않으면 .NET 10용입니다. 두 종류 모두 실행됩니다.

| 프로젝트 | 편집 | 빌드 | 디자인 | 실행 | 디버그 |
|---|---|---|---|---|---|
| C#, Visual Basic 또는 F#의 **Console App** | 예 | 예 | | 예, **터미널** 패널에서 | 예 |
| C#, Visual Basic 또는 F#의 **Class Library** | 예 | 예 | | 사용하는 프로그램에서 | 사용하는 콘솔 프로그램에서 |
| C# 또는 Visual Basic의 **OpenAvalon WPF Application** | 예 | 예 | 예 | 예, [자체 탭](#run-a-wpf-program)에서 | [예](#debug-a-wpf-program) |
| F#의 **OpenAvalon WPF Application** | 예 | 예 | 시험하지 않음 | 예, [자체 탭](#run-a-wpf-program)에서 | [예](#debug-a-wpf-program) |
| C# 또는 Visual Basic의 **OpenAvalon Windows Forms App** | 예 | 예 | [예](#design-a-form) | 예, [자체 탭](#run-a-wpf-program)에서 | [예](#debug-a-wpf-program) |
| F#의 **OpenAvalon Windows Forms App** | 예 | 예 | 아니요, 폼을 코드로 작성 | 예, [자체 탭](#run-a-wpf-program)에서 | [예](#debug-a-wpf-program) |
| 테스트 프로젝트(xUnit, NUnit, MSTest) | 예 | 예 | | 아니요 | 아니요 |
| ASP.NET Core 및 Node.js | 텍스트로 | 아니요 | | 아니요 | 아니요 |

마지막 두 형식의 기존 프로젝트는 열 수 있지만, 실행하려면 [데스크톱 버전](installation.md)을 사용하세요.

## Windows Forms 폼 디자인 {#design-a-form}

새 Windows Forms 프로젝트는 [디자이너](designers.md#windows-forms-programs)에서 폼을 열고 아래에 소스를 표시합니다. **도구 상자** 패널에서 컨트롤을 폼으로 끌어다 놓고, **속성** 패널에서 바꾸고, 단추를 두 번 클릭해 클릭 처리기를 작성합니다.

- **새 프로젝트는 한 번 빌드하세요.** 그때까지 폼 아래의 줄에 `System.ComponentModel.Container` 형식을 찾을 수 없다고 표시될 수 있습니다. 빌드하면 사라집니다.
- 자신의 프로젝트의 컨트롤도 빌드 후에 폼에 표시됩니다.

## WPF 또는 Windows Forms 프로그램 실행 {#run-a-wpf-program}

Ctrl+F5를 누르거나 **디버그 > 디버거 없이 실행**을 선택합니다. 프로그램이 브라우저의 새 탭에서 열립니다.

- 탭이 열리지 않으면 브라우저가 차단한 것입니다. 프로그램 이름이 있는 **Show** 링크를 클릭하면 프로그램이 IDE 페이지 안에 나타납니다.
- 프로그램의 모든 창은 그 하나의 탭에 있습니다. 마지막 창이나 탭을 닫으면 프로그램이 끝납니다.
- 그렇게 끝나면 프로그램이 바꾼 파일이 IDE로 돌아옵니다. IDE에서 중지하면 그 변경은 사라집니다.
- 백그라운드의 탭은 멈춰 있으므로, 디버그하지 않는 프로그램은 IDE를 보는 동안 기다립니다.
- 창은 프로젝트가 지정한 버전이 아니라 페이지 자체의 OpenAvalon 버전이 그립니다.
- Windows Forms의 경우 탭이 화면입니다. 각 폼에는 제목 표시줄이 있으며, 거기에서 폼을 이동, 크기 조정, 최대화, 최소화할 수 있지만 밖으로 옮길 수는 없습니다. 끌어서 놓기는 프로그램 안에서만 작동하며, 다른 창과는 주고받을 수 없습니다.

### WPF 또는 Windows Forms 프로그램 디버그 {#debug-a-wpf-program}

F5를 누릅니다. 프로그램이 자체 브라우저 창에서 열리므로 IDE 옆에 둘 수 있습니다. 중단점, 지역 변수, 단계 실행은 콘솔 프로그램에서처럼 작동하며, 프로그램이 멈춰 있는 동안 프로그램 창은 입력을 받지 않습니다. Shift+F5는 프로그램을 끝내고 창을 닫습니다.

**디버그 > 중단**은 단추를 클릭하는 것처럼 창에서 무언가 일어날 때에만 이런 프로그램을 멈춥니다.

WPF용 F# 프로젝트에서 XAML의 오류는 빌드 출력에만 있습니다. **오류 목록** 패널은 빌드가 실패했다고만 표시합니다.

## 컴퓨터의 폴더 열기 {#open-a-folder-of-your-computer}

1. **파일 > 열기 > 프로젝트/솔루션**을 선택한 다음 **Open a folder of this computer...**를 선택합니다. 폴더를 페이지에 끌어다 놓을 수도 있습니다.
2. 브라우저가 페이지에서 파일을 보고 바꿔도 되는지 묻습니다. 허용하세요.
3. 이제 폴더는 `/folders`에 자체 이름으로 있습니다. 거기에서 프로젝트를 여세요.

저장하는 내용은 디스크에 기록되고, 다른 프로그램이 거기에서 바꾸는 내용은 페이지에 반영됩니다. 파일이 양쪽에서 바뀌면 OpenDevelop이 어느 것을 유지할지 묻습니다. 10개가 넘는 파일을 삭제하면 디스크에서 삭제하기 전에 묻습니다.

- `bin`, `obj`, `.git`, `node_modules`는 교환하지 않습니다. 따라서 이런 폴더에는 [Git이 없습니다](#git).
- 폴더에는 최대 20,000개 파일과 1 GB까지 둘 수 있습니다. 100 MB가 넘는 파일은 제외됩니다.
- 다음 방문에서 브라우저가 권한을 다시 물을 수 있습니다.

## 파일이 있는 곳 {#where-your-files-are}

| 파일 | 위치 | 사라지는 때 |
|---|---|---|
| 연 컴퓨터의 폴더 | 디스크 | 다른 프로그램과 같음 |
| 그 밖의 모든 것: 새 프로젝트, 리포지토리 복제본, 패키지, 설정 | 이 컴퓨터의 이 브라우저, 이 주소 | `ide.opendevelop.net`의 브라우저 데이터를 삭제하거나 비공개 창을 닫을 때 |

**사이트 데이터를 지우면 푸시하지 않은 모든 커밋을 포함해 프로젝트와 복제본이 삭제됩니다.** 저희 서버에는 아무것도 저장되지 않으므로 누구도 되살릴 수 없으며, 다른 브라우저나 컴퓨터에도 보이지 않습니다. 제때 `git push`로 커밋을 푸시하거나 프로젝트를 디스크에 복사하세요. 브라우저에서 디스크로 프로젝트를 옮기려면 컴퓨터의 폴더를 열고 **터미널** 패널에서 프로젝트를 복사합니다. 예: `cp -r "/home/OpenDevelop Projects/HelloWorld" /folders/Projects`.

탭은 하나만 사용하세요. 두 번째 탭은 OpenDevelop이 다른 탭에서 열려 있다고 알리며 변경 내용을 보관하지 않습니다.

## 작동하는 것 {#what-works}

- 완성과 오류 표시가 있는 C# 및 Visual Basic 편집. F#은 색만 입힙니다.
- C#, Visual Basic, F#의 콘솔 프로그램 빌드, 실행, 디버그(조건부 중단점, 단계 실행, 호출 스택, 변수, 예외 포함).
- [OpenAvalon](../ui-framework/use-openavalon.md)을 사용하는 프로젝트의 WPF 창 디자인과, C#, Visual Basic, F#에서 [이 프로그램의 실행 및 디버그](#run-a-wpf-program). 디자이너는 F# 프로젝트에서 시험하지 않았습니다.
- OpenAvalon을 사용하는 프로젝트에서 C#과 Visual Basic의 [Windows Forms 폼 디자인](#design-a-form)과, C#, Visual Basic, F#의 [프로그램 실행 및 디버그](#run-a-wpf-program).
- [GitHub 리포지토리 복제](#open-a-repository)와, IDE 및 **터미널** 패널에서의 [Git 사용](#git).
- nuget.org에서 NuGet 패키지 복원. 다른 패키지 소스는 웹 페이지가 읽을 수 있게 허용(CORS)해야만 작동합니다.
- [디컴파일러](assemblies.md)로 어셈블리 살펴보기. 코드를 얻으려면 어셈블리의 **소스** 폴더를 마우스 오른쪽 단추로 클릭하고 **소스 다운로드(.zip)**를 선택합니다. 파일에는 모든 C# 파일이 있지만 프로젝트 파일과 리소스가 없어 그대로 빌드할 수는 없습니다.
- `dotnet build`와 `dotnet run`을 비롯한 작은 명령 모음이 있는 **터미널** 패널 사용. `help`를 입력하면 다른 명령이 보입니다.

## 데스크톱 버전에는 있고 여기에는 없는 것 {#what-does-not-work}

- **프로그램:** ASP.NET Core 프로그램은 실행되지 않습니다. 프로그램은 다른 프로그램을 시작하거나 네트워크 소켓을 열 수 없습니다. `dotnet publish`가 없으므로 프로그램을 게시하려면 데스크톱 버전을 사용하세요. 프로젝트 없는 C# 파일은 실행되지 않습니다.
- **디버거:** Hot Reload, 프로세스 연결, 메모리 덤프, **다음 문 설정**, 조사식의 람다가 없고, .NET 자체처럼 기호 없는 코드로는 한 단계씩 들어갈 수 없습니다.
- **테스트:** **단위 테스트** 패널이 실행하지 않습니다.
- **Git:** 서버는 [GitHub](#git)뿐이며, 훅, SSH, Git LFS가 없습니다.
- **도구:** 채팅, C# 및 F# Interactive, Android와 iOS 도구, 다른 언어의 언어 서버가 없습니다. 추가 기능을 설치할 수 없습니다.
- **SDK:** 페이지에는 .NET 11 SDK 하나가 있습니다. 다른 것은 선택할 수 없습니다.

## 시스템을 요구하는 프로젝트 파일 {#msbuild}

프로젝트에는 운영 체제에 대한 조건과 다른 프로그램을 시작하는 단계가 있을 수 있습니다. 웹 버전에서 MSBuild가 보는 값은 다음과 같습니다.

| 식 | 값 |
|---|---|
| `$(OS)` | `Unix` |
| `$([MSBuild]::IsOSPlatform('Browser'))` | `True` |
| `$([MSBuild]::IsOSPlatform('Windows'))`, `'Linux'`나 `'OSX'`도 마찬가지 | `False` |
| `$([MSBuild]::IsOsUnixLike())` | `False` |

디렉터리 구분 기호는 `/`입니다. 여기에서는 `$(NETCoreSdkRuntimeIdentifier)`에 의존하지 마세요. 그 값은 브라우저에 대해 아무것도 말해 주지 않으며 바뀔 수 있습니다.

따라서 `'$(OS)' != 'Windows_NT'` 같은 조건은 참이지만, 셸과 시스템 명령이 없습니다. `Exec` 작업이나 Git, npm 같은 프로그램을 시작하는 다른 작업은 `sh`를 실행할 수 없다는 MSB6003 오류로 실패합니다. `ContinueOnError="true"`이면 경고가 되고 빌드가 계속됩니다.

웹 버전에서만 이런 단계를 제외하려면 브라우저인지 확인합니다.

```xml
<Target Name="AfterBuildStep" AfterTargets="Build" Condition="!$([MSBuild]::IsOSPlatform('Browser'))">
  <Exec Command="git rev-parse HEAD" />
</Target>
```

데스크톱에서는 단계가 전처럼 실행됩니다. 위의 값, 이 조건, 오류는 2026년 12월 26일에 공개 사이트에서 .NET SDK 11.0.101로 확인했으며, 조건은 단계가 실행되는 macOS에서도 확인했습니다.

## 신뢰하는 코드만 실행 {#only-run-code-that-you-trust}

프로그램은 열린 솔루션의 파일만 받습니다. 그러나 IDE와 같은 주소에서 실행되며, 브라우저의 자체 함수를 사용하는 코드는 브라우저가 그 주소에 보관하는 모든 것, 즉 거기의 다른 프로젝트와 설정을 읽고 바꿀 수 있습니다. 따라서 데스크톱에서처럼 다른 사람의 프로젝트는 실행하기 전에 살펴보세요. [OpenDevelop이 폴더를 신뢰하는지 묻는 이유](workspace-trust.md)를 참조하세요.

## 멈춘 경우 {#if-it-stops}

- OpenDevelop이 오류 때문에 멈추면 페이지가 스스로 다시 시작합니다. 3분 안에 두 번 그러면 **Start again**과 **Start with nothing open**을 제안합니다.
- 저장한 파일은 유지됩니다. 저장하지 않은 텍스트도 탭을 닫은 뒤를 포함해 돌아옵니다. 되돌릴 수 없었던 텍스트는 이름에 시간이 있는 `/home/unsaved-` 폴더에 있습니다.
- 사이트의 새 버전이 있으면 페이지가 알려 줍니다. **Load it now**를 선택해도 파일은 유지됩니다.

## 자신의 서버 사용 {#use-your-own-server}

예를 들어 언제 바뀔지 직접 정하려면 [웹 버전을 자신의 서버에 올릴](web-server.md) 수 있습니다.

## 라이선스와 개인정보 {#licenses-and-privacy}

페이지가 보내는 모든 것의 [라이선스](https://ide.opendevelop.net/licenses/)를 참조하세요. Git은 자체 라이선스인 GPL 2를 따르며 [소스도 공개](https://github.com/lextudio/web-git)되어 있습니다. [개인정보 페이지](../privacy.md#opendevelop-in-the-browser)도 참조하세요.

## 시험한 내용 {#what-was-tried}

2026년 12월 23일에 macOS의 Chrome에서 개발 빌드를 시험했습니다. 샘플, 세 언어의 빌드, 실행, 중단점, 컴퓨터의 폴더, 디컴파일러, 패키지 업데이트, 새로 고침 후 저장한 파일, 두 번째 탭입니다. 2026년 12월 26일에는 macOS에서 다른 프로그램의 일부인 Chromium 기반 브라우저로 공개 사이트를 시험했습니다. 중단점과 단계 실행이 있는 C# 샘플, 새 콘솔 프로젝트, **터미널** 패널의 명령, 새 C# WPF 프로젝트입니다. XAML에서 창을 바꾸고, 디자이너에서 변경을 확인하고, 프로그램을 실행하고, 단추의 클릭 처리기에 중단점을 놓고 디버그했습니다. 새로 고침 후에도 파일은 있었습니다. 그 브라우저는 컴퓨터의 폴더를 열 수 없고 프로그램 탭을 스스로 열지 않았으므로, 공개 사이트에서는 이 두 가지를 시험하지 않았습니다.

개발자들은 Chromium 기반의 다른 브라우저인 Ardia에서 공개 사이트의 C# WPF 프로그램도 실행하고 디버그했습니다. F#에서는 게시 전의 완성된 사이트에서 이런 프로그램을 실행하고 디버그했습니다. Visual Basic의 WPF 프로그램은 디버그하지 않았습니다. 이 페이지의 나머지는 웹 버전의 소스와 개발자들에게서 온 것이며, 개발자들의 자동 테스트는 WPF 디자이너와 WPF 프로그램 실행도 다룹니다. Edge, Windows, Linux는 시험하지 않았습니다. 2026년 12월 27일에는 같은 브라우저로 공개 사이트의 다음 버전을 시험했습니다. 주소로 연 공개 리포지토리, 당시에는 로그인이 필요 없었던 `git status`, `git log`, `git pull`, 그리고 `dotnet build`와 `dotnet run`, 빌드되어 폼을 표시한 새 C# Windows Forms 프로젝트입니다. 그날 늦게 GitHub 로그인이 켜졌고 페이지가 로그인을 요청하는 것을 보았습니다. 로그인하지는 않았습니다.

그날 저녁에는 Windows Forms 디자이너와 Git 자체가 있는 버전을 공개 사이트에서 시험했습니다. **도구 상자** 패널에서 단추를 끌어다 놓은 새 C# Windows Forms 프로젝트와 Visual Basic 프로젝트 하나씩, Visual Basic에서는 클릭 처리기까지입니다. 브라우저의 새 리포지토리에서 커밋, 태그, **터미널** 패널의 `git stash`와 `git rebase`, **Git 변경 내용**의 커밋, **Git Workbench**를 시험했습니다. `git push`, 서브모듈, 폼의 그림, 폼의 프로젝트 컨트롤, Windows Forms 프로그램 디버그, 디컴파일된 코드 다운로드, 전체 로그인은 시험하지 않았으며, 이 부분은 소스와 개발자의 테스트를 따릅니다. 개발자들은 로그인과 푸시를 모의 GitHub로만 시험했습니다.

화면 크기는 2026년 12월 28일 개발자들의 테스트에서 나온 것입니다. 공개 사이트의 Ardia에서 모든 패널을 연 새 WPF 프로젝트입니다. Windows Forms 디자이너와 단독 C# 파일은 다른 크기에서 시험하지 않았습니다.
