# 文字範本（T4）

T4 範本是副檔名為 `.tt` 的檔案，用來產生另一個檔案：類別、常數清單或文字檔。**Text Templating** 增益集在 OpenDevelop 中執行這類範本。用**工具 > 處理 T4 範本...** 執行方案中的所有範本。

以下步驟是在 macOS（Apple 晶片）上，以 OpenDevelop 6.0 RC1 中的主控台應用程式專案實際操作過的。關於錯誤的那一節在 6.0 RC2 中又試了一次。我沒有試過 5.9.8。

## 設定範本 {#set-up-a-template}

這個指令只執行專案項目中指定了產生器的範本。Visual Studio 會把這項設定寫進專案檔，我也照著寫：

```xml
<ItemGroup>
  <None Update="Hello.tt">
    <Generator>TextTemplatingFileGenerator</Generator>
    <LastGenOutput>Hello.txt</LastGenOutput>
  </None>
</ItemGroup>
```

少了 `Generator` 元素，指令什麼也不做，也不會告訴你。產生器有兩種：`TextTemplatingFileGenerator` 會執行範本，`TextTemplatingFilePreprocessor` 會寫出一個類別（見下文）。

我沒有試過用**新增 > 新檔案**視窗建立 `.tt` 檔案時，它是否會加入產生器。測試中，`.tt` 和 `.ttinclude` 檔案沒有列在**專案**面板裡，所以請用**檔案 > 開啟**開啟它們。

## 執行範本 {#run-a-template}

範本 `Hello.tt` 的內容是：

```
<#@ template language="C#" #>
<#@ output extension=".txt" #>
<# for (int i = 1; i <= 3; i++) { #>
Line <#= i #>
<# } #>
```

我先建置一次專案，然後選擇**工具 > 處理 T4 範本...**。範本旁邊出現了 `Hello.txt`，內容是 `Line 1`、`Line 2` 和 `Line 3` 三行。OpenDevelop 寫到主控台的記錄中沒有錯誤。輸出檔開頭帶有位元組順序標記。

測試時的觀察：

- 輸出檔的副檔名取自 `output` 指示詞。沒有這個指示詞的範本寫出了 `.cs` 檔案，也就是 C# 專案的程式碼副檔名。
- 範本寫出 `.cs` 檔案時，OpenDevelop 把它以 `Compile` 項目加入專案檔，`DependentUpon` 指向範本，`AutoGen` 設為 `True`，檔案也顯示在**專案**面板中。
- 用 `<#@ include file="Common.ttinclude" #>` 讀入了一個 `.ttinclude` 檔案，其中的類別功能區塊（`<#+ ... #>`）可以運作：include 檔案中的一個值出現在輸出裡。
- 範本本文中的 `$(ProjectName)` 文字原樣寫出。依照程式原始碼，`$(ProjectDir)` 這類專案和方案預留位置會在指示詞的路徑中被取代；我只試了本文文字的情況。

## 儲存範本 {#saving-a-template}

我開啟 `Hello.tt`，把 `v1` 改成 `v2` 後儲存。我沒有再執行指令，`Hello.txt` 就已經是 `v2` 了。

## 產生執行階段使用的類別 {#generate-a-class-that-runs-at-run-time}

使用產生器 `TextTemplatingFilePreprocessor` 時，輸出的不是文字，而是一個 C# 類別。對範本 `Pre.tt`，它寫出 `Pre.cs`，命名空間是 `T4Demo`，類別是 `Pre`，有 `TransformText()` 方法和基底類別 `PreBase`。我沒有編譯呼叫它的程式。

## 範本中的錯誤 {#errors-in-a-template}

有語法錯誤的範本（第 2 行的 `<# int x = ; #>`）不會寫出任何輸出檔。在 6.0 RC2 中，儲存範本會在**錯誤清單**中加入一筆項目：「Invalid expression term ';'」，檔案是 `Broken.tt`，第 2 行第 10 欄。**輸出**面板的**自訂工具**類別有同樣的訊息，前面是一行「Custom tool 'TextTemplatingFileGenerator' failed for」和範本的路徑。

錯誤在被包含的檔案中（`<#@ include file="Common.ttinclude" #>`）時，項目指向 `Common.ttinclude` 和該檔案中的行號。修正錯誤並再次儲存範本後，項目消失，輸出檔也寫出來了。

在 6.0 RC1 中，IDE 不顯示這些錯誤，訊息只出現在 OpenDevelop 寫到主控台的文字裡。

## 沒有試過的部分 {#not-tried}

- Windows 和 Linux。
- 用**新增 > 新檔案**視窗建立 `.tt` 檔案，以及**專案**面板中範本的右鍵指令。
- Visual Basic 中的範本，以及 `assembly` 和 `parameter` 指示詞。
- 主控台應用程式以外的專案中的範本。
