# HTML IntelliSense

OpenDevelop 不需任何設定就能開啟 HTML 檔案並上色。程式碼完成、停留提示、錯誤、格式化和大綱需要兩樣 OpenDevelop 不會安裝的東西：

1. [Node.js](https://nodejs.org)。
2. npm 套件 `vscode-langservers-extracted`，其中包含 HTML 語言伺服器。

Razor 檔案的 HTML 部分使用同一個伺服器。它們的 C# 支援不需要它。

## 安裝 {#install}

安裝 Node.js，然後執行：

```bash
npm install --global vscode-langservers-extracted
```

重新啟動 OpenDevelop，它會在啟動時尋找這兩者。

## 如果找不到 {#if-it-is-not-found}

從桌面啟動的程式，`PATH` 可能和終端機中的不同。例如使用 `nvm` 時就會發生。請從能執行 `node` 的終端機啟動 OpenDevelop，或在啟動前自行指定伺服器：

```bash
export OD_HTML_LSP_BIN=/path/to/vscode-html-language-server
```

在 Windows 上，請把該變數設為 `vscode-html-language-server.cmd` 的完整路徑。`OD_NODE_BIN` 以同樣方式指定 Node.js 程式。

OpenDevelop 的記錄會指出缺少什麼：`NodeMissing` 表示找不到 Node.js，`LanguageServerMissing` 表示找不到該套件。
