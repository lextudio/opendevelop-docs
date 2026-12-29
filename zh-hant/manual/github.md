# GitHub

OpenDevelop 可以列出你在 GitHub 上的儲存庫，並複製和開啟其中一個。本頁介紹桌面版。[網頁版](web.md#git)的登入方式不同。

使用 OpenDevelop 不需要 GitHub 帳號，它也不會主動要求你登入。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟著步驟操作，可以使用學習導覽：[使用 GitHub](walkthroughs/use-github.md)。
<!-- /walkthroughs -->

## 登入後增加什麼 {#what-a-sign-in-adds}

| 要做什麼 | 不登入 | 已登入 |
|---|---|---|
| 建立、編輯、建置和偵錯專案 | 可以 | 可以 |
| 複製公開儲存庫 | 可以 | 可以 |
| 檢視和搜尋自己的儲存庫 | 不可以 | 可以 |
| 複製私人儲存庫 | Git 本身能登入時可用 | 可以 |
| 將變更推送到 GitHub | Git 本身能登入時可用 | Git 本身能登入時可用 |

登入只用於儲存庫清單和複製。之後拉取或推送時，`git` 使用它自己的登入資訊，和在終端機中一樣。

## 複製並開啟儲存庫 {#clone-and-open-a-repository}

你的電腦上需要有 `git`。

1. 選擇**檔案 > 開啟 GitHub 儲存庫**，或使用起始頁上的按鈕。
2. 選取你的一個儲存庫。用**搜尋儲存庫**和擁有者清單可以縮小範圍。要開啟其他儲存庫，請在**儲存庫**中輸入 `擁有者/名稱`，或它在 github.com 上的位址。
3. 如果需要，選擇其他**分支**或**資料夾**。
4. 選擇**複製**。

**取消**會停止正在進行的複製，並刪除它新建的資料夾。

OpenDevelop 也會取得子模組，然後開啟方案；如果沒有方案，就開啟專案或 `README.md`。如果資料夾中已經有這個儲存庫，按鈕會變成**開啟**。

對於第一次開啟的資料夾，OpenDevelop 可能會先問你是否[信任](workspace-trust.md)它。

## 登入 {#sign-in}

1. 選擇功能表列最右邊的**登入**。一個表格會說明登入後增加的功能。
2. 在那裡選擇**登入**。OpenDevelop 會顯示一個代碼。
3. 選擇**複製代碼並開啟 GitHub**。瀏覽器會開啟。
4. 在 GitHub 上輸入代碼，並允許 **OpenDevelop Desktop** 這個應用程式。它只能讀取你的儲存庫。網頁版使用另一個應用程式。

之後，你的圖片和名字會取代**登入**。只輸入 OpenDevelop 顯示給你的代碼，不要輸入別人傳給你的代碼。

OpenDevelop 不會得到你的密碼。它把登入資訊儲存在系統存放機密的地方，所以重新啟動後仍然保持登入：

| 系統 | 儲存位置 |
|---|---|
| Windows | 認證管理員 |
| macOS | 鑰匙圈 |
| Linux | 桌面環境的金鑰圈，透過 `secret-tool` 程式存取。沒有這個程式時，關閉 OpenDevelop 後需要重新登入 |

## 看不到私人儲存庫時 {#if-a-private-repository-is-missing}

OpenDevelop 只能看到你授權這個應用程式存取的私人儲存庫：

1. 按一下功能表列中你的名字，選擇**管理儲存庫存取權**。
2. 在 GitHub 上選擇帳號或組織，再選擇儲存庫。組織可能需要先核准。
3. 回到**開啟 GitHub 儲存庫**，選擇**重新整理**。

## 登出 {#sign-out}

按一下你的名字，選擇**登出**。這會從你的電腦上刪除登入資訊。如果還要撤銷授權，請在 [GitHub 的設定](https://github.com/settings/apps/authorizations)中移除 **OpenDevelop Desktop**。

本頁根據原始碼寫成。還沒有人在桌面版中用真實帳號登入過，其他步驟我也還沒有試過。
