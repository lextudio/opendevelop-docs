# 채팅과 AI 코드 완성

채팅 창은 OpenDevelop의 일부입니다. AI 모델은 포함되어 있지 않습니다. 직접 설치하고 로그인하는 Codex, Claude Code, OpenCode 명령줄 도구와 함께 작동합니다. 추가 기능 [Copilot CLI for Chat](#github-copilot)은 GitHub Copilot을 추가합니다. 여러분이 보내는 내용과 그 주변의 코드는 사용하는 도구의 서비스로, 해당 약관에 따라 전송됩니다.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
IDE에서 단계를 따라가려면 따라 하기를 사용하세요: [채팅 설정](walkthroughs/set-up-chat.md).
<!-- /walkthroughs -->

## 채팅 {#chat}

**보기 > 채팅**으로 엽니다. 모델을 선택할 수 있고, 모델에 있으면 추론 강도와 빠른 모드도 선택할 수 있습니다. 에이전트가 작업하는 동안 다른 메시지를 보낼 수 있습니다. 응답의 방향을 조정하거나, 대기열에서 기다리거나, 응답을 중지하고 바로 보낼 수 있습니다.

에이전트는 IDE가 아는 것을 읽을 수 있습니다. 저장하지 않은 변경이 있는 열린 문서, **오류 목록**, 솔루션, 일시 중지된 프로그램의 호출 스택과 변수, 마지막 테스트 결과입니다. 이 방법으로는 빌드나 테스트 실행을 시작할 수 없습니다. 에이전트가 읽는 내용은 메시지처럼 도구의 서비스로 전송됩니다.

**도구 > 옵션 > 도구 > MCP 서버**에서 에이전트에게 자신의 MCP 서버를 한 번에 모두에게 제공할 수도 있습니다. 열린 솔루션 폴더의 `.mcp.json` 파일은 [폴더를 신뢰](workspace-trust.md)하면 그 서버를 추가합니다. 이는 시험해 보지 않았습니다.

## GitHub Copilot {#github-copilot}

[별도 추가 기능](extra-addins.md)의 추가 기능 **Copilot CLI for Chat**은 채팅 창의 에이전트에 GitHub Copilot CLI를 추가합니다. `npm install -g @github/copilot` 명령으로 Copilot CLI 1.0 이상을 설치하고 `copilot login`으로 로그인하세요. OpenDevelop이 찾지 못하면 변수 `OD_COPILOT_BIN`에 전체 경로를 설정하세요. 개발자들은 Ubuntu의 OpenDevelop 6.0.2에 이 추가 기능을 설치했고, 에이전트 목록에서 설치되지 않음으로 표시된 Copilot CLI를 확인했습니다. 대화는 시도하지 않았습니다.

## AI 코드 완성 {#ai-code-completion}

채팅에서 선택한 에이전트는 캐럿 위치에 코드를 제안할 수 있습니다. **Alt+\\**를 눌러 제안을 요청하고 **Tab**으로 수락합니다. 입력하는 동안의 제안은 기본적으로 꺼져 있습니다. 완성에 다른 에이전트나 모델을 사용하려면 **도구 > 옵션 > 텍스트 편집기 > AI 완성**을 엽니다.

## 시험한 내용 {#what-was-tried}

Apple Silicon의 macOS에서 6.0.0 테스트 버전으로 IDE 자동화를 통해 시험했습니다. **보기 > 채팅**이 있으며, C# 파일의 편집기는 채팅의 완성 소스를 제공합니다. 메시지를 보내거나 제안을 요청하지는 않았으므로, 이 페이지의 나머지 내용은 모두 릴리스 정보에서 가져왔습니다. Windows와 Linux는 시험하지 않았습니다.
