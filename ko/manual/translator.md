# .resx 파일 번역

번역 편집기는 앱의 번역을 편집합니다. 원문 텍스트 파일 `Text.resx` 옆의 `Text.fr.resx` 같은 문화권 파일을 엽니다. 파일의 **번역 편집기** 탭을 선택하세요. gettext `.po` 파일도 편집합니다.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Translate a program](walkthroughs/translate-a-program.md).
<!-- /walkthroughs -->

## 표시 내용 {#what-it-shows}

각 행은 원문, 번역, 상태가 있는 텍스트 하나입니다. 번역이 없는 텍스트는 **번역 안 됨**입니다.

번역 편집기는 번역도 검사합니다. 사라진 `{0}` 같은 깨진 자리 표시자, 용어집의 단어, 서로 다른 번역입니다. 검토 상태를 유지하고, 미리 본 뒤 텍스트를 바꾸고, 참고용으로 원문 옆에 다른 언어를 보여 주며, [채팅](chat.md)에서 선택한 에이전트로 누락된 항목을 번역할 수 있습니다. 번역하면 텍스트가 해당 에이전트의 서비스로 전송됩니다. 배포하기 전에 기계 번역을 읽으세요.

## 시험한 내용 {#what-was-tried}

Apple Silicon의 macOS에서 6.0.0 테스트 버전으로 IDE 자동화를 통해 시험했습니다. 두 텍스트 중 하나가 번역된 프랑스어 파일은 그렇게 집계되었고, 사라진 `{0}`은 보고되었으며, 번역 편집기는 누락된 텍스트의 번역을 계획했습니다. 번역은 실행하지 않았습니다. 용어집, 검토, 바꾸기, 참조 기능과 Windows, Linux는 시험하지 않았습니다.
