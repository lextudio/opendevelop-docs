---
description: Windows의 OpenDevelop에서 C++ 및 C++/CLI 프로젝트를 열고 빌드합니다. 설치해야 하는 것, 확인하는 방법, 오류 메시지의 의미를 설명합니다.
---

# C++ 프로젝트

Windows에서 **C++ Binding** 추가 기능은 C++ 프로젝트(`.vcxproj`)를 열고 빌드합니다. 이 페이지에서는 그러려면 무엇을 설치해야 하는지, OpenDevelop이 이를 어떻게 찾는지, 프로젝트가 로드되거나 빌드되지 않을 때 원인을 찾는 방법을 설명합니다.

OpenDevelop 6.0.0 이상과 [추가 기능](extra-addins.md)이 필요합니다. C++ 프로젝트는 macOS와 Linux에서 열 수 없습니다.

## 필요한 것 {#what-you-need}

| 솔루션에 포함된 것 | Visual Studio Installer로 설치할 것 |
|---|---|
| C#, Visual Basic, F# 프로젝트만 | 없음. .NET SDK로 충분합니다 |
| C++ 프로젝트 | **C++를 사용한 데스크톱 개발** 워크로드 |
| C++/CLI 프로젝트(`/clr`로 빌드) | 같은 워크로드와, 사용하는 C++ 빌드 도구 버전용 **C++/CLI 지원** 개별 구성 요소 |

