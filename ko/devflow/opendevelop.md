# OpenDevelop 자동화

OpenDevelop은 DevFlow 에이전트를 호스트합니다. 스크립트에서 IDE를 시작하고, 프로젝트를 열고, 빌드하고, 결과를 읽을 수 있습니다. OpenDevelop의 문서는 이 방법으로 스크린샷을 찍고, 설명서에 나오는 모든 메뉴 명령과 바로 가기 키가 실제로 있는지 확인합니다. 스크립트는 [문서 리포지토리](https://github.com/lextudio/opendevelop-docs)의 `tests` 폴더에 있습니다.

## 스크립트용으로 IDE 시작하기 {#start-the-ide-for-a-script}

다음 설정으로 프로그램을 시작합니다.

| 설정 | 이유 |
|---|---|
| 환경 변수 `DEVFLOW_AGENT_PORT=<port>` | 에이전트의 포트입니다. 기본값은 9299입니다. |
| 환경 변수 `OD_TEST_MODE=1` | 시작 화면과 첫 실행 질문을 건너뜁니다. |
| 인수 `-configdir:<folder>` | 설정용 새 폴더입니다. 자신의 설정을 읽지도 바꾸지도 않습니다. |
| 인수 `-addindir:<folder>` | 폴더에서 추가 기능을 하나 더 로드합니다. 선택 사항입니다. |

비어 있는 포트를 고르고, 에이전트가 `GET /api/v1/agent/status`에 응답할 때까지 기다린 다음 몇 초 더 기다리세요. 시작 중에 요청을 보내면 IDE가 멈출 수 있습니다.

## IDE의 작업 {#actions-of-the-ide}

IDE는 500개가 넘는 사용자 지정 작업을 제공합니다. `GET /api/v1/invoke/actions`로 목록을 볼 수 있습니다. 이름은 `od.`로 시작합니다. 이 페이지들에서 사용한 작업 중 일부는 다음과 같습니다.

| 작업 | 하는 일 |
|---|---|
| `od.new-solution-dialog`, `od.new-solution-dialog.create` | 새 프로젝트 창을 열고, 내용을 채워 제출합니다. |
| `od.open-solution`, `od.open-file` | 솔루션과 파일을 엽니다. |
| `od.build-solution` | 빌드하고 오류를 반환합니다. |
| `od.run-project`, `od.run-output` | 시작 프로젝트를 실행하고 콘솔 출력을 읽습니다. |
| `od.debug.set-breakpoint`, `od.debug.start`, `od.debug.locals` | 디버그합니다. |
| `od.menu.describe-path` | `/SharpDevelop/Workbench/MainMenu/Build` 같은 AddIn 트리 경로 아래의 메뉴 항목을 나열합니다. |
| `od.unit-test.tree`, `od.unit-test.run` | 단위 테스트 패널. |
| `od.forms-designer.*`, `od.wpf-designer.*` | 시각적 디자이너를 조작합니다. |

작업은 본문이 `{"args":[...]}`인 `POST /api/v1/invoke/actions/<name>`으로 호출합니다. 응답에서 `success`와 `returnValue`를 확인하세요. 아무 말이 없다고 해서 성공한 것은 아닙니다.

IDE의 창과 컨트롤 트리는 `GET /api/v1/ui/tree`에 있습니다. 경계는 창의 콘텐츠를 기준으로 합니다. 메뉴와 다른 팝업은 `PopupRoot` 형식의 별도 노드입니다. `GET /api/v1/ui/screenshot?id=<id>`는 id로 지정한 창의 사진을 찍습니다. macOS에서는 프로그램 자체의 창만 보이며, 화면이 잠겨 있으면 빈 사진이 됩니다.

## IDE의 리스 {#the-lease-in-the-ide}

IDE도 다른 에이전트와 마찬가지로 리스를 요구합니다. 보유한 리스 없이 변경 요청을 보내면, 아무도 리스를 보유하지 않아도 "Another DevFlow session is driving this app"이라는 응답을 받습니다. [HTTP API](http-api.md#lease)를 참조하세요. IDE는 `OD_TEST_MODE=1`로 시작할 때만 검사를 끕니다. 문서 스크립트가 이 방식을 사용하므로 리스를 요청하지 않습니다. 이 변수가 없으면 먼저 리스를 요청하세요.
