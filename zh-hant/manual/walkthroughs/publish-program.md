<!-- 由 scripts/generate-walkthroughs.mjs 從 OpenDevelop 產生。請勿編輯，請在 IDE 中修改文字。 -->

# 發佈 OpenAvalon 應用程式

將程式做成他人可以安裝的套件。

這是 IDE 中的學習導覽**發佈 OpenAvalon 應用程式**。在 IDE 中選擇**說明 > 學習導覽**，可以看到同樣的步驟，並標出已經完成的部分。網頁版中沒有這個導覽。

## 1. 開啟或建立程式 {#create}

開啟您的 OpenAvalon 專案，或選擇「檔案 > 新增 > 方案」，再選擇「OpenAvalon WPF Application」。

## 2. 確認能正常執行 {#run}

按 F5 試用程式，然後關閉它。

## 3. 啟動精靈 {#wizard}

在「專案」面板中選取專案並按這個按鈕，或在專案上按右鍵並選擇「發佈」。選擇要提供給他人的形式：.msix 套件在 Windows 上製作，.app 或 .dmg 在 macOS 上製作，.deb 套件在 Linux 和 macOS 上製作。

IDE 中的按鈕：**發佈**

## 4. 描述應用程式 {#about}

輸入名稱、應用程式 ID 和版本。ID 在所有版本中保持不變，例如 com.example.myapp。這些值會儲存在專案檔中。如果是 Linux 套件，還要輸入維護者。

## 5. 決定是否簽署 {#sign}

經過簽署的套件安裝時不會出現警告。為此，Windows 需要憑證，macOS 需要 Apple 的 Developer ID。試用精靈時可以先不簽署。

## 6. 取得套件 {#result}

最後一頁會建置套件。「在資料夾中顯示」可找到該檔案。該頁面也會顯示命令，您可以用在自己的指令碼中。

## 7. 在另一台電腦上試用 {#try}

在沒有 .NET SDK 的電腦上安裝這個套件。再次發佈之前，請提高版本號碼。

## 更多內容 {#read-more}

- [發佈程式](../publishing.md)
