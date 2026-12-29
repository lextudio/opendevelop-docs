<!-- 由 scripts/generate-walkthroughs.mjs 從 OpenDevelop 產生。請勿編輯，請在 IDE 中修改文字。 -->

# 學習 F#

先馬上試一行程式碼，再寫一個小程式，用到聯集型別、兩個檔案和一個中斷點。

這是 IDE 中的學習導覽**學習 F#**。在 IDE 中選擇**說明 > 學習導覽**，可以看到同樣的步驟，並標出已經完成的部分。網頁版中沒有這個導覽。

## 1. 開啟 F# Interactive {#interactive}

F# Interactive 會立即執行您輸入的程式碼，不需要專案。它在「終端機」面板中開啟。

IDE 中的按鈕：**F# Interactive**

## 2. 試幾行程式碼 {#try}

在 F# Interactive 中輸入下面兩行，每行之後按 Enter：

```fsharp
1 + 2;;
[ 1 .. 5 ] |> List.map (fun n -> n * n) |> List.sum;;
```

結果是 3 和 55。兩個分號表示輸入結束，\|> 會把一個值傳給下一個函式。然後將此步驟標示為已完成。

## 3. 建立 F# 程式 {#create}

選擇「檔案 > 新增 > 方案」。在視窗中選擇「主控台應用程式」（Console App），把語言設為 F#，輸入名稱並建立方案。

## 4. 撰寫程式 {#write}

從「專案」面板開啟 Program.fs，用下面這些行取代其內容：

```fsharp
type Shape =
    | Circle of radius: float
    | Rectangle of width: float * height: float

let area shape =
    match shape with
    | Circle radius -> System.Math.PI * radius * radius
    | Rectangle(width, height) -> width * height

for shape in [ Circle 1.0; Rectangle(2.0, 3.0) ] do
    printfn "%A has the area %.1f" shape (area shape)
```

Shape 是聯集型別：它的值不是圓形，就是矩形。match 為每種情況寫一行。

## 5. 執行程式 {#run}

按 F5。「終端機」面板會顯示兩個圖形和它們的面積：3.1 和 6.0。

## 6. 讓編譯器找出遺漏 {#case}

在含有 Circle of radius 的那一行下面加上這一行：

```fsharp
    | Square of side: float
```

現在 match 處出現警告：缺少 Square 這種情況。在含有 \| Circle radius 的那一行下面加上這一行，警告就會消失：

```fsharp
    | Square side -> side * side
```

然後將此步驟標示為已完成。

## 7. 使用兩個檔案 {#files}

在專案上按右鍵，選擇「新增 > 新增項目」，建立一個名為 Shapes.fs 的空檔案。把 for 那一行以上的內容都移到這個檔案，並在開頭寫上：

```fsharp
module Shapes
```

Program.fs 的第一行改為：

```fsharp
open Shapes
```

F# 依照「專案」面板中的順序編譯檔案，所以 Shapes.fs 必須在 Program.fs 上面。檔案右鍵功能表中的「上移」和「下移」可以調整順序。然後將此步驟標示為已完成。

## 8. 在中斷點停下 {#breakpoint}

在 \| Circle radius 那一行左側的邊界按一下設定中斷點，然後按 F5。程式停下後，把滑鼠指向 radius，或查看「區域變數」面板（檢視 > 偵錯 > 區域變數）。F10 移到下一行，F5 繼續執行。

## 9. 繼續學習 {#more}

手冊說明了 F# 專案有哪些功能，以及如何測試和格式化程式碼。

[開啟手冊](../fsharp.md)

## 更多內容 {#read-more}

- [C# 和 F# 互動視窗](../interactive.md)
