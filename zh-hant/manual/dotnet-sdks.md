# .NET 執行階段與 .NET SDK

OpenDevelop 以兩種不同的角色使用 .NET。本頁說明這兩者，讓你知道問題是出自哪一個安裝。要選擇 SDK，請見[安裝 OpenDevelop](installation.md#choose-the-net-sdk)。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟著步驟操作，可以使用學習導覽：[開啟已有的專案](walkthroughs/open-existing-project.md)。
<!-- /walkthroughs -->

## 執行階段負責執行 IDE {#the-runtime-runs-the-ide}

OpenDevelop 本身是 .NET 程式。它需要 .NET 11 執行階段，並在啟動時選定該執行階段。這個選擇只決定 IDE 如何執行，不決定你的專案如何建置。

## SDK 負責建置你的專案 {#the-sdk-builds-your-projects}

還原、建置、執行、偵錯和測試使用**工具 > 選項 > 一般 > .NET SDK** 中選定的 SDK。如果你沒有選取，OpenDevelop 會使用啟動它的那個 .NET 安裝中的 SDK。

建置失敗時，OpenDevelop 不會另外去找其他 SDK。如果專案需要更新的 SDK，請在選項中選取；那是唯一做這個選擇的地方。`DOTNET_ROOT` 等環境變數也不會覆寫它。

## 為什麼兩者要分開 {#why-the-two-are-kept-apart}

一次建置從頭到尾只使用一個 SDK。當同一次建置混用了兩個安裝的部分時，MSBuild 可能出現與原因毫不相干的錯誤，例如 `MSB4018` 或 `MSB4216`。讓建置只用選定的 SDK 可以避免這種情況，也讓 OpenDevelop 中的建置行為與使用同一 SDK 的 `dotnet build` 一致。
