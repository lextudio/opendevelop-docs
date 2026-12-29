# OpenDevelop 為什麼詢問你是否信任資料夾

當你從一個 OpenDevelop 沒見過的資料夾開啟方案時，它會詢問你是否信任該資料夾。本頁說明原因。如何回答請見[第一個專案](first-project.md#open-a-project-you-already-have)。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟著步驟操作，可以使用學習導覽：[開啟已有的專案](walkthroughs/open-existing-project.md)。
<!-- /walkthroughs -->

## 開啟專案可能會執行它的程式碼 {#opening-a-project-can-run-its-code}

方案不只是文字。IDE 對它做的若干工作，會執行方案附帶的程式碼：

| 工作 | 為什麼會執行資料夾中的程式碼 |
|---|---|
| 還原和建置 | MSBuild 會執行專案檔指定的目標和工作 |
| 程式碼分析 | Roslyn 分析器和原始碼產生器會載入到 IDE 中 |
| 執行、偵錯和測試 | 會啟動程式及其測試 |
| 設計工具 | 設計檢視會載入專案的組件，並執行其控制項的建構函式 |
| 語言服務 | 程式碼完成和錯誤提示需要參考，因而會啟動語言主控端 |
| 終端機 | 會在該資料夾中啟動 Shell |

因此，來源不明的資料夾只要其中任何一項開始執行，就能在你的電腦上做任何事。

## 受限模式 {#restricted-mode}

如果你不信任該資料夾，OpenDevelop 會以受限模式開啟方案。上述工作一律不執行：你可以閱讀和編輯檔案，只有文法提供的著色，不會建置或啟動任何東西。終端機會在狀態列中說明這一點。**還原套件**和**執行（不偵錯）**也會檢查信任。

信任決定涵蓋該資料夾及其下的所有內容。OpenDevelop 不讓你信任整個磁碟機或你的使用者資料夾，因為那樣涵蓋的範圍太大了。
