# Keystone Shell: OpenDevelop ホストを土台にした製品 {#keystone-shell-products-built-on-the-opendevelop-host}

Keystone Shell は、OpenDevelop を単独の製品に切り分ける試みです。製品とは、独自の名前とアイコンを持つ OpenDevelop のウィンドウとアドイン ローダーに、IDE のうち必要な部分だけと、1 つ以上の拡張機能を組み合わせたものです。Visual Studio の分離シェル (Isolated Shell) にも同じ考え方がありました。"Keystone Shell" は、Keystone と同じくコード ネームです。

このページでは、そのしくみと理由を説明します。製品をビルドするための SDK はまだないため、作り方は説明しません。

::: warning 現状
この標準はドラフトであり、6.x の間は試験段階です。3 つの製品 ([OpenWharf](../tools/openwharf.md)、[OpenDecompile](../tools/opendecompile.md)、[OpenProbe](../tools/openprobe.md)) があります。いずれも、Apple シリコン搭載の macOS のローカル環境でのみビルドして試しました。ダウンロードできるものはなく、Windows と Linux は試していません。
:::

## 考え方 {#the-idea}

OpenDevelop の機能の中には、周囲に IDE がなくても役立つものがあります。コンテナーの管理、コンパイル済みライブラリの読み取り、プログラムのプロファイリングなどです。それぞれに別のアプリを作る代わりに、その仕事をする拡張機能は、IDE が読み込むものと同じものを使います。製品が追加するのは、名前、アイコン、一覧だけです。

ここから 4 つの規則が導かれます。

- **1 つの拡張機能、2 つの居場所。** 製品は機能のコードを持ちません。機能は、IDE にもそのまま読み込める拡張機能にあり、拡張機能は自分がどの製品で動いているかを尋ねません。ある機能があるかどうかを尋ねます。
- **Keystone のみ。** 製品内の拡張機能は [Keystone API](concepts.md) だけを使います。古いアドイン システムはホストの内部を公開しているため、その上に標準を作ると内部が固定されてしまいます。
- **パーツは選択制。** 製品は、一覧に挙げたホストのウィンドウだけを表示し、それ以外は表示しません。後のホストで追加されたパーツは、既存の製品では無効になるため、ホストを更新してもメニューが増えることはありません。
- **状態を共有しない。** 製品は、独自の設定フォルダー、独自の単一インスタンス ID、独自の一時フォルダー、独自の macOS バンドル識別子を持ちます。OpenDevelop の設定を読み書きすることはないので、両方を並べて実行できます。

## 製品とは {#what-a-product-is}

製品とは、アプリケーションのルートに `product.json` ファイルがあるフォルダーです。ホストは、スプラッシュ画面も含め、何よりも先にこのファイルを読みます。このファイルがなければ、ホストは OpenDevelop です。

```json
{
  "schema": 1,
  "id": "com.lextudio.openwharf",
  "name": "OpenWharf",
  "version": "1.0.0",
  "publisher": "LeXtudio",
  "icon": "product.png",
  "workspace": "folder",
  "parts": [ "editor", "folders", "terminal", "options", "themes" ],
  "extensions": [ "ICSharpCode.ContainerManager" ]
}
```

- `id` は逆 DNS 形式の名前です。設定フォルダー、単一インスタンス ID、バンドル識別子はこれから導かれるため、変えてはいけません。
- `name`、`version`、`publisher`、`icon` は、タイトル バー、macOS のメニュー、メッセージ ボックス、バージョン情報ウィンドウで使われます。代わりの名前はありません。これがない製品はビルドできません。
- `extensions` は、読み込む拡張機能を過不足なく一覧にします。フォルダー内のそれ以外のものは無視されます。
- `workspace` は、製品が開ける最大のワークスペースです。`none`、`folder`、`solution` のいずれかです。ホストは、まだ `solution` を受け付けません。
- `updates` は省略できます。省略した場合、製品は更新を確認せず、OpenDevelop のフィードも使いません。

## パーツ {#parts}

パーツは、ホスト自身のウィンドウのうち、名前を付けた一部分です。製品が指定するのはパーツだけで、メニューのパスやクラス名は指定しないため、ホストはメニューやパッドを自由に移動できます。最初のバージョンには次のパーツがあります。

