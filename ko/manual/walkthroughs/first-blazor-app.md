<!-- scripts/generate-walkthroughs.mjs가 OpenDevelop에서 생성합니다. 편집하지 말고 IDE의 텍스트를 바꾸세요. -->

# Blazor로 웹앱 만들기

JavaScript 없이 C#으로 사용자에게 반응하는 페이지를 만듭니다.

IDE의 따라 하기 **Blazor로 웹앱 만들기** 내용입니다. IDE에서 **도움말 > 따라 하기**를 선택하면 같은 단계가 표시되고, 마친 단계에 표시가 됩니다. 웹 버전에는 없습니다.

## 1. Blazor 앱 만들기 {#create}

"Blazor 웹앱"(Blazor Web App)을 선택하고 이름을 입력한 다음 솔루션을 만듭니다.

IDE의 단추: **새 솔루션**

## 2. 샘플 페이지 살펴보기 {#run}

F5 키를 누릅니다. 앱이 브라우저에서 열립니다. Counter 페이지의 단추는 Components/Pages/Counter.razor에 있는 C# 메서드를 실행합니다.

IDE의 단추: **디버깅 시작**

## 3. 페이지 추가하기 {#page}

Shift+F5 키로 프로그램을 중지합니다. Components/Pages 폴더에 Greeting.razor라는 빈 파일을 만들고 다음 줄을 씁니다:

```razor
@page "/greeting"
@rendermode InteractiveServer

<h1>Greeting</h1>

<input @bind="name" @bind:event="oninput" />
<p>Hello, @name!</p>

@code {
    string name = "world";
}
```

@bind는 텍스트 상자와 변수를 양방향으로 연결합니다.

## 4. 페이지 링크 추가하기 {#link}

Components/Layout/NavMenu.razor를 열고 \</nav> 위에 다음 줄을 추가합니다:

```xml
<div class="nav-item px-3">
    <NavLink class="nav-link" href="greeting">Greeting</NavLink>
</div>
```

F5 키를 누르고 Greeting을 선택한 다음 이름을 입력합니다. 키를 누를 때마다 아래 텍스트가 바뀝니다.

그런 다음 이 단계를 완료로 표시하세요.

## 5. 중단점에서 멈추기 {#breakpoint}

Counter.razor에서 currentCount++가 있는 줄 왼쪽 여백을 클릭해 중단점을 설정합니다. F5 키를 누르고 Counter 페이지의 단추를 클릭하면 프로그램이 이 줄에서 멈춥니다. F5 키를 누르면 계속됩니다.

## 더 읽을거리 {#read-more}

- [Web projects](../../../manual/web-projects.md)
