<!-- 由 scripts/generate-walkthroughs.mjs 從 OpenDevelop 產生。請勿編輯，請在 IDE 中修改文字。 -->

# 用 Blazor 撰寫 Web 應用程式

用 C# 撰寫一個能回應使用者操作的頁面，不需要 JavaScript。

這是 IDE 中的學習導覽**用 Blazor 撰寫 Web 應用程式**。在 IDE 中選擇**說明 > 學習導覽**，可以看到同樣的步驟，並標出已經完成的部分。網頁版中沒有這個導覽。

## 1. 建立 Blazor 應用程式 {#create}

選擇「Blazor Web 應用程式」（Blazor Web App），輸入名稱並建立方案。

IDE 中的按鈕：**新增方案**

## 2. 查看範例頁面 {#run}

按 F5，應用程式會在瀏覽器中開啟。Counter 頁面上的按鈕會執行 Components/Pages/Counter.razor 中的 C# 方法。

IDE 中的按鈕：**開始偵錯**

## 3. 新增頁面 {#page}

按 Shift+F5 停止程式。在 Components/Pages 資料夾中建立一個名為 Greeting.razor 的空檔案，寫入下面這些行：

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

@bind 把文字方塊和變數雙向連接起來。

## 4. 新增指向它的連結 {#link}

開啟 Components/Layout/NavMenu.razor，在 \</nav> 上方加入下面這些行：

```xml
<div class="nav-item px-3">
    <NavLink class="nav-link" href="greeting">Greeting</NavLink>
</div>
```

按 F5，選擇 Greeting 並輸入一個名字。下面的文字會隨著每次按鍵改變。

然後將此步驟標示為已完成。

## 5. 在中斷點停下 {#breakpoint}

在 Counter.razor 中，按一下 currentCount++ 那一行左側的邊界設定中斷點。按 F5，再按一下 Counter 頁面上的按鈕：程式會停在這一行。F5 繼續執行。

## 更多內容 {#read-more}

- [Web 專案](../web-projects.md)
