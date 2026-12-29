<!-- scripts/generate-walkthroughs.mjs가 OpenDevelop에서 생성합니다. 편집하지 말고 IDE의 텍스트를 바꾸세요. -->

# 채팅 설정

Codex, Claude Code, OpenCode를 "채팅" 창에 연결합니다.

IDE의 따라 하기 **채팅 설정** 내용입니다. IDE에서 **도움말 > 따라 하기**를 선택하면 같은 단계가 표시되고, 마친 단계에 표시가 됩니다.

## 1. 명령줄 도구 설치 {#install}

"채팅"은 직접 설치한 도구와 함께 작동합니다. 하나면 충분합니다. 컴퓨터에 Node.js가 있는 상태에서 "터미널" 패널을 열고 원하는 도구의 줄을 실행합니다.

Codex:

```bash
npm install -g @openai/codex
```

Claude Code:

```bash
npm install -g @anthropic-ai/claude-code
```

OpenCode:

```bash
npm install -g opencode-ai
```

## 2. 로그인 {#sign-in}

"터미널" 패널에서 사용할 도구의 줄을 실행하고 질문에 따라 진행합니다:

```bash
codex login
claude auth login
opencode auth login
```

보내는 내용은 해당 도구의 약관에 따라 그 도구의 서비스로 전송됩니다.

## 3. "채팅"에서 도구 선택 {#open}

"채팅" 창을 열고 에이전트 목록에서 도구를 선택합니다. "설치되지 않음"이라고 표시되면 OpenDevelop을 다시 시작해 새 도구를 찾도록 합니다.

IDE의 단추: **채팅 열기**

## 4. 질문하기 {#ask}

솔루션을 열고 "이 프로젝트는 무엇을 하나요?" 같은 질문을 입력한 다음 Ctrl+Enter를 누릅니다. 에이전트가 파일을 바꾸거나 명령을 실행하려면 허가를 요청할 수 있습니다.

## 5. 코드 완성 맡기기 {#complete}

편집기에서 Alt+\\ 키를 눌러 제안을 요청하고 Tab 키로 수락합니다. 이 기능의 에이전트와 모델은 "도구 > 옵션 > 텍스트 편집기 > AI 완성"에서 정합니다.

## 더 읽을거리 {#read-more}

- [Chat and AI code completion](../../../manual/chat.md)
