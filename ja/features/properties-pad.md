---
title: 'Windows、macOS、Linux で使える WPF と Windows フォームのプロパティ エディター'
description: 無料の OpenDevelop IDE では、WPF ウィンドウと Windows フォームのフォームで、値を手入力せずにフォント、色、グラデーション、サイズ、余白を設定できます。
---

# WPF と Windows フォームのプロパティ エディター

OpenDevelop の **[プロパティ]** パッドには、デザインで選択した要素について変更できる内容が表示されます。6.0.0 からは、フォント、色、配置にそれぞれ専用のエディターがあります。WPF ウィンドウでも Windows フォームのフォームでも同じ見た目です。

## できること {#what-you-can-do}

- **フォント:** ファミリ、サイズ、スタイルを[1 か所で](../manual/designers.md#font-area)選びます。
- **色:** 色を選ぶか、数値を入力します。入力欄は[プロパティの下](../manual/designers.md#brush-area)にあります。デザインにすぐ反映されます。
- **グラデーション:** WPF の要素に複数の色を持つブラシを設定し、バーで色の位置を動かします。
- **サイズと位置:** 2 つの数値を[1 行で](../manual/designers.md#layout-area)入力します。WPF では、位置の代わりに配置用のボタンがあります。
- **余白とパディング:** 辺ごとのボックスを使うか、1 つのボックスに `8,4` と入力して 4 辺すべてを設定します。
- **イベント:** イベントの横にハンドラーの名前を入力すると、デザイナーが[メソッドを書き出します](../manual/designers.md#event-names)。

**[元に戻す]** 1 回で、変更 1 つを取り消せます。

## コードはどうなるか {#what-becomes-of-your-code}

パッドには独自の形式はありません。WPF ウィンドウでの変更は、XAML の属性または要素になります。フォームでの変更は `InitializeComponent` の 1 行になります。たとえば、名前の付いた色の場合は次のようになります。

```csharp
ok.BackColor = System.Drawing.SystemColors.Highlight;
```

## 知っておくと便利なこと {#good-to-know}

- このエディターでは、Windows フォームにグラデーションや画像はありません。色が単色だけだからです。
- Microsoft の WPF と Windows フォームでは、デザイン ビューは Windows でのみ動作します。macOS と Linux では、プロジェクトに [OpenAvalon](../ui-framework/migrating.md) が必要です。
- これらのエディターは、Apple シリコン搭載の macOS で、6.0.0 のテスト版を使って試しました。[試したことと試していないこと](../manual/designers.md#brush-area)は、マニュアルに書いてあります。

[WPF デザイナー](wpf-designer.md)と [Windows フォーム デザイナー](windows-forms-designer.md)も参照してください。次は [OpenDevelop のインストール](../manual/installation.md)です。
