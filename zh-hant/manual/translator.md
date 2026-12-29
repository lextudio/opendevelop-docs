# 翻譯 .resx 檔案

翻譯工具（Translator）用來編輯應用程式的翻譯。它開啟放在原文檔案 `Text.resx` 旁邊的文化特性檔案，例如 `Text.fr.resx`。選擇該檔案的**翻譯**索引標籤。它也能編輯 gettext `.po` 檔案。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟著步驟操作，可以使用學習導覽：[翻譯一個程式](walkthroughs/translate-a-program.md)。
<!-- /walkthroughs -->

## 它顯示什麼 {#what-it-shows}

每一列是一段文字，包含原文、你的翻譯和狀態。沒有翻譯的文字是**未翻譯**。

翻譯工具也會檢查翻譯：損壞的預留位置（例如遺失的 `{0}`）、詞彙表中的詞語，以及彼此不一致的翻譯。它會保留審閱狀態、在預覽後取代文字、在原文旁顯示另一種語言供參考，並可用你在 [Chat](chat.md) 中選的代理程式翻譯缺少的項目。翻譯會把文字傳送到該代理程式的服務。發佈前請先閱讀機器翻譯。

## 試過哪些 {#what-was-tried}

在 Apple 晶片的 macOS 上，使用 6.0.0 的測試版，透過 IDE 的自動化：兩段文字中翻譯了一段的法文檔案，計數正確，遺失的 `{0}` 有回報，翻譯工具也規劃了缺少文字的翻譯。我沒有執行翻譯。詞彙表、審閱、取代和參考功能沒有試過，Windows 和 Linux 也沒有。
