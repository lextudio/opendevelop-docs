# 一起翻譯多個檔案

翻譯專案把所有帶有文字的檔案放進同一個工作區。一種語言的全部文字顯示在一個清單裡，並註明各自來自哪個檔案，所有地方使用同一套術語。OpenDevelop 自己就是用它翻譯的。只編輯一個檔案時，請見[翻譯 .resx 檔案](translator.md)。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟著步驟操作，可以使用學習導覽：[翻譯一個程式](walkthroughs/translate-a-program.md)。
<!-- /walkthroughs -->

## 翻譯 OpenDevelop {#translate-opendevelop}

1. 取得原始程式碼：複製 `https://github.com/lextudio/OpenDevelop`。
2. 選擇**檔案 > 開啟 > 專案/方案**，開啟其中的 `translations/OpenDevelop.transproj`。不需要建置 OpenDevelop。
3. 索引標籤會列出各種語言和檔案，以及各自的完成程度。如果沒有自動開啟，就在**專案**面板中以滑鼠右鍵按一下該專案，選擇**翻譯**。
4. 在你的語言旁邊選擇**開啟**。
5. 核對清單上方帶有人像圖示的方塊中的姓名。登入 GitHub 時取自 GitHub 帳戶，否則取自 Git 設定，也可以改成別的名字。它會隨你翻譯或校閱的內容寫入翻譯檔案，所有人都看得到。
6. 選取一段文字，在清單下方的兩個大方塊中閱讀原文和譯文，譯文不對就改正。然後按 Ctrl+Enter 或選擇**已校閱，下一個**：這會標記為已校閱並移至下一個。想留給別人處理，就按 Ctrl+Shift+Enter 或選擇**略過**。
7. 用**檔案 > 全部儲存**儲存。這會寫入該語言的翻譯檔案，例如 `translations/xliff/fr.xlf`。
8. 用 Git 提交這個檔案；如果變更了術語，再加上 `translations/OpenDevelop.tbx`，然後建立提取要求。

OpenDevelop 讀取的檔案在建置時由翻譯檔案產生，因此不需要變更其他檔案。英文原文在 `StringResources.resx` 和各增益集的 `string-resources.json` 中。

不必完成整種語言，只校閱幾段文字的提取要求也有幫助。再次開啟專案時，翻譯工具會回到上次的語言、篩選和文字。

### 如果你不用 Git {#if-you-do-not-use-git}

*還沒有試過：在 IDE 中開啟解壓縮後的專案。用這種方式建置是成功的。*

我們推薦使用 Git 和提取要求：這樣能準確看到你改了什麼，你的名字也會留在歷史記錄裡。如果你不用 Git，也可以把檔案傳給我們：