Visual Studio와 더 작은 **Build Tools for Visual Studio** 모두 이를 포함합니다. OpenDevelop은 함께 제공하지 않습니다. Microsoft는 [다운로드 페이지](https://visualstudio.microsoft.com/downloads/)에서 두 가지를 각자의 [사용 조건](https://visualstudio.microsoft.com/license-terms/)과 함께 제공합니다. C++/CLI 라이브러리를 사용하는 .NET 11용 C# 프로젝트도 Build Tools만으로 충분합니다. 나중에 추가하려면 [Visual Studio 수정](https://learn.microsoft.com/visualstudio/install/modify-visual-studio)을 참조하세요.

그런 다음 **파일 > 새로 만들기 > 솔루션**을 선택하고 `C++`를 검색합니다. 템플릿은 **C++ Console Program**, **C++ Static Library**, **C++/CLI Class Library**입니다. 새 프로젝트는 소스 파일 `main.cpp` 또는 `MyClass.cpp`와 함께 열립니다.

C 및 C++ 파일의 색은 추가 기능에서 옵니다. 입력하는 동안의 완성과 문제 표시를 위해서는 **Windows용 C++ Clang 도구** 개별 구성 요소 또는 LLVM도 설치하세요. 그러면 추가 기능이 그 언어 서버 `clangd`를 사용합니다. 설치한 뒤 OpenDevelop을 다시 시작하세요. `clangd`가 없으면 완성이 없고 오류는 빌드 후에만 표시되며, OpenDevelop은 이유를 알려 주지 않습니다.

## 작동 방식 {#how-it-works}

`.vcxproj` 파일은 C++ 빌드 도구에만 들어 있는 규칙 파일을 가져옵니다. 규칙 파일이 없으면 OpenDevelop은 프로젝트를 읽을 수조차 없습니다. 그래서 아직 빌드를 시작하지 않았는데도 열리지 않습니다.

| 프로젝트 | 빌드하는 것 |
|---|---|
| C++ 프로젝트 | C++ 빌드 도구의 `MSBuild.exe` |
| 직접 또는 다른 프로젝트를 거쳐 C++ 프로젝트를 참조하는 .NET 프로젝트 | 같은 `MSBuild.exe`. 빌드가 C++ 프로젝트도 읽기 때문입니다 |
| 같은 솔루션에 있더라도 그 밖의 모든 .NET 프로젝트 | **도구 > 옵션 > .NET SDK**에서 선택한 .NET SDK, 또는 [선택한 경우](installation.md#build-tools) Visual Studio의 MSBuild |

따라서 C++ 프로젝트를 참조하는 C# 프로젝트는 반드시 옵션의 .NET SDK로 빌드되지는 않습니다. 같은 이유로 `dotnet build`는 이 프로젝트에서 실패합니다.

OpenDevelop은 Visual Studio Installer의 프로그램인 `vswhere`에 컴퓨터의 설치 목록을 묻습니다. 기본적으로 필요한 것을 모두 갖춘 가장 최신 설치를 사용합니다. 정식 릴리스가 미리 보기보다 우선합니다. **도구 > 옵션 > .NET SDK**에서 하나 또는 폴더를 직접 선택할 수도 있습니다. [Windows의 Build Tools](installation.md#build-tools)를 참조하세요. 추가 기능은 OpenDevelop 6.0.1 이상에서 이 선택을 따릅니다.

## 원인 찾기 {#find-the-fault}

다음 확인을 순서대로 진행하세요. 명령은 PowerShell용입니다.

### 1. 설치가 있나요? {#check-the-installation}

```powershell
& "${env:ProgramFiles(x86)}\Microsoft Visual Studio\Installer\vswhere.exe" -all -prerelease -products * -property installationPath
```

모든 설치의 폴더가 나열됩니다. 목록이 비어 있거나 `vswhere.exe`가 없으면 Visual Studio Installer로 설치한 것이 없습니다. 다른 컴퓨터에서 복사한 폴더는 찾지 못합니다.

### 2. C++ 빌드 도구가 있나요? {#check-the-tools}

목록의 폴더를 첫 번째 줄에 넣으세요.

```powershell
$vs = "C:\Program Files\Microsoft Visual Studio\..."
Test-Path "$vs\VC\Tools\MSVC"
Test-Path "$vs\MSBuild\Microsoft\VC\v*\Microsoft.Cpp.Default.props"
Test-Path "$vs\MSBuild\Current\Bin\MSBuild.exe"
```

세 가지 모두 적어도 한 설치에서 `True`여야 합니다. 그렇지 않으면 Visual Studio Installer에서 **C++를 사용한 데스크톱 개발** 워크로드를 추가하세요.

### 3. C++/CLI가 있나요? {#check-cpp-cli}

`/clr`로 빌드하는 프로젝트에만 해당합니다.

```powershell
Get-ChildItem "$vs\VC\Tools\MSVC\*\lib\x64\msvcmrt.lib"
```

다른 플랫폼은 `x64` 대신 `x86` 또는 `arm64`를 적으세요. 경로에는 C++ 빌드 도구의 버전이 들어 있습니다. 여러 버전이 있으면 프로젝트를 빌드하는 버전용 파일이 필요합니다.

### 4. OpenDevelop 밖에서 프로젝트가 빌드되나요? {#build-outside}

같은 프로그램으로 같은 프로젝트를 빌드하세요.

```powershell
& "$vs\MSBuild\Current\Bin\MSBuild.exe" MyLibrary.vcxproj -p:Configuration=Debug -p:Platform=x64
& "$vs\MSBuild\Current\Bin\MSBuild.exe" MyApp.csproj -restore -p:Configuration=Debug -p:Platform=x64
```

두 번째 줄은 C++ 프로젝트를 참조하는 C# 프로젝트용입니다.

- **여기서도 실패하면:** 원인은 프로젝트나 설치된 도구에 있습니다. 메시지는 다른 도구에서와 같으므로 검색할 수 있습니다.
- **여기서는 되지만 OpenDevelop에서는 안 되면:** **출력** 패널의 텍스트와 함께 [보고해 주세요](https://github.com/lextudio/OpenDevelop/issues).

### 5. 무언가를 설치한 뒤 {#after-an-installation}

솔루션을 닫았다가 다시 여세요. OpenDevelop이 이전에 도구를 찾지 못했다면 다시 찾으므로 재시작할 필요가 없습니다. 이미 설치를 찾았다면 계속 그것을 사용합니다. 나중에 설치한 더 새로운 Visual Studio를 사용하려면 OpenDevelop을 다시 시작하거나 [옵션에서 선택](installation.md#build-tools)하세요.

## 메시지 {#messages}

### "C++ projects need the C++ build tools, which were not found" {#build-tools-not-found}

프로젝트가 로드되지 않았습니다. OpenDevelop이 C++ 컴파일러, 규칙 파일, `MSBuild.exe`가 있는 설치를 찾지 못했습니다.

1. Visual Studio Installer로 **C++를 사용한 데스크톱 개발** 워크로드를 설치합니다.
2. 솔루션을 다시 엽니다.
3. 메시지가 다시 나오면 [첫 번째](#check-the-installation)와 [두 번째 확인](#check-the-tools)을 하세요.

### "The project uses C++/CLI, whose support was not found" {#cli-support-not-found}

C++ 빌드 도구는 있지만, 빌드하는 플랫폼용 `/clr` 부분이 없습니다.

1. Visual Studio Installer에서 **수정**을 선택한 다음 **개별 구성 요소**를 선택합니다.
2. `C++/CLI`를 검색하고 C++ 빌드 도구 버전용 지원을 선택합니다.
3. 다시 빌드합니다. 메시지가 다시 나오면 [세 번째 확인](#check-cpp-cli)을 하세요. 경로의 버전을 살펴보세요.

### MSB4278 {#msb4278}

가져온 파일이 없으며 Visual Studio 구성 요소의 일부인 것 같다는 뜻입니다. .NET SDK가 C++ 프로젝트를 읽으려 했습니다. C++ 프로젝트 또는 C++ 프로젝트를 참조하는 프로젝트에 `dotnet build`를 사용하면 나타납니다. [네 번째 확인](#build-outside)처럼 `MSBuild.exe`를 사용하세요.

OpenDevelop 자체에서 나타나면 6.0.0 이상인지 확인하세요.

### NETSDK1145 {#netsdk1145}

.NET SDK의 팩이 없다는 뜻입니다. C++ 프로젝트에서는 보통 플랫폼이 원인입니다. 플랫폼이 없으면 C++ 프로젝트는 Win32용 프로젝트로 간주되고, .NET SDK에는 그런 팩이 없습니다. 예를 들어 `-p:Platform=x64`처럼 플랫폼을 지정하세요.

OpenDevelop은 플랫폼을 직접 지정합니다. 거기서 메시지가 보이거나 플랫폼을 지정해도 남으면 다른 이유를 찾으세요. Microsoft는 C++/CLI 프로젝트에서 Visual Studio의 것보다 새로운 .NET SDK가 원인인 경우가 많다고 합니다. [NETSDK1145에 관한 페이지](https://learn.microsoft.com/dotnet/core/tools/sdk-errors/netsdk1145)에 해결 방법이 있습니다.

## 작동하지 않는 것 {#limits}

- C++ 프로젝트는 Windows에서만 작동합니다.
- 일반 C++ 프로그램은 F5로 디버그할 수 없습니다. Ctrl+F5로 실행하세요. [C# 프로그램의 C++ 라이브러리](debugging.md#native-code)는 디버그할 수 있습니다.
- 새 C++ 솔루션은 이전 버전으로 만들었다는 탭과 함께 열릴 수 있습니다. 업그레이드할 것은 없으므로 탭을 닫으세요.
- C++/CLI는 라이브러리용입니다. .NET은 C++/CLI 프로그램을 지원하지 않습니다.
- C# 편집기는 C++/CLI 라이브러리를 처음 빌드한 뒤에야 그 형식을 완성합니다.

개발자들은 Windows에서 Build Tools 2026 18.11과 .NET SDK 11.0.100으로, Visual Studio 없이, C++/CLI 프로젝트를 참조하는 .NET 11용 C# 프로젝트를 시험했습니다. 빌드되고 실행되었으며, F5로 C# 코드의 중단점에서 멈추었고, C# 편집기는 라이브러리의 형식을 완성했습니다. 이전 버전은 시험하지 않았습니다. 콘솔 프로그램과 정적 라이브러리도 Debug와 Release로 빌드하고, 프로그램을 실행하고, **오류 목록**의 컴파일러 오류를 두 번 클릭해 보았습니다. 릴리스 `v6.0.0-rc12`의 추가 기능으로는 `clangd`가 없는 컴퓨터에서 콘솔 프로그램을 빌드했으며, 색과 **오류 목록**이 작동했습니다. `clangd`를 포함해 이 페이지의 나머지는 추가 기능의 소스에서 가져온 것이며, 저는 직접 시험해 보지 않았습니다.
