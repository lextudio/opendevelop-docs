---
title: '從 SharpDevelop 到 OpenDevelop：支援現在的 .NET'
description: OpenDevelop 在現在的 .NET 上延續 SharpDevelop，支援 Windows、macOS 和 Ubuntu。了解哪些保留、哪些更換，以及移轉前的注意事項。
---

# 從 SharpDevelop 移轉

OpenDevelop 是 SharpDevelop 的分支，建立於 2026 年 7 月，保留了完整的程式碼歷史。SharpDevelop 本身已停止開發。版本號碼也延續下來：SharpDevelop 5.1 之後，OpenDevelop 的第一個版本是 5.2。

## 保留的部分 {#what-stayed}

有各種面板的工作環境、AvalonEdit 編輯器、WPF 與 Windows Forms 設計工具，以及可以用增益集擴充的架構。它依然免費且開放原始碼。

## 改變的部分 {#what-changed}

| | SharpDevelop 5.1 | OpenDevelop |
|---|---|---|
| 系統 | Windows | Windows、macOS 和 Ubuntu；對[其他 Linux 發行版](../manual/installation.md#supported-systems)盡力而為 |
| 專案 | .NET Framework | 以現在的 .NET 為目標的 SDK 樣式專案 |
| C# 和 Visual Basic | NRefactory | Roslyn |
| 偵錯工具 | 自有，適用於 .NET Framework | SharpDbg，適用於 .NET |
| 設計工具 | 在 IDE 處理序內 | 在獨立的處理序中，發生錯誤也不會拖垮 IDE |
| 增益集 API | AddIn 樹 | [OpenDevelop.Extensibility](../extensibility/README.md)，AddIn 樹已淘汰 |

## 移轉之前 {#before-you-switch}

- 先把 SharpDevelop 的專案改成 SDK 樣式，並升級到現在的 .NET。OpenDevelop 只支援 [SDK 樣式的專案](../manual/projects.md#sdk-style)，也無法偵錯 .NET Framework 程式。
- SharpDevelop 的增益集需要修改才能使用，請見[增益集移轉說明](../extensibility/from-addin-tree.md)。

完整經過請見[歷史](../history/README.md)。

下一步：[安裝 OpenDevelop](../manual/installation.md)。
