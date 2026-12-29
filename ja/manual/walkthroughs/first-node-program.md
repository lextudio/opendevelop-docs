<!-- scripts/generate-walkthroughs.mjs が OpenDevelop から生成します。編集せず、IDE のテキストを変更してください。 -->

# TypeScript のプログラムを書く

Node.js 用のプログラムを作成、実行、デバッグします。Node.js がインストールされている必要があります。

これは IDE のチュートリアル**TypeScript のプログラムを書く**です。IDE で**ヘルプ > チュートリアル**を選択すると、同じ手順が表示され、終えたものに印が付きます。Web 版にはこのチュートリアルはありません。

## 1. プログラムを作成する {#create}

「ファイル > 新規作成 > ソリューション」を選びます。ウィンドウで「Node Project」を選び、言語を TypeScript に設定し、名前を入力してソリューションを作成します。

## 2. プログラムを書く {#write}

src フォルダーの index.ts を開き、内容を次の行に置き換えます:

```typescript
const words = ["pear", "apple", "fig"];

function longest(list: string[]): string {
    return list.reduce((a, b) => (b.length > a.length ? b : a));
}

console.log(longest(words));
```

C# と同じように、入力中に名前が補完され、エラーが表示されます。

## 3. コンパイラに間違いを見つけてもらう {#type}

リスト words に数値の 7 を追加します。この関数はテキストしか受け取らないため、words を longest に渡している箇所にエラーの印が付きます。数値を元どおり削除します。

その後、このステップを完了にしてください。

## 4. プログラムを実行する {#run}

F5 キーを押します。最初のビルドでは npm で TypeScript コンパイラをダウンロードするため、時間がかかります。プログラムは apple と出力します。

## 5. ブレークポイントで停止する {#breakpoint}

return のある行の左の余白をクリックしてブレークポイントを設定し、F5 キーを押します。プログラムはそこで停止し、「ローカル変数」パッド（表示 > デバッグ > ローカル変数）に a と b が表示されます。F5 キーで続行します。

## 関連項目 {#read-more}

- [プロジェクトとソリューション](../projects.md#node-projects)
- [デバッグ](../debugging.md)
