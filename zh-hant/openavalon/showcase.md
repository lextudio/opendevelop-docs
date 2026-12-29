---
title: OpenAvalon 應用案例
description: 用 OpenAvalon 建置的實際應用程式，包括一個 IDE 和一個工作流程設計工具。OpenAvalon 是 WPF 和 Windows Forms 的開放原始碼發行版。
---

# OpenAvalon 應用案例

這些應用程式都使用 OpenAvalon。它們原本都是只能在 Windows 上執行的 WPF 程式，而且都開放原始碼，你可以閱讀程式碼，看看它們是怎麼做的。

| 應用程式 | 用途 | 原來 | 使用 OpenAvalon 之後 |
|---|---|---|---|
| [OpenDevelop](#opendevelop) | C# 和 .NET 的 IDE | SharpDevelop，只支援 Windows | Windows、macOS 和 Linux |
| [Rehosted Workflow Designer](#rehosted-workflow-designer) | 工作流程設計工具 | .NET Framework 4.5.2，只支援 Windows | .NET 10，支援 Linux、macOS 和 Windows |

## OpenDevelop {#opendevelop}

[OpenDevelop](/zh-hant/) 是延續 SharpDevelop 的 IDE，由 LeXtudio 開發。SharpDevelop 只能在 Windows 上執行。有了 OpenAvalon，同樣的 WPF 介面可以在 Windows、macOS 和 Linux 上執行，包括停駐視窗、程式碼編輯器、設計工具、偵錯工具、終端機和許多工具視窗。

![OpenDevelop 和它的 WPF 設計工具](../manual/images/designer.png)

它也是對 OpenAvalon 規模最大的測試：[它自己的測試會啟動真正的 IDE 並驅動它](../ui-framework/openavalon.md#used-every-day-by-a-large-program)。

[功能](../features/README.md) · [原始碼](https://github.com/lextudio/OpenDevelop)

## Rehosted Workflow Designer {#rehosted-workflow-designer}

Andrei Oros 的 [Rehosted Workflow Designer](https://github.com/orosandrei/Rehosted-Workflow-Designer) 示範如何把 Windows Workflow Foundation 的設計工具放進你自己的應用程式。2014 年的原版需要 .NET Framework 和 Windows。2026 年 12 月，作者把它移植到了 .NET 10 和 OpenAvalon，工作流程執行階段改用 [CoreWF](https://github.com/UiPath/CoreWF)。

![Rehosted Workflow Designer 停在流程圖的中斷點上](/openavalon/showcase/rehosted-workflow-designer.png)

*圖片：Andrei Oros，來自該專案的儲存庫，[MIT 授權條款](https://github.com/orosandrei/Rehosted-Workflow-Designer/blob/master-crossplatform/License.txt)。*

- **功能比原來更多：** 新版本可以偵錯工作流程，支援中斷點、逐步執行和呼叫堆疊。原版不能偵錯。
- **開放原始碼帶來的便利：** Microsoft 自己的工作流程設計工具一直沒有移植。這個設計工具以 [OpenDevelop 增益集](https://github.com/lextudio/opendevelop-addins)中的設計工具為基礎。
- **執行平台：** Linux、macOS 和 Windows，依據作者在專案說明中的介紹。

[原始碼](https://github.com/orosandrei/Rehosted-Workflow-Designer) · [與 Windows 版本的差異（英文）](https://github.com/orosandrei/Rehosted-Workflow-Designer#differences-from-master-windows)

## 展示你的應用程式 {#show-your-application}

你也在用 OpenAvalon，或者正在把程式移轉過來嗎？歡迎提交 PR，為本頁提供更多案例，還沒有完成的移轉也可以。

請在[文件儲存庫](https://github.com/lextudio/opendevelop-docs)中編輯[本頁的英文版](https://github.com/lextudio/opendevelop-docs/blob/master/openavalon/showcase.md)，寫明：

- 這是什麼應用程式，並附上連結
- 它原來在什麼系統上執行，以及你在哪些系統上試過 OpenAvalon 版本
- 已知還有哪些地方不能正常運作

你也可以在 `public/openavalon/showcase/` 中加入一張允許我們展示的圖片。只寫英文就夠了，中文由我們翻譯。

如果不想提交 PR，也可以[提出一個 issue](https://github.com/lextudio/openavalon/issues)，提供同樣的資訊。

想移轉自己的 WPF 程式，請從[移轉 WPF 或 Windows Forms 程式](../ui-framework/migrating.md)開始。
