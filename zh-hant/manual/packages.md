# NuGet 套件

NuGet 套件是你加入專案的程式庫。OpenDevelop 在**管理套件**視窗中新增、更新和移除套件，並把結果寫入專案檔。

以下步驟是在 macOS 上，以一個 Windows Forms 專案和套件來源 nuget.org 實際操作過的。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟著步驟操作，可以使用學習導覽：[使用 NuGet 套件](walkthroughs/use-a-package.md)。
<!-- /walkthroughs -->

## 新增套件 {#add-a-package}

1. 在**專案**面板中選取專案。
2. 選擇**專案 > 管理套件...**。視窗開啟時顯示**可用**索引標籤和熱門套件清單。
3. 在搜尋方塊中輸入名稱後按 Enter，或從清單中選一個套件。右側窗格顯示所選套件的詳細資料，例如作者、版本、授權和相依性。
4. 按套件那一列上的**新增**。

![開在「可用」索引標籤上的管理套件視窗](images/manage-packages.png)

OpenDevelop 會在專案檔中加入一行，例如：

```xml
<PackageReference Include="Newtonsoft.Json" Version="13.0.4" />
```

下次建置時會還原套件。**專案 > 還原套件**只下載專案參考的套件，不建置。在那之前，**已安裝**索引標籤會顯示該套件「Not restored yet」。

**還原套件**使用你在**工具 > 選項 > 一般 > .NET SDK** 中選擇的 SDK。它不會在[受限模式](workspace-trust.md)下執行。這兩點我在 macOS 上用開發版試過。

## 移除或更新套件 {#remove-or-update-a-package}

**已安裝**索引標籤列出專案的套件。按某一列上的**移除**即可拿掉套件，專案檔中對應的那一行也會刪除。**更新**索引標籤列出有新版本的套件。測試時它是空的，所以沒有試過更新。

視窗還有其他索引標籤：**Recent**、**Dependencies**、**Consolidate** 和 **Central packages**。這些沒有試過。

## 套件來源 {#package-sources}

搜尋方塊上方的下拉式清單決定要搜尋哪裡。清單內容就是**工具 > 選項 > 套件管理 > 套件來源**中的項目。勾選**包含發行前版本**可以看到預覽版本；這一點沒有試過。

## 簽章檢查 {#signatures}

安裝套件之前，NuGet 會檢查它的簽章。如果套件沒有問題，但檢查在你的電腦上失敗，可以在 macOS 和 Linux 上關閉檢查：在**工具 > 選項 > 套件管理 > 一般**中勾選**不檢查 NuGet 套件的簽章**。關閉後，就無法發現偽造或遭竄改的套件，所以沒有必要時請不要關閉。在 Windows 上，NuGet 一律會檢查。這個選項我沒有試過。

## 套件管理主控台 {#the-package-manager-console}

**檢視 > 套件管理主控台**會在**終端機**面板中開啟一個索引標籤，名稱是「Package Manager Console」加上專案名稱。它能開啟並顯示空白的提示字元。它接受哪些指令沒有試過。
