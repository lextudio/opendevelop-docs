# 發佈程式

程式可以交給別人時，OpenDevelop 能產生他們要安裝的東西：macOS 的磁碟映像檔、Windows 或 Linux 的安裝套件、Android 應用程式，或放到 Web 伺服器上的資料夾。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟著步驟操作，可以使用學習導覽：[發佈 OpenAvalon 應用程式](walkthroughs/publish-program.md)。
<!-- /walkthroughs -->

## 能產生什麼 {#formats}

| 結果 | 用於 | 在哪裡產生 |
|---|---|---|
| 磁碟映像檔（`.dmg`）或應用程式（`.app`，也可以是 `.zip`） | macOS | macOS |
| 安裝套件（`.msix`） | Windows 和 Microsoft Store | Windows |
| 安裝套件（`.deb`） | Debian 和 Ubuntu | Linux 或 macOS |
| 應用程式套件組合（`.aab`）或直接安裝的檔案（`.apk`） | Android 和 Google Play | 任何系統 |
| 用於 Web 伺服器的資料夾 | 瀏覽器 | 任何系統 |

使用 OpenAvalon 的程式、Uno Platform 桌面程式，以及 Android 和瀏覽器專案有這個命令。Windows 和 Linux 的安裝套件需要 `OpenAvalon.Sdk` 12.0.0-preview.236 或更新的版本。

