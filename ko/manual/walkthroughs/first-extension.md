<!-- scripts/generate-walkthroughs.mjs가 OpenDevelop에서 생성합니다. 편집하지 말고 IDE의 텍스트를 바꾸세요. -->

# 간단한 추가 기능 만들기

OpenDevelop의 "도구" 메뉴에 나만의 명령을 추가합니다.

IDE의 따라 하기 **간단한 추가 기능 만들기** 내용입니다. IDE에서 **도움말 > 따라 하기**를 선택하면 같은 단계가 표시되고, 마친 단계에 표시가 됩니다. 웹 버전에는 없습니다.

## 1. 추가 기능 프로젝트 만들기 {#create}

"OpenDevelop Extension"을 선택하고 이름을 입력한 다음 솔루션을 만듭니다.

IDE의 단추: **새 솔루션**

## 2. 명령 살펴보기 {#look}

"프로젝트" 패널에서 HelloCommand.cs를 엽니다. \[Contribution\]은 이 클래스가 IDE에 무언가를 추가한다는 것을 빌드에 알려 줍니다. CommandConfiguration에는 명령의 이름과 메뉴가 있습니다. ExecuteCommandAsync는 사용자가 명령을 선택하면 실행됩니다.

## 3. 메시지 바꾸기 {#change}

ExecuteCommandAsync에서 "Hello from"을 원하는 텍스트로 바꿉니다.

## 4. 추가 기능 사용해 보기 {#run}

F5 키를 누릅니다. 추가 기능이 설치되고 별도의 설정을 사용하는 두 번째 OpenDevelop이 시작됩니다. 그 "도구" 메뉴에서 만든 명령을 선택합니다.

IDE의 단추: **디버깅 시작**

## 5. 추가 기능 디버깅 {#breakpoint}

"string document"로 시작하는 줄 왼쪽 여백을 클릭해 중단점을 설정하고 두 번째 OpenDevelop에서 명령을 다시 선택합니다. 첫 번째 OpenDevelop에 멈춘 위치가 표시됩니다.

## 6. 다음 단계 {#more}

가이드에서는 도구 창, 옵션, 편집기 기능, 여러 언어의 텍스트를 추가하는 방법과 추가 기능을 게시하는 방법을 설명합니다.

[가이드 열기](../../../extensibility/getting-started.md)
