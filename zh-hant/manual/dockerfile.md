# Dockerfile 醒目提示與程式碼完成

這項功能尚未發行。它屬於 [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) 存放庫中的 Container Manager 增益集，需要 OpenDevelop 6.0.0 RC4 或更新版本。撰寫本文時，該增益集尚未發行。

OpenDevelop 只靠這個增益集就能為 Dockerfile 上色。程式碼完成、停留提示、問題、格式化和大綱需要語言伺服器，OpenDevelop 不會安裝它。你不需要 Docker。

## 哪些檔案 {#which-files}

此增益集接受以下名稱，不分大小寫：

- `Dockerfile` 和 `Dockerfile.*`
- `Containerfile` 和 `Containerfile.*`
- `*.dockerfile` 和 `*.containerfile`

副檔名屬於其他語言的檔案仍歸該語言。`Dockerfile.cs` 是 C# 檔案。

## 語言伺服器提供什麼 {#what-the-language-server-gives-you}

有了語言伺服器，Dockerfile 具備以下功能：

- 問題：顯示在**錯誤清單**中並加上波浪底線。文字修正後就會消失。
- 程式碼完成：可主動叫出，輸入時也會出現。
- 停留提示。
- 移至定義。在 `COPY --from=build` 上會移到名為 `build` 的階段。
- 格式化：會縮排接續行。
- 語意上色。
- **大綱**窗格。
- 重新命名。把游標放在階段名稱上並按 Ctrl+R，或使用**尋找**功能表。宣告和它的使用處（例如 `COPY --from=...`）會一起變更。只有舊名稱含有 `-` 或 `.` 時，新名稱才可以含有它們。
- 快速修正。游標處的燈泡提供伺服器的修正建議，例如把 `from` 改成大寫。這需要用新 SDK 建置的 Container Manager 套件。

無法使用「尋找參考」，因為這個伺服器不提供。

## 安裝語言伺服器 {#install-the-language-server}

你需要兩樣東西：

1. [Node.js](https://nodejs.org)。
2. npm 套件 `dockerfile-language-server-nodejs`，其命令為 `docker-langserver`。它是採 MIT 授權的 [dockerfile-language-server](https://github.com/rcjsuen/dockerfile-language-server)。

安裝 Node.js，然後執行：

```bash
npm install --global dockerfile-language-server-nodejs
```

之後重新開啟任一 Dockerfile。不必重新啟動 OpenDevelop。

## OpenDevelop 在哪裡尋找 {#where-opendevelop-looks}

OpenDevelop 依下列順序尋找伺服器，找到第一個就停止：

1. 環境變數 `OD_DOCKERFILE_LSP_BIN`，其值為伺服器的完整路徑。設定後就不再搜尋其他位置。
2. `PATH`。
3. 在 macOS 和 Linux 上：`/opt/homebrew/bin`、`/usr/local/bin`、`~/.npm-global/bin` 和 `nvm` 的各版本。在 Windows 上：`%APPDATA%\npm` 和 `Program Files\nodejs`。

OpenDevelop 用在伺服器旁邊找到的 `node` 執行它。因此 `nvm` 可以運作，你不必從終端機啟動 OpenDevelop。

## 如果找不到 {#if-it-is-not-found}

這時開啟 Dockerfile 會在**錯誤清單**中加入一則訊息（不是錯誤）。其來源為 **Container Manager**，並說明缺少的是 Node.js 還是 npm 套件。上色仍然有效。

在訊息的快顯功能表中選擇 **Open Help Link** 即可來到本頁。依上述方式安裝缺少的項目，然後再開啟一個 Dockerfile。

## 試過哪些 {#what-was-tried}

在 Apple 晶片的 macOS 上，使用在 `PATH` 中找到的 `dockerfile-language-server-nodejs` 0.15.0，於 IDE 中：問題、程式碼完成、停留提示、移至定義、格式化、語意上色和**大綱**窗格都可用，名為 `Dockerfile.dev` 的檔案也一樣。燈泡在編輯器中套用了修正。一個階段在其宣告和使用處被重新命名。該重新命名是透過語言服務進行的；重新命名對話方塊本身沒有試過。缺少伺服器時的訊息、它的連結，以及不重新啟動就找到伺服器，是用伺服器的替身試的。

在 Linux 上，只有搜尋伺服器的測試在容器中通過。那裡沒有試過 IDE。Windows 完全沒有試過。
