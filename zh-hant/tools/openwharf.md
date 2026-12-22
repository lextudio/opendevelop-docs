# OpenWharf {#openwharf}

OpenWharf 管理容器。它就是 OpenDevelop 的容器管理員增益集，單獨執行，不帶 IDE。請先讀[獨立工具](README.md)了解它的狀態：它只在 Apple 晶片的 macOS 上建置並試過，目前沒有可下載的內容。

## 可以做什麼 {#what-you-can-do}

- 查看和管理容器、映像、磁碟區和網路。
- 查看它們佔用多少空間，並清理不再需要的內容。
- 開啟含有 Dockerfile 和 Compose 檔案的資料夾，在程式碼編輯器中編輯。編輯器接受的檔名與 [IDE](../manual/dockerfile.md#which-files) 相同。
- 從 Dockerfile 或 Compose 檔案的行跳到它們所指的映像和容器。這靠行上方的 CodeLens 完成。

## 沒有的功能 {#what-it-does-not-have}

OpenWharf 只顯示這些工作需要的視窗：編輯器、資料夾檢視、終端機、選項和佈景主題。沒有專案、沒有建置，也沒有偵錯工具。

## 沒有試過的內容 {#not-tried}

- Windows 和 Linux。
- 換成我用的以外的容器引擎會怎樣。本頁還沒有寫明對引擎的需求。

## 另請參閱 {#see-also}

- [Dockerfile 醒目提示和自動完成](../manual/dockerfile.md)：IDE 中同樣的編輯器支援。
