# PowerShell

PowerShell 추가 기능은 PowerShell 스크립트에 자동 완성, 검사, 서식 지정, 도움말, 실행, 디버깅 기능을 추가합니다.

> **새 기능이며 미리 보기입니다.** 이 추가 기능은 [opendevelop-addins](https://github.com/lextudio/opendevelop-addins)의 릴리스 `v6.0.2`에 포함되어 있으며 OpenDevelop 6.0.0 이상에서 작동합니다. [별도 추가 기능](extra-addins.md)의 설명대로 **추가 기능 관리자**에서 설치하세요.

## 필요한 항목 {#what-you-need}

[PowerShell](https://learn.microsoft.com/powershell/scripting/install/installing-powershell) 7.4.6 이상(`pwsh`). 추가 기능에는 자동 완성과 검사를 제공하는 PowerShell Editor Services가 포함되어 있습니다. OpenDevelop이 찾지 못하는 위치에 `pwsh`가 설치되어 있으면 **도구 > 옵션 > PowerShell**에서 선택하세요.

## 스크립트 작성 {#write-a-script}

`.ps1`, `.psm1` 또는 `.psd1` 파일을 여세요. 자동 완성, 탐색, **오류 목록**에 표시되는 PSScriptAnalyzer의 검사 결과를 사용할 수 있습니다. 편집기의 오른쪽 클릭 메뉴에는 **Show PowerShell Help**와 **Expand PowerShell Aliases**도 있습니다.

**Format Document**는 **도구 > 옵션 > PowerShell**의 스타일과 옵션을 따릅니다. 같은 페이지에 스크립트의 인수와 PSScriptAnalyzer의 설정 파일도 있습니다.

## 실행 및 디버그 {#run-and-debug}

- **디버그 > Run PowerShell Script**는 터미널에서 스크립트를 실행합니다.
- **F8**은 선택한 줄을 실행합니다.
- **디버그 > Debug PowerShell Script**는 스크립트를 디버그합니다. 스크립트는 터미널의 PowerShell 콘솔에서 실행되며, 일시 중지된 동안 거기에 명령을 입력할 수 있습니다.

## Pester 테스트 {#pester-tests}

`*.Tests.ps1`라는 이름의 파일에서 **Run Pester Tests**는 캐럿 위치의 `Describe`, `Context` 또는 `It` 블록이나 파일 전체를 실행합니다. **Debug Pester Tests**는 같은 작업을 디버거에서 수행합니다. 둘 다 Pester 5 이상이 필요합니다.

## 시험한 내용 {#what-was-tried}

개발자들은 Ubuntu(ARM64)의 OpenDevelop 6.0.2에서 추가 기능 관리자로 이 추가 기능을 설치했고, PowerShell이 설치된 상태에서 `.ps1` 파일의 자동 완성을 확인했습니다. 이 릴리스에서는 디버깅과 Pester 테스트를 시험하지 않았습니다. 저는 이 추가 기능을 시험하지 않았습니다.
