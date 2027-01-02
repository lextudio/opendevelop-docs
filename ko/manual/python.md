# Python

Python 추가 기능은 Python 파일과 프로젝트에 자동 완성, 검사, 실행, 디버깅, 테스트 기능을 추가합니다.

> **새 기능이며 미리 보기입니다.** 이 추가 기능은 [opendevelop-addins](https://github.com/lextudio/opendevelop-addins)의 릴리스 `v6.0.2`에 포함되어 있으며 OpenDevelop 6.0.0 이상에서 작동합니다. [별도 추가 기능](extra-addins.md)의 설명대로 **추가 기능 관리자**에서 설치하세요.

## 필요한 항목 {#what-you-need}

추가 기능에는 Python이나 관련 도구가 포함되어 있지 않습니다. 직접 설치하세요.

- **Python.**
- **ty**: 자동 완성, 형식 검사, 탐색에 사용합니다. `uv tool install ty`. 없으면 Python 파일은 색만 표시되고 **오류 목록**에 ty가 필요하다고 표시됩니다.
- **Ruff**: lint 수정과 서식 지정에 사용합니다. 없으면 ty만 작동하며 Ruff가 없다는 안내는 나오지 않습니다.
- **debugpy**: 디버깅에 사용하며, 프로그램을 실행하는 Python에 설치합니다. `python -m pip install debugpy`.
- **pytest**: 테스트에 사용합니다.

OpenDevelop은 파일 옆이나 상위에 있는 가상 환경(`.venv` 또는 `venv`)을 사용하고, 없으면 `PATH`의 `python3`을 사용합니다. 다른 것은 **도구 > 옵션 > Python**에서 선택하세요.

## 파일 실행 및 디버그 {#run-and-debug-a-file}

`.py` 파일을 열고 **디버그 > Run Python File**을 선택하면 터미널에서 실행되고, **디버그 > Debug Python File**을 선택하면 중단점, 단계별 실행, **호출 스택**, **지역 변수**, **조사식**으로 디버그할 수 있습니다. 둘 다 편집기의 오른쪽 클릭 메뉴에도 있습니다.

**디버그 > Attach to debugpy...**는 `python -m debugpy --listen 5678 app.py`로 시작한 프로그램에 연결합니다.

**도구 > 옵션 > Python** 페이지에는 인터프리터, 프로그램 인수, **Just My Code**, 출력 위치, 프로젝트를 열 때 패키지를 설치할지 여부가 있습니다.

## 프로젝트 {#projects}

새 프로젝트 창에는 **Python Application** 템플릿이 있습니다. `main.py`가 있는 `.pyproj` 프로젝트를 만듭니다. **F5**는 디버그하고 **Ctrl+F5**는 실행합니다. **프로젝트** 메뉴에서 **Create Python Environment**는 가상 환경을 만들고, **Select Python Interpreter**는 프로젝트의 인터프리터를 선택합니다.

## 테스트 {#tests}

**단위 테스트** 패널에는 Python 프로젝트와 pytest 또는 Python 프로젝트 파일이 있는 폴더의 pytest 테스트가 나열됩니다. [단위 테스트](unit-testing.md)를 참조하세요.

## 시험한 내용 {#what-was-tried}

개발자들은 Ubuntu(ARM64)의 OpenDevelop 6.0.2에서 추가 기능 관리자로 이 추가 기능을 설치했습니다. `.py` 파일이 색이 표시된 상태로 열렸고, ty가 없을 때 **오류 목록**에서 설치를 요청했습니다. 이 릴리스에서는 자동 완성, 디버깅, 테스트, `.pyproj` 템플릿을 시험하지 않았습니다. 저는 이 추가 기능을 시험하지 않았습니다.
