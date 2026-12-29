<!-- 由 scripts/generate-walkthroughs.mjs 從 OpenDevelop 產生。請勿編輯，請在 IDE 中修改文字。 -->

# 撰寫 TypeScript 程式

建立、執行並偵錯一個 Node.js 程式。需要先安裝 Node.js。

這是 IDE 中的學習導覽**撰寫 TypeScript 程式**。在 IDE 中選擇**說明 > 學習導覽**，可以看到同樣的步驟，並標出已經完成的部分。網頁版中沒有這個導覽。

## 1. 建立程式 {#create}

選擇「檔案 > 新增 > 方案」。在視窗中選擇 Node Project，把語言設為 TypeScript，輸入名稱並建立方案。

## 2. 撰寫程式 {#write}

開啟 src 資料夾中的 index.ts，用下面這些行取代其內容：

```typescript
const words = ["pear", "apple", "fig"];

function longest(list: string[]): string {
    return list.reduce((a, b) => (b.length > a.length ? b : a));
}

console.log(longest(words));
```

補全名稱和標示錯誤由 TypeScript 語言伺服器提供，只需安裝一次。儲存檔案，開啟「終端機」面板，執行下面這一行，然後重新啟動 OpenDevelop：

```bash
npm install -g @typescript/native-preview
```

沒有這個伺服器時，編輯器只會為文字著色，請略過下一個步驟。

## 3. 讓編譯器找出錯誤 {#type}

在 words 清單中加入數字 7。編輯器會在把 words 傳給 longest 的地方標出錯誤，因為這個函式只接受文字。再把這個數字刪掉。

然後將此步驟標示為已完成。

## 4. 執行程式 {#run}

按 F5。第一次建置時會用 npm 下載 TypeScript 編譯器，所以需要較長時間。程式輸出 apple。

## 5. 在中斷點停下 {#breakpoint}

按一下 return 那一行左側的邊界設定中斷點，然後按 F5。程式會停在那裡，「區域變數」面板（檢視 > 偵錯 > 區域變數）顯示 list。F5 繼續執行。

## 更多內容 {#read-more}

- [專案與方案](../projects.md#node-projects)
- [偵錯](../debugging.md)