1. 第 1 步改為下載[原始程式碼的 ZIP 檔案](https://github.com/lextudio/OpenDevelop/archive/refs/heads/master.zip)並解壓縮。
2. 完成第 2 到第 7 步。
3. 把你的語言的翻譯檔案壓縮成 ZIP 檔案。GitHub 不接受直接上傳 `.xlf` 檔案。
4. 在[你的語言對應的 issue](https://github.com/lextudio/OpenDevelop/issues?q=is%3Aissue+label%3Afeature%3Alocalization+%22Translation+feedback%22) 中留言，附上這個 ZIP 檔案，並寫明你是哪一天下載原始程式碼的。我們會替你合併變更。

下載原始程式碼後請盡早把檔案傳來。間隔越久，期間變動的文字就越多。

## 找到要處理的內容 {#find-what-to-work-on}

- **從這裡開始**只顯示使用者最常看到的文字，例如主功能表和起始頁，適合第一輪。
- **隱藏已校閱**會略去已經完成的文字，可以與其他篩選一起使用。
- 第一個方塊只顯示一部分文字，例如沒有譯文的或有問題的。
- 第一個方塊中的**未校閱**只顯示還沒有人檢查過的譯文。
- 第二個方塊只顯示一個檔案的文字。
- **參照語言**在原文旁邊顯示另一種語言。

## 判斷譯文是否合適 {#see-whether-a-translation-fits}

短文字往往有幾種譯法。清單下方的內容可以幫助你判斷：

- **出現位置**列出這段文字在程式中的位置，最多三處。
- 功能表中的文字會顯示在它所在的功能表裡，周圍的項目也顯示譯文。同一功能表中重複的便捷鍵會標出。按一下項目可以移至它的文字。
- 關聯圖顯示相關的文字：原文相同或相似、包含同一術語，或屬於同一區域。將滑鼠指向卡片可以檢視關聯原因，按一下就移至那一段。工具列中的箭頭可以返回。**顯示為關聯圖**按鈕在關聯圖和清單之間切換。

對某段文字沒有內容可顯示的部分會自動隱藏。工具列中的**所選項目的詳細資料**按鈕可以隱藏或顯示整個部分。

有些文字帶有便捷鍵（例如 `&Open`）或預留位置（例如 `{0}`）。將滑鼠停在原文或譯文的方塊上，可以看到該如何處理。

## 查看譯文由誰翻譯、由誰檢查 {#see-who-translated-a-text-and-who-checked-it}

**狀態**欄顯示每段文字進行到了哪一步，也就是還要做什麼：

| 狀態 | 要做什麼 |
|---|---|
| **未翻譯** | 寫出譯文。 |
| **待確認** | 對照原文並修正譯文，例如原文已經變更。 |
| **待校閱** | 閱讀譯文，必要時修正。 |
| **部分校閱** | 同上。這段文字來自一個提取要求，而校閱者只檢查了其中一部分。 |
| **已校閱** | 無需操作。譯文修改後需要重新校閱。 |

前四種狀態處理完後，按 Ctrl+Enter。按一下欄標題**狀態**可以排序，需要處理的文字排在前面。

將滑鼠停在狀態上，會以小流程圖顯示這些步驟。圖中標出目前的一步，並在有紀錄時寫明譯者和校閱者，以及下一步要做什麼。

選擇工具列中的**顯示所有欄**，會分欄顯示翻譯檔案中的紀錄。其中兩欄說明一段譯文有多可靠：

| 欄 | 含義 |
|---|---|
| **來源** | 譯文由誰完成：人的姓名，或 AI 工具的名稱。**未知**表示沒有紀錄能說明是誰翻譯的。型號不明的 AI 工具也會註明是 AI。 |
| **校閱** | 是否有人檢查過：**未校閱**、**部分校閱**或**已校閱**，並附校閱者的姓名。 |

AI 翻譯的內容一律會註明。在有人讀過並標記之前，它一般都是**待校閱**。

例外情況：有些文字顯示**已校閱**，但沒有校閱者姓名。它們與微軟對同一選項、命令或屬性的譯文相同，選取這段文字後，它的說明中有對應的連結。

原文變更後，譯文需要重新檢查。

## 使用翻譯檔案 {#work-with-the-translation-files}

譯者為每種語言編輯一個檔案，例如專案資料夾中的 `xliff/fr.xlf`。它包含程式所有檔案的文字，還記錄那些檔案無法保存的資訊：來源、校閱和說明。程式不讀取它，而是讀取自己的 `.resx` 和 `string-resources.json` 檔案，這些檔案由翻譯檔案寫出。

在 OpenDevelop 自己的專案中，它們由建置產生，儲存庫裡只有翻譯檔案。如果你為 OpenDevelop 新增了英文文字，請在**專案**面板中以滑鼠右鍵按一下該專案，選擇**更新翻譯檔案**，並把變更過的 `.xlf` 檔案一起提交。

翻譯檔案採用標準格式 XLIFF 2.1，因此能讀取 XLIFF 2.1 的翻譯工具也可以編輯它們。這樣改過的文字來源為**未知**，並且在有人於翻譯工具中標記之前算作**未校閱**。

## 使用相同的術語 {#use-the-same-terms}

術語在右側。每個術語有一個慣用譯法，還可以有其他允許的譯法、詞形，以及禁用的譯法。

- 選擇一段文字，可以看到其中的術語。
- 選擇一個術語，再選擇篩選按鈕，可以看到所有用到它的文字。清單還會顯示其中有多少沒有遵循這個術語。
- 變更術語的慣用譯法後，翻譯工具會列出仍使用舊譯法的文字，並在旁邊顯示新文字。取消勾選不想改的，再選擇**取代選取的項目**。
- 對於有詞尾變化的語言，例如俄文或芬蘭文，把單字中不變的部分填為詞形。

術語儲存在 TBX 檔案中，這是其他翻譯工具也能讀取的標準格式。匯入按鈕可以從另一個 TBX 檔案中取得你的文字用到的術語。

## 為自己的應用程式建立專案 {#make-a-project-for-your-own-app}

選擇**檔案 > 新增 > 方案**，再選擇 **Translation Project**。`.transproj` 檔案寫明要翻譯哪些檔案：

```xml
<ItemGroup>
  <TranslationSource Include="**/*.resx" Exclude="**/bin/**;**/obj/**" />
</ItemGroup>
```

這裡寫的是原文檔案。譯文檔案（例如 `Text.resx` 對應的 `Text.fr.resx`）依名稱尋找，缺少的檔案會在寫入第一段譯文時建立。`<Languages>` 列出語言，例如 `de;fr`；留空時使用檔案已有的語言。

`<XliffFolder>` 指定翻譯檔案所在的資料夾。新建立的專案已經包含它；較舊的專案需要在 `<PropertyGroup>` 中加入這一行：

```xml
<XliffFolder>xliff</XliffFolder>
```

沒有這一行，專案就沒有翻譯檔案，翻譯工具也不會顯示譯文由誰翻譯、由誰檢查。

### 讓兩種檔案保持一致 {#keep-both-kinds-of-files-the-same}

在用範本建立的專案中，翻譯檔案和程式的檔案都要放進儲存庫。在翻譯工具中儲存一種語言時，兩者都會寫入。需要手動操作時，在**專案**面板中以滑鼠右鍵按一下該專案：

- **更新翻譯檔案**：取得程式檔案中新增、變更和刪除的文字，例如在提取新的提交之後使用。
- **寫入程式檔案**：根據翻譯檔案寫出程式的檔案，例如在用其他工具編輯 `.xlf` 檔案之後使用。

如果同一段譯文在兩處都有變更，會保留程式檔案中的文字，並需要重新檢查；另一段在這段文字的說明中。

### 只保留翻譯檔案 {#keep-only-the-translation-files}

使用 [LeXtudio.Translation.Sdk](https://www.nuget.org/packages/LeXtudio.Translation.Sdk) 套件時，其他語言的 `.resx` 檔案由建置產生，與 OpenDevelop 自己的專案一樣，儲存庫裡只需要 `.xlf` 檔案。這個套件目前是預覽版。**Translation Project** 範本沒有使用它，需要手動修改專案：

1. 如果程式已經有譯文，先選擇**更新翻譯檔案**，讓 `.xlf` 檔案包含全部譯文。提交 `.xlf` 檔案，然後刪除其他語言的舊檔案，例如 `Texts.fr.resx`。如果保留它們，每種語言就會出現兩次，程式的建置會因錯誤 MSB3577 而停止。
2. 在 `.transproj` 檔案的第一行寫明 SDK 及其版本，並列出語言。下面的範例位於 `translations` 資料夾，與程式的 `App` 資料夾並列：

   ```xml
   <Project Sdk="LeXtudio.Translation.Sdk/0.1.0-preview.12.1">
     <PropertyGroup>
       <Languages>de;fr</Languages>
       <TranslationRoot>..</TranslationRoot>
     </PropertyGroup>
     <ItemGroup>
       <TranslationSource Include="../App/Resources/*.resx" />
     </ItemGroup>
   </Project>
   ```

   `<TranslationRoot>` 是一個資料夾，所有原文檔案都在它下面。
3. 在程式的專案檔中加入這個目標。`Link` 中的資料夾就是原文 `.resx` 檔案所在的資料夾：

   ```xml
   <Target Name="AddTranslations" BeforeTargets="AssignTargetPaths">
     <MSBuild Projects="../translations/App.transproj" RemoveProperties="TargetFramework;RuntimeIdentifier;OutputPath">
       <Output TaskParameter="TargetOutputs" ItemName="Translation" />
     </MSBuild>
     <ItemGroup>
       <EmbeddedResource Include="@(Translation)" Link="Resources\%(Filename)%(Extension)" />
     </ItemGroup>
   </Target>
   ```

4. 建置程式，確認它能顯示譯文。建置會把其他語言的檔案寫到翻譯專案資料夾的 `obj/culture` 下面。

OpenDevelop 內建這個 SDK。`dotnet build` 從 nuget.org 取得它，並且需要 .NET 10 或更新版本。

### 使用另一個專案的術語 {#use-the-terms-of-another-project}

擴充功能應當與它所擴充的程式用詞一致。使用這個 SDK 時，擴充功能的翻譯專案可以參考程式的翻譯專案：

```xml
<ItemGroup>
  <ProjectReference Include="../../App/translations/App.transproj" />
</ItemGroup>
```

- 所參考專案的術語在這裡同樣有效，但只能在那個專案中修改。
- 一個術語只屬於一個專案。如果兩邊的清單中有同一個詞，建置會以錯誤 LXTR005 停止，並指出是哪個詞。請從自己的清單中刪除它。
- 不寫 `<Languages>` 時，專案使用所參考專案的語言。
- 所參考專案的文字仍留在那個專案中，不在這裡建置，也不計入數量。

這需要 0.1.0-preview.12.1 或更新版本的 SDK。