| パーツ | 追加されるもの |
|---|---|
| (常に) | ウィンドウ、ステータス バー、メニューの [ファイル] > [終了]、[表示]、[ウィンドウ]、[ヘルプ] > [バージョン情報] |
| `options` | [ツール] > [オプション] |
| `themes` | テーマの選択。これがない場合、製品はシステムに従います |
| `terminal` | [ターミナル] パッド |
| `output` | [出力] パッド |
| `editor` | テキスト ドキュメントと、[編集]、[書式]、[検索] の各メニュー |
| `folders` | [フォルダーを開く]、フォルダー ビュー、ワークスペースの信頼。`editor` が必要です |
| `decompiler` | ILSpy アドインのアセンブリ ブラウザーと逆コンパイラ (ILSpy 独自のメニュー項目を含む)。`editor` が必要です |

`properties`、`errors`、`projects`、`debugger` も標準には名前がありますが、ホストはまだ実装していません。ホストが知らない名前があると、メッセージを表示して起動を中止します。

項目のないメニューは表示されません。一覧に挙げた拡張機能が項目を追加するメニューは、OpenProbe の [分析] のように、製品が本来持たないホストのメニューであっても表示されます。

## ホストが読み込むもの {#what-the-host-loads}

ホストは、一覧に挙げたパーツの裏にあるアドインと、一覧に挙げた拡張機能だけを読み込みます。ホスト自体に属する 3 つのアドインは、パーツに応じて絞り込まれます。拡張機能が何を追加するかは、拡張機能次第です。

拡張機能は、製品が含めないパーツに属するアドインに依存していてもかまいません。たとえば Profiler は、**Profile Selected Tests** コマンドのために単体テスト アドインに依存しています。その場合、ホストはそのアドインなしで拡張機能を読み込み、参照を取り除きます。これを依存関係の免除 (waived dependency) と呼びます。欠けたパーツを必要とするコマンドは、非表示にする必要があります。

## パーツを尋ねる {#asking-for-a-part}

存在しないパーツを使う拡張機能は、そのパーツの名前を含む `ExtensibilityUnavailableException` を受け取ります。何も起こらず黙って終わることはありません。パーツがない製品でコマンドを非表示にするには、アクティベーション制約を使います。

```csharp
[Contribution]
public static CommandContribution ProfileTests => new(...) {
	VisibleWhen = ActivationConstraint.ShellPart("projects"),
};
```

これは、コンテキスト値 `Shell.AbsentParts` を読みます。この値には、製品が含めないパーツが一覧されます。IDE ではすべてのパーツがあるため、コマンドは従来どおり表示されます。`ShellPart` は OpenDevelop 独自の API で、Visual Studio の拡張性モデルには対応するものがないため、試験段階であり、診断 `ODEXT003` が付いています。

## 大きい理由 {#why-they-are-big}

これまでにビルドした製品は、展開時 180 ～ 200 MB、圧縮時は約 50 MB です。そのうち約 24 MB は、製品に同梱する .NET ランタイムです。OpenDevelop 本体は 922 MB です。

| アプリ | パーツ | 展開時 | 圧縮時 |
|---|---|---|---|
| OpenWharf | `terminal`、`options`、`themes`、`editor`、`folders` | 191 MB | 49 MB |
| OpenDecompile | `decompiler`、`editor`、`options`、`themes` | 199 MB | 51 MB |
| OpenProbe | `options`、`themes`、Profiler | 180 MB | 48 MB |

これらは、ホストの Debug ビルドから作った macOS Apple シリコン向けのビルドです。節約の大部分は、読み込まれないものから生まれます。.NET は、それを使うメソッドがコンパイルされるときに初めてアセンブリを読み込むため、プロジェクトのないホストには、起動経路が触れない限り、Roslyn も MSBuild も NuGet も必要ありません。アセンブリの中身はトリミングしません。ホストはマニフェストや XAML の名前から型を探すため、IL リンカーと Native AOT は適用できません。

## 未完了のこと {#what-is-not-done}

- Windows と Linux。パッケージ化スクリプトはそれらに対応するように書かれていますが、そこで実行したことはありません。
- 製品向けの SDK: ビルド チェック、F5、パッケージ化、適合性チェックを備えたプロジェクトの種類。現在、製品は OpenDevelop リポジトリのスクリプトでパッケージ化します。
- 標準で名前だけがあるパーツ。
- 製品をビルドするリリースはなく、スキーマも確定していません。2 つ目の別の製品をその上にビルドした後で確定します。

## 関連項目 {#see-also}

- [拡張機能のしくみ](concepts.md)
- [単独ツール](../tools/README.md): 3 つの製品でできることです。
- OpenDevelop リポジトリの設計ノート [keystone-shell.md](https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/keystone-shell.md)。これが正式な文書です。
