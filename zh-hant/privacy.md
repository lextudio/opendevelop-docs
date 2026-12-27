# 隱私權

本頁是關於網站 [opendevelop.net](https://opendevelop.net)，由 LeXtudio Inc. 營運。它與你安裝的 OpenDevelop 程式無關。最後更新於 2026 年 12 月 26 日。

## Google Analytics，僅在你同意時使用 {#google-analytics-only-if-you-accept}

我們想知道哪些頁面有人閱讀，以便改進它們。本站為此透過 Google 代碼管理工具使用 Google Analytics，但只有在你選擇**允許**之後才會使用。在此之前，以及如果你選擇**拒絕**，你的瀏覽器不會為本站聯繫 Google，本站也不設定任何 Cookie。

如果你同意：

- Google 會收到你開啟的頁面、捲動的深度、你點選的連結和下載項目，以及你的瀏覽器和裝置類型、大致位置和 IP 位址。
- 你的瀏覽器會儲存 `_ga` 和 `_ga_4NTTFFSEWG` 這兩個 Cookie，最長兩年。它們用來把同一瀏覽器的多次造訪關聯在一起。
- Google 可能在美國和其他國家/地區處理這些資料。請見 [Google 如何使用這些資料](https://policies.google.com/technologies/partner-sites)（英文）。

我們看到的是統計資料，而不是你的名字。

## 變更你的選擇 {#change-your-choice}

你隨時可以變更選擇：<CookieSettings />。如果你原本同意，後來選擇**拒絕**，本站會停止 Google Analytics 並刪除它的 Cookie。

你的瀏覽器用本機儲存空間記住這個選擇。它不會傳送給我們。如果你在瀏覽器中刪除本站的資料，本站會再次詢問。

## Cloudflare {#cloudflare}

本站由 Cloudflare 傳送。和所有網頁伺服器一樣，它會收到你的 IP 位址和你要求的頁面位址。請見 [Cloudflare 的隱私權政策](https://www.cloudflare.com/privacypolicy/)（英文）。

## 網頁版 OpenDevelop {#opendevelop-in-the-browser}

網頁版在你的瀏覽器中執行，位址是 [ide.opendevelop.net](https://ide.opendevelop.net/)。IDE 在你的瀏覽器中工作，不會把你的程式碼傳給我們。只有當你透過 Git 使用 GitHub 時，複製和推送的內容才會經過我們的伺服器。這一節只針對這個位址。如果你使用的是[別人伺服器上](manual/web-server.md)的網頁版，請向其營運者了解。

- 你的檔案、設定和還原的套件都留在這個瀏覽器中，存放在它為該位址保留的儲存空間裡。如果你開啟電腦上的資料夾，OpenDevelop 會在瀏覽器徵得你同意後，讀取和修改其中的檔案。
- 文件有尚未儲存的變更時，瀏覽器會在同一儲存空間中保留一份文字副本，以及開啟的方案和檔案的名稱、游標的位置。儲存或關閉文件後，副本就會刪除。當機後無法復原的文字會一直保留，直到你刪除它。
- 網頁由 Cloudflare 傳送，和本站一樣。
- 複製、提取或推送時，你的瀏覽器把 Git 的要求傳給 ide.opendevelop.net，那裡有一個在 Cloudflare 上執行的小程式，把要求轉送給 GitHub。這是因為 GitHub 不直接回應其他網站的網頁。儲存庫的名稱、內容和你的登入資訊都會經過這個程式，程式本身沒有儲存或記錄它們的程式碼。不過，它在 Cloudflare 上執行，Cloudflare 可能保留要求的記錄檔，其中有你的 IP 位址和儲存庫的名稱，請見 [Cloudflare 的隱私權政策](https://www.cloudflare.com/privacypolicy/)（英文）。你可以閱讀[它的程式碼](https://github.com/lextudio/opendevelop-web/blob/master/server.js)。
- 登入在 GitHub 自己的網頁上進行，使用名為 **OpenDevelop Web** 的 GitHub App，所以我們不會得到你的密碼。GitHub 會給網頁一個最長八小時有效的金鑰。它只在網頁的記憶體中，關閉或重新載入網頁後就沒有了。你隨時可以在 GitHub 的設定中撤銷授權。請見 [GitHub 的隱私權聲明](https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement)（英文）。
- 登入後，你的瀏覽器會直接從 GitHub 取得你的名字、圖片和儲存庫清單。
- 不使用 Git 時不需要登入，也不會發生上面這些事。
- 還原或搜尋套件時，你的瀏覽器會連線到 nuget.org，以及你新增的其他套件來源。它們會收到你的 IP 位址和套件名稱。關於 nuget.org，請見 [Microsoft 隱私權聲明](https://go.microsoft.com/fwlink/?LinkId=521839)。
- 你執行的程式可能會自行連線到其他伺服器。
- 網頁版沒有使用 Google Analytics。如果你在 opendevelop.net 上同意使用它，你的瀏覽器也會把那兩個 Cookie 傳送給 ide.opendevelop.net，但我們在那裡不使用它們。

要刪除全部內容，請在瀏覽器中刪除 ide.opendevelop.net 的資料。你電腦資料夾裡的檔案會保留。

## 有疑問 {#questions}

請在 [lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues) 開立 issue。Issue 是公開的，所以請不要在裡面寫入個人資料。
