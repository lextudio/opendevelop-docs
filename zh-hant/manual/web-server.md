---
description: 用自己的位址提供網頁版 OpenDevelop。介紹如何部署到 Cloudflare、其他伺服器必須傳送什麼，以及如何更新。
---

# 把網頁版放到自己的伺服器上

我們發行新版本時，[ide.opendevelop.net](web.md) 會隨之更換。如果想自行決定何時更換，可以用自己的位址提供網頁版。它是一個由現成檔案組成的資料夾，放在 [lextudio/opendevelop-web](https://github.com/lextudio/opendevelop-web) 儲存庫中。所有程式都在訪客的瀏覽器中執行，伺服器不需要 .NET，也不需要資料庫。

## 先選好位址 {#choose-the-address-first}

- 使用專用的主機名稱，例如 `ide.example.com`，檔案放在它的根目錄。使用者執行的程式和 IDE 使用同一個位址，所以不要在這個位址上放其他網站。
- 在別人開始使用之前決定最終的名稱。瀏覽器依位址保存使用者的專案和設定，它們不會轉移到另一個位址。
- 需要 HTTPS，並使用瀏覽器信任的憑證。只有在自己的電腦上用 `http://localhost` 試用時可以不用。

## 部署到 Cloudflare {#deploy-to-cloudflare}

1. 建立這個儲存庫的分支（fork）。
2. 在 `wrangler.jsonc` 中，把 `routes` 改為你的位址；也可以刪除它，使用 Cloudflare 提供的位址。
3. 在 Cloudflare 的主控台中，用你的儲存庫建立一個 Worker：名稱為 `opendevelop-web`，不填建置命令，部署命令為 `npx wrangler deploy`。

以後每次推送都會部署 `site` 資料夾。也可以在裝有 Node.js 22 或更新版本的電腦上部署：

```bash
npm install
npx wrangler login
npm run deploy
```

請關閉會在傳輸途中修改檔案的功能，例如 Rocket Loader 和 Email Address Obfuscation。

## 使用其他伺服器 {#use-another-server}

任何靜態檔案伺服器都可以，只要它傳送 `site` 資料夾時帶上以下標頭。這些標頭寫在 `_headers` 檔案中，Cloudflare 會讀取它，而大多數其他伺服器不會，所以請把它們寫入伺服器的設定。

| 對象 | 標頭 | 原因 |
|---|---|---|
| 所有檔案 | `Cross-Origin-Opener-Policy: same-origin` | 網頁與它的背景工作共用記憶體 |
| 所有檔案 | `Cross-Origin-Embedder-Policy: require-corp` | 同上 |
| `.wasm` 檔案 | `Content-Type: application/wasm` | 瀏覽器可以邊下載邊編譯 |
| `v-...` 資料夾中的 `parts` | `Content-Encoding: zstd` | 這些檔案已經壓縮過，伺服器不能再壓縮一次 |
| `index.html` | `Cache-Control: no-cache` | 瀏覽器每次都會檢查有沒有新版本 |
| `v-...` 資料夾 | `Cache-Control: public, max-age=31536000, immutable` | 其中的檔案不會改變，新版本會使用新資料夾 |

檔案不存在時，必須傳回 404，並且不帶最後一個標頭，否則瀏覽器會一直記住這個結果。

## 檢查 {#check-it}

用 Chrome 或 Edge 開啟你的位址。如果缺少兩個 `Cross-Origin` 標頭，網頁會在開始大量下載之前告訴你。然後開啟範例 `Menu`，按 Ctrl+F5，步驟請見[試試範例](web.md#try-a-sample)。這樣也能檢查 .NET SDK，瀏覽器到這時才會下載它。

## 更新 {#update}

把原儲存庫的新提交合併到你的分支中。使用其他伺服器時，先複製新的 `v-...` 資料夾，最後複製 `index.html`，這樣不會有人開啟網頁卻找不到檔案。舊資料夾請保留一段時間，供仍然開啟的分頁使用。

## 由你負責的事項 {#what-you-are-responsible-for}

伺服器由你營運，記錄檔和隱私權說明也由你負責。本站的[隱私權頁面](../privacy.md#opendevelop-in-the-browser)只針對 ide.opendevelop.net。還原套件時，使用者的瀏覽器還會連線到 nuget.org 或使用者新增的套件來源。

網站全部內容的授權條款在 `licenses` 資料夾中，請保留這個資料夾。

本頁根據儲存庫的 README 和檔案寫成，我自己沒有部署過。
