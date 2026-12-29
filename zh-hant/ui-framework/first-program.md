# 你的第一個 OpenAvalon 程式 {#your-first-librewpf-program}

<a id="第一个-librewpf-程序"></a><a id="你的第一個-librewpf-程式"></a>

本頁建立一個小視窗並執行它。步驟在 Windows、macOS 和 Linux 上相同。

你需要 OpenDevelop 6.0.0 或更新版本，以及 .NET 10 或更新版本的 SDK；請見[安裝 OpenDevelop](../manual/installation.md)。套件來自 nuget.org，所以不需要其他設定。這個架構是什麼，請見 [OpenAvalon](openavalon.md)。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟著步驟操作，可以使用學習導覽：[您的第一個 WPF 程式](../manual/walkthroughs/first-wpf-program.md)、[在 WPF 視窗中顯示資料](../manual/walkthroughs/wpf-data-and-styles.md)。
<!-- /walkthroughs -->

## 建立專案 {#create-the-project}

1. 選擇**檔案 > 新增 > 方案**。
2. 在搜尋方塊中輸入 `openavalon`，選取 OpenAvalon 的 C# **WPF Application**。
3. 輸入專案名稱 `HelloWpf` 並選擇位置。
4. 把 **Framework** 選項設為你已安裝的 .NET 版本。
5. 選擇**建立**。

## 改用現有的微軟 WPF 專案 {#switch-to-librewpf}

另一個 **WPF 應用程式**（WPF Application）範本建立的是微軟 WPF 專案，只能在 Windows 上執行。改一行就能切換：在**專案**面板中對專案按右鍵，選擇**編輯專案檔**，把第一行 `<Project Sdk="Microsoft.NET.Sdk">` 改為：

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.227">
```

斜線後面的數字是版本號。[nuget.org](https://www.nuget.org/packages/OpenAvalon.Sdk)（英文）列出較新的版本。更多說明請見[移轉程式](migrating.md)。

## 加入一些文字 {#add-some-text}

開啟 `MainWindow.xaml`，把從 `Title` 開始的最後幾行換成下面這些：

```xml
        Title="MainWindow" Height="200" Width="360">
    <Grid>
        <TextBlock Text="Hello from OpenAvalon" FontSize="24"
                   HorizontalAlignment="Center" VerticalAlignment="Center" />
    </Grid>
</Window>
```

## 建置並執行 {#build-and-run}

1. 選擇**建置 > 建置方案**。第一次建置會下載套件，可能需要幾分鐘。
2. 選取 `MainWindow.xaml` 的**設計**索引標籤。它會顯示帶有這段文字的視窗：

   ![設計檢視顯示帶有文字的視窗](images/first-program.png)

3. 選擇**偵錯 > 執行（不偵錯）**。視窗會開啟。

在第一次建置之前，編輯器可能會把 WPF 型別和其他名稱標示為錯誤。建置會下載套件並產生缺少的程式碼，之後這些標示就會消失。

## 下一步 {#next-steps}

- [移轉你已有的程式](migrating.md)。
- [編輯程式碼](../manual/editor.md)和[偵錯](../manual/debugging.md)的用法與其他專案相同。

我在搭載 Apple 晶片的 macOS 上，用 OpenDevelop 6.0.0 的測試版和 .NET 11，透過 IDE 的自動化功能試過這個範本的專案：可以在設計工具中開啟，也能啟動。專案是用命令列建立的，沒有使用對話方塊。使用 OpenAvalon 12.0.0-preview.227 時，我在 macOS 上只建置過它。在 Windows 上，使用 12.0.0-preview.225 新建的專案可以建置並啟動。沒有試過 Linux。