其他有視窗的程式只能產生 macOS 的格式，而且目標框架必須是 `net10.0` 這類不含系統名稱的框架。Microsoft WPF 或 Windows Forms 專案的目標框架類似 `net10.0-windows`，沒有這個命令：請在[終端機](terminal.md)中使用 `dotnet publish`。ASP.NET Core 專案有[**發佈至資料夾...**](web-projects.md#publish)。

## 發佈 {#publish}

1. 在**專案**面板中對專案按右鍵，選擇**發佈…**。
2. **選擇格式：** 選擇要產生的結果。不能在你的電腦上產生的格式顯示為灰色，並說明原因。
3. **應用程式資訊：** 輸入名稱、應用程式 ID（例如 `com.example.notes`）和版本。產生 `.deb` 時，還要以 `Name <name@example.com>` 的形式輸入**維護者**，拿到安裝套件的人都能看到它。這些值儲存在專案檔中。
4. **選項：** 選擇處理器和[簽章](#signing)。這些選擇屬於你，不會變更專案。
5. 選擇**結果資料夾**，然後開始。該資料夾中先前的結果會保留。
6. 最後一頁列出各個步驟，完成的步驟有勾號，並顯示所用的時間。全部完成後，**在資料夾中顯示**會開啟該資料夾。

如果失敗，**輸出**面板會顯示原因。

最後一頁還會顯示所用的命令：它是一條帶有屬性的 `dotnet publish`。複製它，就能在指令碼或 CI 中做同樣的事。命令中沒有密碼。

在 macOS 上，**自訂…**會在專案中建立 `Platforms/macOS/Info.plist` 等檔案，你可以在其中加入更多資訊。之後發佈時都會使用這些檔案。

## 需要簽章嗎？ {#signing}

簽章告訴系統程式是誰製作的。第一次試用時，沒有自己的簽章也可以：

| 用於 | 沒有自己的簽章 | 有簽章 |
|---|---|---|
| macOS | macOS 起初會阻擋下載的程式。使用者可以在**系統設定 > 隱私權與安全性**中允許它 | 經過 Apple 檢查後，可以正常開啟 |
| Windows | Microsoft Store 會接受安裝套件，並自行簽署。在商店之外，Windows 不會安裝它 | 在信任該憑證的電腦上，Windows 會安裝它 |
| Linux | `.deb` 不簽署 | |
| Android | 使用測試金鑰，只能用於試用 | Google Play 會接受 |

金鑰和憑證屬於你，不屬於專案。它們在**工具 > 選項 > 工具**中，每一類有一個頁面。密碼儲存在系統的安全儲存區中。沒有這種儲存區的 Linux 電腦每次都會詢問密碼。

### macOS {#macos}

你需要付費加入 Apple Developer Program，並有一個 App Store Connect 金鑰。在**簽章**旁選擇**加入團隊**，然後依步驟操作。金鑰需要 **Admin** 權限，Apple 只提供一次下載，請把檔案存放在安全的地方。OpenDevelop 把金鑰儲存在 Mac 的鑰匙圈中。這與 [iOS 應用程式](ios-apps.md#sign-the-app)所用的透過 Xcode 登入不是同一回事。

如果 Mac 上還沒有 **Developer ID Application** 憑證，OpenDevelop 會引導你申請。接著它會簽署程式，把程式交給 Apple 檢查，並把檢查結果附到產生的檔案上。

最後一頁上的步驟依序是：簽署、製作磁碟映像檔、傳送給 Apple、等待 Apple 檢查，以及附上檢查結果。簽署時會顯示檔案的進度，例如「60 / 87」。Apple 的檢查通常需要幾分鐘，有時更久。

- 如果 macOS 詢問鑰匙圈的密碼，請選擇**永遠允許**，否則每個檔案都會再問一次。
- 如果程式旁邊（`Contents/MacOS` 中）有名稱帶點的資料夾，macOS 無法簽署該應用程式。OpenDevelop 會在一開始就告訴你。這類資料夾應放在 `Contents/Resources` 中。

對於已經建置好的應用程式，請使用**工具 > 簽署 Mac 應用程式…**。它處理的是複本，不會變更應用程式本身。

### Windows {#windows}

**Windows 簽署**列出你的程式碼簽署憑證。如果金鑰在硬體權杖上，權杖自己的視窗可能會詢問 PIN。

**建立測試憑證…**會產生一個有效期為一年的憑證。OpenDevelop 把它儲存在檔案中，而不是 Windows 的憑證存放區。用它簽署的安裝套件，只能安裝在信任該憑證的電腦上：選擇**儲存憑證…**，把檔案拿到那台電腦上，由你自己設定信任。OpenDevelop 不會替你做這一步。

用於 Microsoft Store 時，選擇**不簽署，用於 Microsoft Store**，並輸入 Partner Center 顯示的**發行者**。

### Android {#android}

**Android 簽署**中是你的金鑰。**新增 Android 金鑰…**可以建立新的金鑰，或使用檔案中現有的金鑰。

::: warning 請備份金鑰
應用程式的每次更新都需要與先前相同的金鑰。如果遺失金鑰或密碼，可能就無法再更新應用程式。請使用**儲存副本…**。
:::

從清單中移除金鑰不會刪除它的檔案。

## 試過什麼 {#what-was-tried}

開發者在 6.0.0 發行之前試過這些：

| 結果 | 試過的內容 |
|---|---|
| `.msix` | 在 Windows x64 上用精靈產生，沒有簽署。其中的程式能啟動；沒有安裝過這個套件 |
| `.deb` | 在 ARM64 的 Ubuntu 26.04 上用精靈產生，並檢查了內容。程式能啟動。沒有試過用 `apt` 安裝 |
| `.app` 和 `.zip` | 在 macOS 上用同樣的命令產生，沒有使用憑證。沒有啟動過程式 |
| `.apk` | 用 OpenDevelop 建立的金鑰簽署，並用 Google 的 `apksigner` 檢查過。沒有安裝過 |
| `.dmg`、`.aab`、用於 Web 伺服器的資料夾 | 沒有試過 |
| Android 和 Windows 金鑰的頁面 | 在 Windows 和 Ubuntu 上新增、儲存和移除過 Android 金鑰 |

在**簽署 Mac 應用程式**中用真實的 Apple 憑證試過一次簽署。憑證可用，但 macOS 拒絕了該應用程式，因為程式旁邊有名稱帶點的資料夾。沒有試過從這個視窗或**發佈…**進行 Apple 的檢查。
