<!-- scripts/generate-walkthroughs.mjs가 OpenDevelop에서 생성합니다. 편집하지 말고 IDE의 텍스트를 바꾸세요. -->

# TypeScript 프로그램 작성하기

Node.js용 프로그램을 만들고 실행하고 디버그합니다. Node.js가 설치되어 있어야 합니다.

IDE의 따라 하기 **TypeScript 프로그램 작성하기** 내용입니다. IDE에서 **도움말 > 따라 하기**를 선택하면 같은 단계가 표시되고, 마친 단계에 표시가 됩니다. 웹 버전에는 없습니다.

## 1. 프로그램 만들기 {#create}

"파일 > 새로 만들기 > 솔루션"을 선택합니다. 창에서 "Node Project"를 선택하고 언어를 TypeScript로 설정한 다음 이름을 입력하고 솔루션을 만듭니다.

## 2. 프로그램 작성 {#write}

src 폴더에서 index.ts를 열고 내용을 다음 줄로 바꿉니다:

```typescript
const words = ["pear", "apple", "fig"];

function longest(list: string[]): string {
    return list.reduce((a, b) => (b.length > a.length ? b : a));
}

console.log(longest(words));
```

이름 완성과 오류 표시는 TypeScript 언어 서버가 제공하며, 한 번만 설치하면 됩니다. 파일을 저장하고 "터미널" 패널을 열어 다음 줄을 실행한 다음 OpenDevelop을 다시 시작하세요.

```bash
npm install -g @typescript/native-preview
```

서버가 없으면 편집기는 텍스트에 색만 입힙니다. 이 경우 다음 단계는 건너뛰세요.

## 3. 컴파일러로 실수 찾기 {#type}

words 목록에 숫자 7을 추가합니다. 이 함수는 텍스트만 받으므로 편집기는 words를 longest에 전달하는 곳에 오류를 표시합니다. 숫자를 다시 제거합니다.

그런 다음 이 단계를 완료로 표시하세요.

## 4. 프로그램 실행하기 {#run}

F5 키를 누릅니다. 첫 빌드에서는 npm으로 TypeScript 컴파일러를 다운로드하므로 시간이 더 걸립니다. 프로그램이 apple을 출력합니다.

## 5. 중단점에서 멈추기 {#breakpoint}

return이 있는 줄 왼쪽 여백을 클릭해 중단점을 설정하고 F5 키를 누릅니다. 프로그램이 그곳에서 멈추고 "지역 변수" 패널(보기 > 디버그 > 지역 변수)에 list가 표시됩니다. F5 키를 누르면 계속됩니다.

## 더 읽을거리 {#read-more}

- [프로젝트와 솔루션](../projects.md#node-projects)
- [디버깅](../debugging.md)
