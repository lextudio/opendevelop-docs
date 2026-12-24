# 你的第一個 LibreWPF 程式

本頁建立一個小視窗並執行它。步驟在 Windows、macOS 和 Linux 上相同。

你需要 OpenDevelop 6.0.0 和 .NET 10 SDK；請見[安裝 OpenDevelop](../manual/installation.md)。套件來自 nuget.org，所以不需要其他設定。想要較新的修正，請見 [OpenAvalon](openavalon.md)。

::: tip 從 6.0.0 RC8 起
RC8 是下一個候選版本。屆時**檔案 > 新增 > 方案**中還會有範本 **WPF Application (OpenAvalon)**。它建立適用於 Windows、macOS 和 Linux 的專案，不需要像下面那樣修改專案檔。我在 macOS 上試過：新專案可以建置、用 F5 啟動，也能在設計工具中開啟。
:::

## 建立專案 {#create-the-project}

1. 選擇**檔案 > 新增 > 方案**。
2. 在搜尋方塊中輸入 `wpf`，選取 C# 的 **WPF Application**。
3. 輸入專案名稱 `HelloWpf` 並選擇位置。
4. 把 **Framework** 選項設為 .NET 10。LibreWPF 的 `0.1.0-preview.69` 版不支援 .NET 11。
5. 選擇**建立**。

## 切換到 LibreWPF {#switch-to-librewpf}

該範本建立的是使用微軟 WPF 的專案。改一行就能切換。

1. 在**專案**面板中以滑鼠右鍵按一下專案，選擇**編輯專案檔**。
2. 把第一行 `<Project Sdk="Microsoft.NET.Sdk">` 改為：

   ```xml
   <Project Sdk="LibreWPF.Sdk/0.1.0-preview.69">
   ```

3. 儲存檔案。OpenDevelop 會重新載入專案。

斜線後面的數字是版本號。[nuget.org](https://www.nuget.org/packages/LibreWPF.Sdk)（英文）列出較新的版本。專案檔中保留 `net10.0-windows`：它在這裡代表 WPF API，程式仍可在所有系統上執行。

## 加入一些文字 {#add-some-text}

開啟 `MainWindow.xaml`，把從 `Title` 開始的最後幾行換成下面這些：

```xml
        Title="MainWindow" Height="200" Width="360">
    <Grid>
        <TextBlock Text="Hello from LibreWPF" FontSize="24"
                   HorizontalAlignment="Center" VerticalAlignment="Center" />
    </Grid>
</Window>
```

## 建置並執行 {#build-and-run}

1. 選擇**建置 > 建置方案**。第一次建置會下載套件，可能需要幾分鐘。
2. 選取 `MainWindow.xaml` 的**設計**索引標籤。它會顯示視窗：

   ![設計檢視顯示帶有文字的視窗](images/first-program.png)

3. 選擇**偵錯 > 執行（不偵錯）**。視窗會開啟。

在第一次建置之前，編輯器會把 `InitializeComponent` 和 WPF 型別標示為錯誤。建置會下載套件並產生缺少的程式碼，之後這些標示就會消失。

## 下一步 {#next-steps}

- [移轉你已有的程式](migrating.md)。
- [編輯程式碼](../manual/editor.md)和[偵錯](../manual/debugging.md)的用法與其他專案相同。
