---
description: 在 OpenDevelop 中建立、建置並執行第一個 C# 主控台應用程式，以及開啟你現有的專案。
---

# 第一個專案

本頁建立一個主控台應用程式，建置並執行它。

本頁針對安裝在電腦上的版本。[網頁版](web.md)能執行的專案類型較少，[步驟也不同](web.md#make-a-project)。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟著步驟操作，可以使用學習導覽：[開啟已有的專案](walkthroughs/open-existing-project.md)、[學習 C#](walkthroughs/learn-csharp.md)、[您的第一個主控台程式](walkthroughs/first-console-program.md)、[學習 Visual Basic](walkthroughs/learn-visual-basic.md)。
<!-- /walkthroughs -->

## 建立專案 {#create-the-project}

1. 選擇**檔案 > 新增 > 方案**。「新專案」視窗會開啟。範本清單可能需要一點時間才會填滿。
2. 在搜尋方塊中輸入 `console`，選取**主控台應用程式**（Console App），然後選擇**下一步**。範本來自 .NET SDK，所以你用 `dotnet new install` 安裝的範本也會列在清單中。
3. 輸入專案名稱 `HelloWorld` 並選擇位置。除非你修改，否則方案會使用相同的名稱。
4. 保持**建立方案的目錄**為選取狀態，然後選擇**建立**。

OpenDevelop 會建立方案檔 `HelloWorld.slnx` 和專案資料夾，並開啟方案。**專案**窗格顯示其內容，`Program.cs` 會在編輯器中開啟。如果沒有開啟，請在窗格中按兩下它；這一步我還沒有在正式版中試過。

![「專案」窗格中的新方案，以及編輯器中的 Program.cs](images/first-project.png)

範本可能有自己的選項，例如目標框架。它們在視窗第二步、名稱旁邊。[專案類型與語言](templates.md)說明這兩個步驟。

## 建置與執行 {#build-and-run}

1. 選擇**建置 > 建置方案**，或按 Ctrl+Shift+B（macOS 上為 Cmd+Shift+B）。**輸出**窗格顯示建置的過程。如果在程式碼中發現錯誤，**錯誤清單**窗格會列出它們；按兩下即可跳到該處。
2. 選擇**偵錯 > 執行（不偵錯）**，或按 Ctrl+F5（macOS 上為 Alt+F5）。程式就會啟動。
3. 改按 F5 可在偵錯工具中執行。[偵錯](debugging.md)說明在那裡可以做什麼。

## 開啟你現有的專案 {#open-a-project-you-already-have}

選擇**檔案 > 開啟 > 專案/方案**，然後選取方案檔或專案檔。專案必須是 [SDK 樣式](projects.md#sdk-style)，舊專案請先轉換。

如果這個資料夾是 OpenDevelop 第一次遇到的，它會先詢問你是否信任。建置專案、開啟設計工具或執行分析器都可能執行該資料夾中的程式碼，所以只有在知道它的來源時才選擇**信任此資料夾**。否則請選擇**受限模式**：你可以閱讀和編輯檔案（只有基本上色），但不能建置、執行、偵錯或測試。

**工具 > 工作區信任**顯示你信任的資料夾，並讓你信任目前開啟的資料夾或撤銷信任。

在 OpenDevelop 中建立的方案是受信任的：我建立了一個主控台專案並立即建置。

## 在方案中新增內容 {#add-to-the-solution}

- 新檔案或資料夾：在**專案**窗格中對專案按右鍵，使用它的**新增**功能表。
- 另一個專案：對方案按右鍵，選擇**新增**。
- NuGet 套件：選擇**專案 > 管理套件**。

如果方案中有多個可執行的專案，請在**專案**窗格中選取要啟動的那一個，然後選擇**專案 > 設為啟動專案**。
