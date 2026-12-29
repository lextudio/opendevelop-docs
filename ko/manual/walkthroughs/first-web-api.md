<!-- scripts/generate-walkthroughs.mjs가 OpenDevelop에서 생성합니다. 편집하지 말고 IDE의 텍스트를 바꾸세요. -->

# 웹 API 만들기

다른 프로그램의 요청에 JSON으로 응답하고 요청을 디버그합니다.

IDE의 따라 하기 **웹 API 만들기** 내용입니다. IDE에서 **도움말 > 따라 하기**를 선택하면 같은 단계가 표시되고, 마친 단계에 표시가 됩니다. 웹 버전에는 없습니다.

## 1. 웹 API 프로젝트 만들기 {#create}

"ASP.NET Core 웹 API"(ASP.NET Core Web API)를 선택하고 이름을 입력한 다음 솔루션을 만듭니다.

IDE의 단추: **새 솔루션**

## 2. 주소 추가하기 {#write}

"프로젝트" 패널에서 Program.cs를 열고 app.Run 위에 이 줄을 추가합니다:

```csharp
app.MapGet("/hello/{name}", (string name) => new { Greeting = $"Hello, {name}!", Time = DateTime.Now });
```

중괄호 안의 부분은 주소에서 가져오고, 반환하는 값은 JSON이 됩니다.

## 3. 사용해 보기 {#run}

F5 키를 누릅니다. "터미널" 패널에 `http://localhost:5241` 같은 서버 주소가 표시됩니다. 끝에 /hello/Ada를 붙여 브라우저에서 엽니다. 응답에는 인사말과 시간이 있습니다.

IDE의 단추: **디버깅 시작**

## 4. 요청 디버그하기 {#breakpoint}

Shift+F5 키로 프로그램을 중지합니다. 추가한 줄에서 new를 클릭하고 F9 키를 눌러 중단점을 설정한 다음 F5 키를 누릅니다. 브라우저에서 주소를 다시 불러오면 프로그램이 멈추고 "지역 변수" 패널에 이름이 표시됩니다. F5 키를 누르면 응답이 전송됩니다.

## 5. 다른 사람에게 API 설명하기 {#openapi}

프로그램이 실행되는 동안 브라우저에서 /openapi/v1.json을 엽니다. 이 문서에는 모든 주소와 매개 변수가 나열되어 있으며 다른 도구에서도 읽을 수 있습니다. .http로 끝나는 파일에는 샘플 요청이 있습니다.

그런 다음 이 단계를 완료로 표시하세요.

## 더 읽을거리 {#read-more}

- [Web projects](../../../manual/web-projects.md)
