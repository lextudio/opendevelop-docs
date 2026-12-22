---
title: 'OpenDevelop 工具：建立在 IDE 之上的獨立應用程式'
description: OpenWharf、OpenDecompile 和 OpenProbe 是單一用途的應用程式，不需要 IDE 就能執行一個 OpenDevelop 擴充功能。本頁說明每個應用程式是什麼，以及它們目前的狀態。
---

# 獨立工具 {#standalone-tools}

OpenWharf、OpenDecompile 和 OpenProbe 是小型應用程式，各做一件事。每個應用程式都是一個也能在 IDE 中載入的 OpenDevelop 增益集，單獨啟動，有自己的名稱和圖示，只顯示它需要的視窗。你不需要 IDE，這些應用程式也不與它共用設定。

| 應用程式 | 用途 |
|---|---|
| [OpenWharf](openwharf.md) | 管理容器、映像、磁碟區和網路，並編輯 Dockerfile 和 Compose 檔案 |
| [OpenDecompile](opendecompile.md) | 開啟 .NET 組件，像 ILSpy 一樣把它們讀成 C# |
| [OpenProbe](openprobe.md) | 分析 .NET 程式的效能，擷取堆積快照和記憶體傾印，並開啟擷取的檔案 |

## 這些應用程式的狀態 {#state-of-these-apps}

這些應用程式都是新的，我只在本機上執行過：

- 只在 Apple 晶片的 macOS 上建置並試過。Windows 和 Linux 沒有試過。
- 目前還沒有發行版會建置它們，也沒有可下載的內容。有變化時，本頁會寫明。
- 一個建置解壓縮後約 180 到 200 MB，因為每個應用程式都帶著自己的 .NET 執行階段。封裝後約 50 MB。

OpenDevelop 6.0 裡有同樣的功能，以增益集的形式提供。[Dockerfile 醒目提示和自動完成](../manual/dockerfile.md)、[用 OpenDevelop 取代 ILSpy](../manual/ilspy.md) 和[額外增益集](../manual/extra-addins.md)這幾頁介紹了它們。

## 它們如何製作 {#how-they-are-made}

這類應用程式是帶有一個產品檔案的 OpenDevelop 視窗和增益集載入器，產品檔案寫明應用程式的名稱、圖示，以及它顯示 IDE 的哪些部分。功能來自擴充功能，就是 IDE 載入的同一個擴充功能。設計見 [keystone-shell.md](https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/keystone-shell.md)（英文），它是實驗性的。每個應用程式的「關於」對話方塊都會寫明 OpenDevelop 是它的主機。
