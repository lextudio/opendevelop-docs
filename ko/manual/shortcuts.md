# 바로 가기 키

6.0.1부터는 **도구 > 옵션 > 일반 > 키보드**의 **구성표**에서 키 구성표를 선택합니다.

- **Visual Studio**가 기본값이며, 업데이트한 후에도 마찬가지입니다. 해당 키는 [파일](#files)부터 시작하는 처음 표들에 있습니다.
- **[SharpDevelop](#sharpdevelop)**에는 6.0.0의 키가 있습니다. 이전 키를 되돌리려면 이 항목을 선택하세요.
- **[Rider](#rider)**에는 해당 프로그램의 키가 있습니다.

직접 변경한 바로 가기 키는 그대로 유지됩니다. 같은 페이지에서 모든 바로 가기 키를 변경할 수 있으며, 자신의 키를 사용자 구성표로 저장할 수 있습니다.

쉼표는 키를 차례로 누른다는 뜻이고, 세미콜론은 같은 기능을 하는 두 키를 구분하며, `/`는 한 행의 명령을 구분합니다. 대시는 키가 없다는 뜻입니다. 키보드와 데스크톱 환경이 일부 키를 가로챌 수 있습니다. [macOS](#macos), [Linux](#linux), [Windows](#windows)를 참조하세요.

## 파일 {#files}

| 하려는 일 | 명령 | Windows, Linux | macOS |
|---|---|---|---|
| 파일 만들기 | **파일 > 새로 만들기 > 파일** | Ctrl+N | Cmd+N |
| 솔루션 만들기 | **파일 > 새로 만들기 > 솔루션** | Ctrl+Shift+N | Cmd+Shift+N |
| 프로젝트에 새 항목 추가 | **추가 > 새 항목** | Ctrl+Shift+A | Cmd+Shift+A |
| 프로젝트에 기존 파일 추가 | **추가 > 기존 항목** | Alt+Shift+A | Cmd+Option+A |
| 파일 열기 | **파일 > 열기 > 파일** | Ctrl+O | Cmd+O |
| 프로젝트 또는 솔루션 열기 | **파일 > 열기 > 프로젝트/솔루션** | Ctrl+Shift+O | Cmd+Shift+O |
| 저장 | **파일 > 저장** | Ctrl+S | Cmd+S |
| 모두 저장 | **파일 > 모두 저장** | Ctrl+Shift+S | Cmd+Shift+S |
| 파일 닫기 | **파일 > 닫기 > 파일** | Ctrl+F4; Ctrl+W | Cmd+F4; Cmd+W |
| 솔루션 닫기 | **파일 > 닫기 > 솔루션** | Ctrl+Shift+F4 | Cmd+Shift+F4 |
| 디스크에서 파일 다시 로드 | **파일 > 파일 다시 읽기** | – | – |
| 인쇄 | **파일 > 인쇄** | Ctrl+P | Cmd+P |

## 편집 {#editing}

| 하려는 일 | 명령 | Windows, Linux | macOS |
|---|---|---|---|
| 실행 취소, 다시 실행 | **편집 > 실행 취소**, **편집 > 다시 실행** | Ctrl+Z / Ctrl+Y | Cmd+Z / Cmd+Y |
| 잘라내기, 복사, 붙여넣기 | **편집 > 잘라내기**, **복사**, **붙여넣기** | Ctrl+X / Ctrl+C / Ctrl+V | Cmd+X / Cmd+C / Cmd+V |
| 클립보드 기록에서 붙여넣기 | **편집 > 삽입 > 클립보드 링에서 붙여넣기** | Ctrl+Shift+V | Cmd+Shift+V |
| 새 GUID 삽입 | **편집 > 삽입 > 새 GUID 넣기** | Ctrl+Shift+G | Cmd+Shift+G |
| 모두 선택 | **편집 > 모두 선택** | Ctrl+A | Cmd+A |
| 줄 삭제 | **줄 삭제** | Ctrl+Shift+L | Cmd+Shift+L |
| 선택 영역을 코드로 감싸기 | **편집 > 형식 > 다음으로 감싸기** | Ctrl+K, Ctrl+S | Cmd+K, Cmd+S |
| 선택 영역을 주석으로 처리 | **편집 > 형식 > 이 부분을 주석으로** | Ctrl+K, Ctrl+C; Ctrl+K, Ctrl+U; Ctrl+/ | Cmd+K, Cmd+C; Cmd+K, Cmd+U; Cmd+/ |
| 들여쓰기 | **편집 > 형식 > 들여 쓰기** | Ctrl+I | Cmd+I |
| 서식 다시 지정 | **편집 > 형식 > 서식 다시 지정** | Ctrl+K, Ctrl+D; Ctrl+K, Ctrl+F | Cmd+K, Cmd+D; Cmd+K, Cmd+F |
| using 제거 및 정렬 | **Using 제거 및 정렬** | Ctrl+R, Ctrl+G | Cmd+R, Cmd+G |
| 빠른 수정 표시 | 전구 아이콘 | Ctrl+.; Ctrl+T | Cmd+.; Cmd+T |
| 캐럿 위치의 블록 접기 또는 펼치기 | **편집 > 코드 접기 > 접기/펼치기** | Ctrl+M, Ctrl+M | Cmd+Shift+M |
| 모든 블록 접기 또는 펼치기 | **편집 > 코드 접기 > 전체 접기/펼치기** | Ctrl+M, Ctrl+L | Cmd+K, Cmd+0 |
| 메서드 본문 접기 | **편집 > 코드 접기 > 정의만 보이기** | Ctrl+M, Ctrl+O | Cmd+Shift+P |

## 검색과 탐색 {#search-and-navigation}

| 하려는 일 | 명령 | Windows, Linux | macOS |
|---|---|---|---|
| 찾기 | **검색 > 찾기** | Ctrl+Shift+F | Cmd+Shift+F |
| 다음 일치 항목 찾기 | **검색 > 다음 찾기** | F3 | F3 |
| 바꾸기 | **검색 > 바꾸기** | Ctrl+H; Ctrl+Shift+H | Cmd+Shift+H |
| 줄, 형식 또는 파일로 이동 | **검색 > 지정한 줄로 가기** | Ctrl+G; Ctrl+, | Cmd+G; Cmd+, |
| 정의로 이동 | **검색 > 정의로 가기** | F12 | F12 |
| 형식의 정의로 이동 | **형식 정의로 이동** | – | – |
| 모든 사용 위치 찾기 | **검색 > 참조 찾기** | Shift+F12 | Shift+F12 |
| 호출자 찾기 | **호출자 찾기** | Ctrl+K, Ctrl+T | Cmd+K, Cmd+T |
| 구현으로 이동 | **검색 > 구현으로 이동** | Ctrl+F12 | Cmd+F12 |
| 파생 기호 찾기 | **검색 > 파생 기호 찾기** | F6 | F6 |
| 기본 기호 찾기 | **검색 > 기본 기호 찾기** | Alt+Home | Option+Home |
| 짝이 되는 괄호로 이동 | **검색 > 짝을 이루는 괄호로 가기** | Ctrl+] | Cmd+] |
| 뒤로 가기, 앞으로 가기 | **뒤로 가기**, **앞으로 가기** | Ctrl+- / Ctrl+Shift+- | Cmd+- / Cmd+Shift+- |
| 기호 이름 바꾸기 | **검색 > 이름 바꾸기** | Ctrl+R, Ctrl+R | Cmd+R, Cmd+R |
| 책갈피 설정 또는 제거 | **검색 > 책갈피 표시/지우기** | Ctrl+K, Ctrl+K | Cmd+K, Cmd+K |
| 다음 또는 이전 책갈피로 이동 | **검색 > 다음 책갈피**, **이전 책갈피** | Ctrl+K, Ctrl+N / Ctrl+K, Ctrl+P | Cmd+K, Cmd+N / Cmd+K, Cmd+P |
| 모든 책갈피 제거 | **검색 > 모든 책갈피 지우기** | Ctrl+K, Ctrl+L | Cmd+K, Cmd+L |

## 빌드와 디버그 {#building-and-debugging}

| 하려는 일 | 명령 | Windows, Linux | macOS |
|---|---|---|---|
| 솔루션 빌드 | **빌드 > 솔루션 빌드** | Ctrl+Shift+B | Cmd+Shift+B |
| 솔루션 다시 빌드 | **빌드 > 솔루션 새로 빌드** | Alt+F8 | Option+F8 |
| 선택한 프로젝트 빌드 또는 다시 빌드 | **빌드** 메뉴의 프로젝트 명령 | Ctrl+B / Alt+F9 | Cmd+B / Option+F9 |
| 실행 중인 빌드 중지 | **빌드 > 빌드 무르기** | Ctrl+Break; Pause | Cmd+Break; Pause |
| 실행 또는 멈춘 뒤 계속 | **디버그 > 실행**, **디버그 계속하기** | F5 / F5 | F5 / F5 |
| 디버거 없이 실행 | **디버그 > 디버거 없이 실행** | Ctrl+F5 | Option+F5 |
| 마지막 빌드 실행 | **디버그 > 마지막 빌드 실행** | Ctrl+Shift+F5 | Cmd+Shift+F5 |
| 프로그램 중지 | **디버그 > 프로세스 종료** | Shift+F5 | Shift+F5 |
| 프로그램 일시 중지 | **디버그 > 중단** | Ctrl+Alt+Break | Cmd+Option+Break |
| 실행 중인 프로그램에 연결 | **디버그 > 프로세스에 연결** | Ctrl+Alt+P | Cmd+Option+P |
| 실행 중인 프로그램에 코드 변경 내용 적용 | **핫 리로드 변경 내용 적용** | Alt+F10 | Option+F10 |
| 프로시저 단위, 한 단계씩, 프로시저 나가기 | **디버그 > 프로시저 단위 실행**, **한 단계씩 코드 실행**, **프로시저 나가기** | F10 / F11 / Shift+F11 | F10 / F11 / Shift+F11 |
| 해당 줄의 호출 하나로 한 단계씩 들어가기 | **특정 호출로 한 단계씩 코드 실행** | Shift+Alt+F11 | Shift+Option+F11 |
| 중단점 설정 또는 제거 | **디버그 > 중단점 설정/해제** | F9 | F9 |
| 디버깅 중 캐럿이 있는 줄까지 실행(6.0.1부터) | **커서까지 실행** | Ctrl+F10 | Cmd+F10 |
| 중단점을 무시하고 캐럿이 있는 줄까지 실행 | **커서까지 강제 실행** | Ctrl+Alt+F10 | Cmd+Option+F10 |
| 다음에 다른 줄의 문 실행 | **다음 문 설정** | Ctrl+Shift+F10 | Cmd+Shift+F10 |
| 다음에 실행될 줄로 돌아가기 | **다음 문 표시** | Alt+Num * | Option+Num * |
| 프로그램이 멈춘 동안 값 확인 | **간략한 조사식** | Shift+F9 | Shift+F9 |
| [C# 또는 F# Interactive](interactive.md)로 코드 보내기 | **편집 > C# Interactive로 보내기**, **F# Interactive로 보내기** | Alt+Enter | Option+Enter |
| 식 조사 | **디버그 > 조사식 추가** | Ctrl+F7 | Cmd+F7 |

6.0.1부터 **프로젝트** 패널과 디버거 패널에서 Shift+F10 또는 메뉴 키를 누르면 상황에 맞는 메뉴가 열립니다. 편집기에서는 캐럿 위치에 메뉴가 열립니다.

## 창과 패널 {#windows-and-pads}

| 하려는 일 | 명령 | Windows, Linux | macOS |
|---|---|---|---|
| 속성 패널 표시 | **보기 > 속성** | F4 | F4 |
| 프로젝트 패널 표시 | **보기 > 프로젝트** | Ctrl+Alt+L | Cmd+Option+L |
| 도구 패널 표시 | **보기 > 도구** | Ctrl+Alt+X | Cmd+Option+X |
| 출력 패널 표시 | **보기 > 출력** | Ctrl+Alt+O | Cmd+Option+O |
| 개요 패널 표시 | **보기 > 개요** | Ctrl+Alt+T | Cmd+Option+T |
| 오류 목록 표시 | **보기 > 오류 목록** | Ctrl+\\, Ctrl+E | Cmd+\\, Cmd+E |
| 작업 목록 표시 | **보기 > 작업 목록** | Ctrl+\\, Ctrl+T | Cmd+\\, Cmd+T |
| 검색 결과 패널 표시 | **보기 > 도구 > 검색 결과** | – | – |
| 책갈피 패널 표시 | **보기 > 도구 > 책갈피** | Ctrl+K, Ctrl+W | Cmd+K, Cmd+W |
| 단위 테스트 패널 표시 | **보기 > 도구 > 단위 테스트** | – | – |
| Git 변경 내용 패널 표시 | **보기 > Git 변경 내용** | Ctrl+0, Ctrl+G | Cmd+0, Cmd+G |
| Git Workbench 열기 | **Git Workbench** | – | – |
| 디버거 패널 표시: 중단점, 호출 스택, 스레드 | **보기 > 디버그** | Ctrl+Alt+B / Ctrl+Alt+C / Ctrl+Alt+H | Cmd+Option+B / Cmd+Option+C / – |
| 디버거 패널 표시: 로드된 모듈, 레지스터, 디스어셈블리 | **보기 > 디버그** | Ctrl+Alt+U / Ctrl+Alt+G / Ctrl+Alt+D | Cmd+Option+U / Cmd+Option+G / – |
| 디버거 패널 표시: 프로세스, 콘솔 | **보기 > 디버그** | Ctrl+Alt+Z / Ctrl+Alt+I | Cmd+Option+Z / Cmd+Option+I |
| 터미널 표시 | **보기 > 터미널** | `` Ctrl+` `` | `` Control+` `` |
| 다른 터미널 시작 | **보기 > 새 터미널** | `` Ctrl+Shift+` `` | `` Control+Shift+` `` |
| 다음 또는 이전 탭으로 이동 | **창 > 다음 창**, **이전 창** | Ctrl+Tab; Ctrl+F6 / Ctrl+Shift+Tab; Ctrl+Shift+F6 | Control+Tab; Cmd+F6 / Control+Shift+Tab; Cmd+Shift+F6 |
| 미리 보기 탭 열어 두기 | **창 > 탭 열어 두기** | Ctrl+Alt+Home | Cmd+Option+Home |
| 전체 화면 | **전체 화면** | Alt+Shift+Enter | Option+Shift+Enter |
| Windows Forms 디자인의 코드 표시 | **코드 보기** | F7 | F7 |
| 옵션 열기 | **도구 > 옵션** | – | – |
| 상황 도움말 | **도움말 > 상황 도움말** | F1 | F1 |
| 도움말 항목 | **도움말 > 도움말 항목** | Alt+F1 | Option+F1 |

## SharpDevelop 구성표 {#sharpdevelop}

6.0.0의 키입니다.

### 파일 {#sd-files}

| 하려는 일 | 명령 | Windows, Linux | macOS |
|---|---|---|---|
| 파일 만들기 | **파일 > 새로 만들기 > 파일** | Ctrl+N | Cmd+N |
| 솔루션 만들기 | **파일 > 새로 만들기 > 솔루션** | Ctrl+Shift+N | Cmd+Shift+N |
| 파일 열기 | **파일 > 열기 > 파일** | Ctrl+O | Cmd+O |
| 프로젝트 또는 솔루션 열기 | **파일 > 열기 > 프로젝트/솔루션** | Ctrl+Shift+O | Cmd+Shift+O |
| 저장 | **파일 > 저장** | Ctrl+S | Cmd+S |
| 모두 저장 | **파일 > 모두 저장** | Ctrl+Shift+S | Cmd+Shift+S |
| 파일 닫기 | **파일 > 닫기 > 파일** | Ctrl+F4 | Cmd+F4 |
| 솔루션 닫기 | **파일 > 닫기 > 솔루션** | Ctrl+Shift+F4 | Cmd+Shift+F4 |
| 디스크에서 파일 다시 로드 | **파일 > 파일 다시 읽기** | Ctrl+Shift+U | Cmd+Shift+U |
| 인쇄 | **파일 > 인쇄** | Ctrl+P | Cmd+P |

### 편집 {#sd-editing}

| 하려는 일 | 명령 | Windows, Linux | macOS |
|---|---|---|---|
| 실행 취소, 다시 실행 | **편집 > 실행 취소**, **편집 > 다시 실행** | Ctrl+Z / Ctrl+Y | Cmd+Z / Cmd+Y |
| 잘라내기, 복사, 붙여넣기 | **편집 > 잘라내기**, **복사**, **붙여넣기** | Ctrl+X / Ctrl+C / Ctrl+V | Cmd+X / Cmd+C / Cmd+V |
| 클립보드 기록에서 붙여넣기 | **편집 > 삽입 > 클립보드 링에서 붙여넣기** | Ctrl+Shift+V | Cmd+Shift+V |
| 새 GUID 삽입 | **편집 > 삽입 > 새 GUID 넣기** | Ctrl+Shift+G | Cmd+Shift+G |
| 모두 선택 | **편집 > 모두 선택** | Ctrl+A | Cmd+A |
| 줄 삭제 | **줄 삭제** | Ctrl+D | Cmd+D |
| 선택 영역을 코드로 감싸기 | **편집 > 형식 > 다음으로 감싸기** | Ctrl+J | Cmd+J |
| 선택 영역을 주석으로 처리 | **편집 > 형식 > 이 부분을 주석으로** | Ctrl+/ | Cmd+/ |
| 들여쓰기 | **편집 > 형식 > 들여 쓰기** | Ctrl+I | Cmd+I |
| 서식 다시 지정 | **편집 > 형식 > 서식 다시 지정** | Ctrl+Shift+I | Cmd+Shift+I |
| 빠른 수정 표시 | 전구 아이콘 | Ctrl+T | Cmd+T |
| 캐럿 위치의 블록 접기 또는 펼치기 | **편집 > 코드 접기 > 접기/펼치기** | Ctrl+Shift+M | Cmd+Shift+M |
| 모든 블록 접기 또는 펼치기 | **편집 > 코드 접기 > 전체 접기/펼치기** | Ctrl+Shift+L | Cmd+Shift+L |
| 메서드 본문 접기 | **편집 > 코드 접기 > 정의만 보이기** | Ctrl+Shift+P | Cmd+Shift+P |

### 검색 및 탐색 {#sd-search-and-navigation}

| 하려는 일 | 명령 | Windows, Linux | macOS |
|---|---|---|---|
| 찾기 | **검색 > 찾기** | Ctrl+Shift+F | Cmd+Shift+F |
| 다음 일치 항목 찾기 | **검색 > 다음 찾기** | F3 | F3 |
| 바꾸기 | **검색 > 바꾸기** | Ctrl+H | Control+H |
| 줄, 형식 또는 파일로 이동 | **검색 > 지정한 줄로 가기** | Ctrl+G | Cmd+G |
| 정의로 이동 | **검색 > 정의로 가기** | Ctrl+Enter | Cmd+Enter |
| 모든 사용 위치 찾기 | **검색 > 참조 찾기** | F12 | F12 |
| 구현으로 이동 | **검색 > 구현으로 이동** | Ctrl+F12 | Cmd+F12 |
| 파생 기호 찾기 | **검색 > 파생 기호 찾기** | F6 | F6 |
| 기본 기호 찾기 | **검색 > 기본 기호 찾기** | Shift+F6; Ctrl+F6 | Shift+F6; Cmd+F6 |
| 짝이 되는 괄호로 이동 | **검색 > 짝을 이루는 괄호로 가기** | Ctrl+B | Cmd+B |
| 기호 이름 바꾸기 | **검색 > 이름 바꾸기** | Ctrl+R | Cmd+R |
| 책갈피 설정 또는 제거 | **검색 > 책갈피 표시/지우기** | Ctrl+M | Control+M |
| 다음 또는 이전 책갈피로 이동 | **검색 > 다음 책갈피**, **이전 책갈피** | Ctrl+. / Ctrl+, | Cmd+. / Cmd+, |

### 빌드 및 디버깅 {#sd-building-and-debugging}

| 하려는 일 | 명령 | Windows, Linux | macOS |
|---|---|---|---|
| 솔루션 빌드 | **빌드 > 솔루션 빌드** | F8 | F8 |
| 솔루션 다시 빌드 | **빌드 > 솔루션 새로 빌드** | Alt+F8 | Option+F8 |
| 선택한 프로젝트 빌드 또는 다시 빌드 | **빌드** 메뉴의 프로젝트 명령 | F9 / Alt+F9 | F9 / Option+F9 |
| 실행 중인 빌드 중지 | **빌드 > 빌드 무르기** | Pause | Pause |
| 실행 또는 멈춘 뒤 계속 | **디버그 > 실행**, **디버그 계속하기** | F5 / F5 | F5 / F5 |
| 디버거 없이 실행 | **디버그 > 디버거 없이 실행** | Ctrl+F5 | Control+F5 |
| 마지막 빌드 실행 | **디버그 > 마지막 빌드 실행** | Ctrl+Shift+F5 | Cmd+Shift+F5 |
| 프로그램 중지 | **디버그 > 프로세스 종료** | Shift+F5 | Shift+F5 |
| 프로시저 단위, 한 단계씩, 프로시저 나가기 | **디버그 > 프로시저 단위 실행**, **한 단계씩 코드 실행**, **프로시저 나가기** | F10 / F11 / Shift+F11 | F10 / F11 / Shift+F11 |
| 해당 줄의 호출 하나로 한 단계씩 들어가기 | **특정 호출로 한 단계씩 코드 실행** | Shift+Alt+F11 | Shift+Option+F11 |
| 중단점 설정 또는 제거 | **디버그 > 중단점 설정/해제** | F7 | F7 |
| 디버깅 중 캐럿이 있는 줄까지 실행(6.0.1부터) | **커서까지 실행** | Ctrl+F10 | Cmd+F10 |
| 중단점을 무시하고 캐럿이 있는 줄까지 실행 | **커서까지 강제 실행** | Ctrl+Alt+F10 | Cmd+Option+F10 |
| 프로그램이 멈춘 동안 값 확인 | **간략한 조사식** | Shift+F9 | Shift+F9 |
| [C# 또는 F# Interactive](interactive.md)로 코드 보내기 | **편집 > C# Interactive로 보내기**, **F# Interactive로 보내기** | Alt+Enter | Option+Enter |
| 식 조사 | **디버그 > 조사식 추가** | Ctrl+F7 | Cmd+F7 |

### 창과 패널 {#sd-windows-and-pads}

| 하려는 일 | 명령 | Windows, Linux | macOS |
|---|---|---|---|
| 속성 패널 표시 | **보기 > 속성** | F4 | F4 |
| 터미널 표시 | **보기 > 터미널** | `` Ctrl+` `` | `` Control+` `` |
| 다른 터미널 시작 | **보기 > 새 터미널** | `` Ctrl+Shift+` `` | `` Control+Shift+` `` |
| 다음 또는 이전 탭으로 이동 | **창 > 다음 창**, **이전 창** | Ctrl+Tab / Ctrl+Shift+Tab | Control+Tab / Control+Shift+Tab |
| 미리 보기 탭 열어 두기 | **창 > 탭 열어 두기** | Ctrl+Alt+Home | Cmd+Option+Home |
| 상황 도움말 | **도움말 > 상황 도움말** | F1 | F1 |
| 도움말 항목 | **도움말 > 도움말 항목** | Alt+F1 | Option+F1 |

## Rider 구성표 {#rider}

이 구성표에서 키가 있는 명령만 나열됩니다.

### 파일 {#rider-files}

| 하려는 일 | 명령 | Windows, Linux | macOS |
|---|---|---|---|
| 파일 만들기 | **파일 > 새로 만들기 > 파일** | Ctrl+Alt+Insert | Cmd+Option+Insert |
| 파일 열기 | **파일 > 열기 > 파일** | Ctrl+O | Cmd+O |
| 프로젝트 또는 솔루션 열기 | **파일 > 열기 > 프로젝트/솔루션** | Ctrl+Shift+O | Cmd+Shift+O |
| 저장 | **파일 > 저장** | Ctrl+S | Cmd+S |
| 모두 저장 | **파일 > 모두 저장** | Ctrl+Shift+S | Cmd+Shift+S |
| 파일 닫기 | **파일 > 닫기 > 파일** | Ctrl+F4 | Cmd+F4 |
| 솔루션 닫기 | **파일 > 닫기 > 솔루션** | Ctrl+Shift+F4 | Cmd+Shift+F4 |
| 인쇄 | **파일 > 인쇄** | Ctrl+P | Cmd+P |

### 편집 {#rider-editing}

| 하려는 일 | 명령 | Windows, Linux | macOS |
|---|---|---|---|
| 실행 취소, 다시 실행 | **편집 > 실행 취소**, **편집 > 다시 실행** | Ctrl+Z / Ctrl+Y | Cmd+Z / Cmd+Y |
| 잘라내기, 복사, 붙여넣기 | **편집 > 잘라내기**, **복사**, **붙여넣기** | Ctrl+X / Ctrl+C / Ctrl+V | Cmd+X / Cmd+C / Cmd+V |
| 클립보드 기록에서 붙여넣기 | **편집 > 삽입 > 클립보드 링에서 붙여넣기** | Ctrl+Shift+V | Cmd+Shift+V |
| 새 GUID 삽입 | **편집 > 삽입 > 새 GUID 넣기** | Ctrl+Shift+G | Cmd+Shift+G |
| 모두 선택 | **편집 > 모두 선택** | Ctrl+A | Cmd+A |
| 선택 영역을 코드로 감싸기 | **편집 > 형식 > 다음으로 감싸기** | Ctrl+Alt+T | Cmd+Option+T |
| 선택 영역을 주석으로 처리 | **편집 > 형식 > 이 부분을 주석으로** | Ctrl+/ | Cmd+/ |
| 들여쓰기 | **편집 > 형식 > 들여 쓰기** | Ctrl+Alt+I | Cmd+Option+I |
| 서식 다시 지정 | **편집 > 형식 > 서식 다시 지정** | Ctrl+Alt+L | Cmd+Option+L |
| 빠른 수정 표시 | 전구 아이콘 | Alt+Enter | Option+Enter |
| 캐럿 위치의 블록 접기 또는 펼치기 | **편집 > 코드 접기 > 접기/펼치기** | Ctrl+. | Cmd+. |
| 모든 블록 접기 또는 펼치기 | **편집 > 코드 접기 > 전체 접기/펼치기** | Ctrl+Shift+Num - | Cmd+Shift+Num - |
| 메서드 본문 접기 | **편집 > 코드 접기 > 정의만 보이기** | Ctrl+Shift+P | Cmd+Shift+P |

### 검색 및 탐색 {#rider-search-and-navigation}

| 하려는 일 | 명령 | Windows, Linux | macOS |
|---|---|---|---|
| 찾기 | **검색 > 찾기** | Ctrl+Shift+F | Cmd+Shift+F |
| 다음 일치 항목 찾기 | **검색 > 다음 찾기** | F3 | F3 |
| 바꾸기 | **검색 > 바꾸기** | Ctrl+R; Ctrl+Shift+R | Cmd+R; Cmd+Shift+R |
| 줄, 형식 또는 파일로 이동 | **검색 > 지정한 줄로 가기** | Ctrl+G; Ctrl+N; Ctrl+Shift+N | Cmd+G; Cmd+N; Cmd+Shift+N |
| 정의로 이동 | **검색 > 정의로 가기** | Ctrl+B | Cmd+B |
| 형식의 정의로 이동 | **형식 정의로 이동** | Ctrl+Shift+B | Cmd+Shift+B |
| 모든 사용 위치 찾기 | **검색 > 참조 찾기** | Alt+F7 | Option+F7 |
| 구현으로 이동 | **검색 > 구현으로 이동** | Ctrl+Alt+B | Cmd+Option+B |
| 파생 기호 찾기 | **검색 > 파생 기호 찾기** | F6 | F6 |
| 기본 기호 찾기 | **검색 > 기본 기호 찾기** | Ctrl+U | Cmd+U |
| 짝이 되는 괄호로 이동 | **검색 > 짝을 이루는 괄호로 가기** | Ctrl+Shift+M | Cmd+Shift+M |
| 뒤로 가기, 앞으로 가기 | **뒤로 가기**, **앞으로 가기** | Ctrl+Alt+Left / Ctrl+Alt+Right | Cmd+Option+Left / Cmd+Option+Right |
| 기호 이름 바꾸기 | **검색 > 이름 바꾸기** | Shift+F6 | Shift+F6 |
| 책갈피 설정 또는 제거 | **검색 > 책갈피 표시/지우기** | F11 | F11 |

### 빌드 및 디버깅 {#rider-building-and-debugging}

| 하려는 일 | 명령 | Windows, Linux | macOS |
|---|---|---|---|
| 솔루션 빌드 | **빌드 > 솔루션 빌드** | Ctrl+F9 | Cmd+F9 |
| 실행 중인 빌드 중지 | **빌드 > 빌드 무르기** | Pause | Pause |
| 실행 또는 멈춘 뒤 계속 | **디버그 > 실행**, **디버그 계속하기** | Shift+F9 / F9 | Shift+F9 / F9 |
| 디버거 없이 실행 | **디버그 > 디버거 없이 실행** | Shift+F10 | Shift+F10 |
| 마지막 빌드 실행 | **디버그 > 마지막 빌드 실행** | Ctrl+Shift+F5 | Cmd+Shift+F5 |
| 프로그램 중지 | **디버그 > 프로세스 종료** | Ctrl+F2 | Cmd+F2 |
| 실행 중인 프로그램에 연결 | **디버그 > 프로세스에 연결** | Ctrl+Alt+F5 | – |
| 프로시저 단위, 한 단계씩, 프로시저 나가기 | **디버그 > 프로시저 단위 실행**, **한 단계씩 코드 실행**, **프로시저 나가기** | F8 / F7 / Shift+F8 | F8 / F7 / Shift+F8 |
| 해당 줄의 호출 하나로 한 단계씩 들어가기 | **특정 호출로 한 단계씩 코드 실행** | Shift+F7 | Shift+F7 |
| 중단점 설정 또는 제거 | **디버그 > 중단점 설정/해제** | Ctrl+F8 | Cmd+F8 |
| 디버깅 중 캐럿이 있는 줄까지 실행(6.0.1부터) | **커서까지 실행** | Alt+F9 | Option+F9 |
| 중단점을 무시하고 캐럿이 있는 줄까지 실행 | **커서까지 강제 실행** | Ctrl+Alt+F9 | Cmd+Option+F9 |
| 프로그램이 멈춘 동안 값 확인 | **간략한 조사식** | Alt+F8; Ctrl+Alt+F8 | Option+F8; Cmd+Option+F8 |
| [C# 또는 F# Interactive](interactive.md)로 코드 보내기 | **편집 > C# Interactive로 보내기**, **F# Interactive로 보내기** | Ctrl+\\ | Cmd+\\ |
| 식 조사 | **디버그 > 조사식 추가** | Ctrl+F7 | Cmd+F7 |

### 창과 패널 {#rider-windows-and-pads}

| 하려는 일 | 명령 | Windows, Linux | macOS |
|---|---|---|---|
| 속성 패널 표시 | **보기 > 속성** | F4 | F4 |
| 프로젝트 패널 표시 | **보기 > 프로젝트** | Alt+1 | Cmd+1 |
| 출력 패널 표시 | **보기 > 출력** | Alt+4 | Cmd+4 |
| 개요 패널 표시 | **보기 > 개요** | Alt+7 | Cmd+7 |
| 오류 목록 표시 | **보기 > 오류 목록** | Alt+6 | Cmd+6 |
| 검색 결과 패널 표시 | **보기 > 도구 > 검색 결과** | Alt+3 | Cmd+3 |
| 책갈피 패널 표시 | **보기 > 도구 > 책갈피** | Shift+F11 | Shift+F11 |
| 단위 테스트 패널 표시 | **보기 > 도구 > 단위 테스트** | Alt+Shift+8 | Cmd+Shift+8 |
| Git 변경 내용 패널 표시 | **보기 > Git 변경 내용** | Alt+0 | Cmd+0 |
| Git Workbench 열기 | **Git Workbench** | Alt+9 | Cmd+9 |
| 디버거 패널 표시: 중단점, 호출 스택, 스레드 | **보기 > 디버그** | Ctrl+Shift+F8 / – / – | Cmd+Shift+F8 / – / – |
| 터미널 표시 | **보기 > 터미널** | Alt+F12 | Option+F12 |
| 다른 터미널 시작 | **보기 > 새 터미널** | `` Ctrl+Shift+` `` | `` Control+Shift+` `` |
| 다음 또는 이전 탭으로 이동 | **창 > 다음 창**, **이전 창** | Alt+Right; Ctrl+Tab / Alt+Left; Ctrl+Shift+Tab | Option+Right; Control+Tab / Option+Left; Control+Shift+Tab |
| 미리 보기 탭 열어 두기 | **창 > 탭 열어 두기** | Ctrl+Alt+Home | Cmd+Option+Home |
| 옵션 열기 | **도구 > 옵션** | Ctrl+Alt+S | Cmd+Option+S |
| 상황 도움말 | **도움말 > 상황 도움말** | F1 | F1 |
| 도움말 항목 | **도움말 > 도움말 항목** | Alt+F1 | Option+F1 |

## macOS {#macos}

표의 macOS 열은 Mac에서 부르는 이름으로 키를 표시합니다. Command가 동작하는 곳에서는 Control도 동작하므로, macOS가 Command 조합을 차지하는 키는 Control로 적었습니다.

- Fn을 누르거나 macOS 키보드 설정에서 **F1, F2 등의 키를 표준 기능 키로 사용**을 켜기 전에는 F 키가 Mac을 제어합니다.
- macOS는 F11로 데스크톱을 표시합니다. 키보드 설정에서 그 키를 바꾸거나 명령에 다른 키를 지정하세요.
- Mac 키보드에는 Pause 키와 Break 키가 없습니다.

## Linux {#linux}

Linux의 키는 Windows와 같습니다. 데스크톱 환경이 OpenDevelop보다 먼저 키를 가져갈 수 있습니다. 예를 들어 Ubuntu에서 Ctrl+Alt+T는 터미널을 열고, Ctrl+Alt+L은 화면을 잠글 수 있으며, Ctrl+Alt+F10은 전달되지 않고, Ctrl+Alt+Left와 Ctrl+Alt+Right는 작업 공간을 전환할 수 있고, Alt+F7, Alt+F8, Alt+F10은 창을 이동하고 크기를 조절하고 최대화합니다. **도구 > 옵션 > 일반 > 키보드**에서 명령에 다른 키를 지정하거나 데스크톱의 키를 바꾸세요.

## Windows {#windows}

AltGr과 문자 키는 항상 해당 문자를 입력합니다. Ctrl+Alt 단축키에는 왼쪽 Alt 키를 사용하세요.
