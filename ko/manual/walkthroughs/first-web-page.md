<!-- scripts/generate-walkthroughs.mjs가 OpenDevelop에서 생성합니다. 편집하지 말고 IDE의 텍스트를 바꾸세요. -->

# 첫 번째 웹 페이지

작은 웹 서버를 작성하고 그 페이지를 브라우저에서 엽니다.

IDE의 따라 하기 **첫 번째 웹 페이지** 내용입니다. IDE에서 **도움말 > 따라 하기**를 선택하면 같은 단계가 표시되고, 마친 단계에 표시가 됩니다. 웹 버전에는 없습니다.

## 1. 웹 프로젝트 만들기 {#create}

"ASP.NET Core Empty"를 선택하고 이름을 입력한 다음 솔루션을 만듭니다.

IDE의 단추: **새 솔루션**

## 2. 페이지 작성하기 {#write}

"프로젝트" 패널에서 Program.cs를 엽니다. app.MapGet이 있는 줄을 다음 줄로 바꿉니다:

```csharp
app.MapGet("/", () => Results.Content("<h1>Hello!</h1>", "text/html; charset=utf-8"));
```

## 3. 프로그램 실행하기 {#run}

F5 키를 누릅니다. 웹 서버가 시작되고 페이지가 브라우저에서 열립니다.

IDE의 단추: **디버깅 시작**

## 4. 두 번째 주소 추가하기 {#address}

Shift+F5 키로 프로그램을 중지하고 app.Run 위에 이 줄을 추가합니다:

```csharp
app.MapGet("/time", () => DateTime.Now.ToString());
```

F5 키를 다시 누르고 브라우저의 주소 끝에 /time을 붙입니다. 페이지를 불러올 때마다 새 시간이 표시됩니다. 그런 다음 이 단계를 완료로 표시하세요.

## 더 읽을거리 {#read-more}

- [Web projects](../../../manual/web-projects.md)
