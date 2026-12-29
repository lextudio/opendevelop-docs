# 一個方案中的多個專案

真正的程式往往不只一個專案：一個應用程式，加上它使用的類別庫。本頁就建立這樣的組合並執行它。**專案**窗格的其他命令請見[專案與方案](projects.md)。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟著步驟操作，可以使用學習導覽：[使用多個專案](walkthroughs/several-projects.md)。
<!-- /walkthroughs -->

## 從應用程式開始 {#start-with-the-app}

依照[第一個專案](first-project.md)建立名為 `App` 的**主控台應用程式**（Console App）。它的方案是 `App.slnx`。

## 新增類別庫 {#add-a-class-library}

在**專案**窗格中對方案按右鍵，選擇**新增 > 新增專案...** 以新增第二個專案，例如名為 `Lib` 的**類別庫**。**新增 > 現有專案...** 則加入磁碟上已有的專案。本頁的類別庫是在 IDE 外建立後加入 `App.slnx` 的；沒有執行**新增專案**這一步。

為類別庫加入一個類別：

```csharp
namespace Lib;

public static class Greeter
{
    public static string Hello(string name) => $"Hello, {name}!";
}
```

類別庫的目標 .NET 版本必須與應用程式相同或更舊。如果它以較新的版本為目標，建置會停止並出現 `NU1201: Project Lib is not compatible with net10.0`。請把類別庫專案檔中的 `TargetFramework` 改成應用程式的版本。安裝了 .NET 10 執行階段時，主控台應用程式範本提供 .NET 10，而類別庫範本可能提供 .NET 11，所以請檢查一下。

## 新增參考 {#add-the-reference}

1. 對專案 `App` 按右鍵並選擇**新增參考**，或選取它後選擇**專案 > 新增參考**。
2. 在 **新增參考 - App** 視窗中，**專案**索引標籤列出方案中的其他專案。勾選 `Lib` 的核取方塊。
3. 選擇**新增**。

`App.csproj` 現在多了一行 `<ProjectReference Include="../Lib/Lib.csproj" />`。**瀏覽**索引標籤則是從磁碟加入組件。如果方案中沒有其他專案，**專案**索引標籤會如此說明。

## 使用並執行 {#use-it-and-run}

把 `Program.cs` 的程式碼換成：

```csharp
Console.WriteLine(Lib.Greeter.Hello("OpenDevelop"));
```

選擇**建置 > 建置方案**。因為 `App` 參考 `Lib`，建置會先建置 `Lib`，再建置 `App`。用**偵錯 > 執行**（不偵錯）執行 `App`。程式會印出 `Hello, OpenDevelop!`。

## 哪個專案會啟動 {#which-project-starts}

執行和偵錯會啟動啟動專案，這裡是 `App`。類別庫無法啟動。要變更啟動專案，或一次啟動多個程式，請見[啟動專案](projects.md#the-startup-project)。
