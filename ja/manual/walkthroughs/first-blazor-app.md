<!-- scripts/generate-walkthroughs.mjs が OpenDevelop から生成します。編集せず、IDE のテキストを変更してください。 -->

# Blazor で Web アプリを作る

ユーザーの操作に反応するページを、JavaScript なしで C# で作ります。

これは IDE のチュートリアル**Blazor で Web アプリを作る**です。IDE で**ヘルプ > チュートリアル**を選択すると、同じ手順が表示され、終えたものに印が付きます。Web 版にはこのチュートリアルはありません。

## 1. Blazor アプリを作成する {#create}

「Blazor Web アプリ」(Blazor Web App)を選び、名前を入力してソリューションを作成します。

IDE のボタン: **新しいソリューション**

## 2. サンプル ページを見る {#run}

F5 キーを押します。アプリがブラウザーで開きます。Counter ページのボタンは、Components/Pages/Counter.razor にある C# メソッドを実行します。

IDE のボタン: **デバッグの開始**

## 3. ページを追加する {#page}

Shift+F5 キーでプログラムを停止します。Components/Pages フォルダーに Greeting.razor という空のファイルを作成し、次の行を書きます:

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

@bind は、テキスト ボックスと変数を双方向に結び付けます。

## 4. ページへのリンクを追加する {#link}

Components/Layout/NavMenu.razor を開き、\</nav> の上に次の行を追加します:

```xml
<div class="nav-item px-3">
    <NavLink class="nav-link" href="greeting">Greeting</NavLink>
</div>
```

F5 キーを押し、Greeting を選んで名前を入力します。キーを押すたびに下のテキストが変わります。

その後、このステップを完了にしてください。

## 5. ブレークポイントで停止する {#breakpoint}

Counter.razor で、currentCount++ のある行の左の余白をクリックしてブレークポイントを設定します。F5 キーを押し、Counter ページのボタンをクリックすると、プログラムがこの行で停止します。F5 キーで続行します。

## 関連項目 {#read-more}

- [Web projects](../../../manual/web-projects.md)
