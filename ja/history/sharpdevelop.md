# SharpDevelop、2000 年から 2019 年

## .NET のプレビュー向けのエディター {#an-editor-for-a-preview-of-net}

Mike Krüger は、.NET Framework 1.0 の最初の公開プレビューを試していた 2000 年 9 月 11 日に、SharpDevelop (#develop とも表記) を始めました。入手できる IDE がなかったため、Mike はコンパイラを実行できるエディターを書きました。最初のバージョンから、構文の強調表示、コード テンプレート、プロジェクト エクスプローラー、設定できるツール メニューを備えていました ([Christoph Wille, "Happy Anniversary"][anniversary]、[変更履歴][changes])。

Mike は後に、このプロジェクトのせいで大学の学位取得が数年遅れたと書いています。開始から約半年後、Christoph Wille がスポンサーを申し出て、チームのリーダーになりました ([Mike Krüger, 2008][kruger])。最初の C# パーサーは Andrea Krüger が提供しました (Lex Li 著 *.NET 传奇*、Lulu.com、ISBN 978-1-387-06142-6、第 1 巻、第 16 章、中国語)。

参加者は増え、プロジェクトはオーストリアのレオーベンにある企業 AlphaSierraPapa とともに運営されました。チームは、このプログラムの作り方を、Christian Holm、Mike Krüger、Bernhard Spuida による書籍 *Dissecting a C# Application: Inside SharpDevelop* (2003 年) で説明しています。

Visual Studio .NET は 2002 年 2 月に登場しました。完全版は高価で、誰もがアカデミック版を買えたわけではないため、無料の IDE には居場所がありました。SharpDevelop は当時の NAnt、NUnit、NCover などのオープンソース ツールを活用し、Visual Studio が出荷された後も、テスト駆動開発で人気を保ちました (*.NET 传奇*、第 1 巻、第 16 章)。

Mike は、1.1 から 2.0 への作業がほぼ終わった 2005 年にプロジェクトを離れました。そのころ開発に加わった Daniel Grunwald ([Mike Krüger, 2008][kruger]) が、後に技術リーダーになりました。

## 別の系統である MonoDevelop {#monodevelop-a-separate-line}

2003 年末、Pedro Abelleira は、エディターと入力候補エンジンを Linux で動かせるように Gtk# へ移し始めました。これが MonoDevelop になり、その後 Todd Berman が保守しました ([Miguel de Icaza, 2008][monodevelop])。2 つの IDE は別々に発展しました。Mike Krüger は 2007 年 4 月に MonoDevelop に参加しています ([Mike Krüger, 2008][kruger])。

2008 年からは、MonoDevelop は Unity に付属する IDE でもありました。Xamarin は後に Xamarin Studio をリリースしました。これは MonoDevelop のコアに独自のクローズド ソースのアドインを組み合わせたもので、Windows と OS X には対応していましたが、Linux には対応していませんでした (*.NET 传奇*、第 1 巻、第 16 章)。Microsoft が Xamarin を買収した後、Xamarin Studio は Visual Studio for Mac になりました ([Wikipedia][mdwiki])。Unity 2018.1 では、Mac 版インストーラーに MonoDevelop の代わりに Visual Studio for Mac が含まれました ([Jb Evain, 2018][evain])。Visual Studio for Mac は 2024 年 8 月 31 日に提供を終了しました (同じページの冒頭の注記)。

GitHub 上の Microsoft の MonoDevelop リポジトリでの開発は、2020 年 1 月 29 日のコミットで終わりました ([Lex Li, 2020][mdend])。2021 年にはわずかな保守コミットがあっただけで、リポジトリはアーカイブされています。コミュニティ プロジェクトの [dotdevelop][dotdevelop] は、その最後の開発コミットから、GTK のユーザー インターフェイスで MonoDevelop を引き継いでいます。2023 年のロードマップでは GTK 2 から GTK 3 への移行が計画されていましたが、その Issue は 2026 年 12 月の時点でも未解決でした ([dotdevelop #109][gtk3])。

つまり現在は 2 つの別々の系統があります。dotdevelop は MonoDevelop を、[OpenDevelop](opendevelop.md) は SharpDevelop を引き継いでいます。初期の歴史は共通ですが、どちらも長年にわたり独自に発展してきました。

## リリース {#releases}

git の履歴は、コードが Subversion にあった 2005 年 1 月から始まります。

| バージョン | 日付 | 主な変更 |
|---|---|---|
| 2.0 | 2006 年 7 月 | コード カバレッジ、Boo のサポート、ASP.NET テンプレート |
| 2.1 | 2007 年 3 月 | 複数のフレームワークのターゲット指定、FxCop、WiX、リソース ツールキット |
| 2.2 | 2007 年 6 月 | テンプレートの改良、SharpDevelop Reports 2.2 |
| 3.0 | 2009 年 2 月 | C# 3.0 の入力候補、F# と IronPython、書き直したデバッガー、並列ビルド |
| 3.1 | 2009 年 9 月 | プロファイラー、IronPython 向けの Windows フォーム デザイナー |
| 3.2 | 2010 年 5 月 | IronRuby のサポート |
| 4.0 | 2011 年 1 月 | WPF 製の新しいワークベンチとテキスト エディター、.NET 4.0 のサポート、Git アドイン |
| 4.1 | 2011 年 9 月 | NuGet、T4 テンプレート、デバッガー ビジュアライザー |
| 4.2 | 2012 年 5 月 | .NET 4.5 のサポート、ASP.NET MVC 3、コード品質分析 |
| 4.3 | 2013 年 3 月 | ポータブル ライブラリ、Entity Framework の移行 |
| 4.4 | 2013 年 12 月 | .NET 4.5.1 のサポート |
| 5.0 | 2014 年 10 月 | NRefactory 5 を土台にした新しい C# エンジン。C# のみ |
| 5.1 | 2016 年 4 月 | TypeScript のサポート、WPF デザイナーの改良 |

[変更履歴][changes]にすべてのリリースがあります。

git の履歴の年ごとのコミット数は、プロジェクトがどれほど活発だったかを示します。

| 2005 | 2006 | 2007 | 2008 | 2009 | 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 947 | 1250 | 509 | 945 | 1530 | 1897 | 2046 | 2608 | 1777 | 1304 | 224 | 25 |

## そこから生まれたもの {#what-came-out-of-it}

SharpDevelop の一部は、SharpDevelop をはるかに超えて使われています。

- SharpDevelop チームが書いた WPF のテキスト エディター **AvalonEdit** ([リポジトリ][avalonedit]) は、2008 年 11 月に SharpDevelop に追加されました。
- .NET の逆コンパイラ **ILSpy** は、.NET Reflector が無料でなくなると発表された直後の 2011 年 2 月に、チームが始めました ([Jeroen Wiert Pluimers, 2011][reflector])。その逆コンパイル エンジンは、2011 年 4 月に SharpDevelop に取り込まれました。Visual Studio 2017 15.6 は、ソースのない定義に移動したときに逆コンパイルしたソースを表示するために ILSpy を使いました ([リリース ノート][vs156])。2026 年 8 月 12 日の ILSpy 11.0 では、WPF のユーザー インターフェイスを、Linux と macOS でも動く Avalonia のものに置き換えました ([リリース ノート][ilspy11])。
- **NRefactory** は、SharpDevelop と MonoDevelop で C# コードを解析しました。両プロジェクトの開発者が取り組みました (*.NET 传奇*、第 1 巻、第 16 章)。

ワークベンチのすべてをチームが作ったわけではありません。WPF ワークベンチのドッキング ライブラリ **AvalonDock** は Adolfo Marinucci が作成したもので、SharpDevelop はそのライセンスのもとでコピーを保持していました ([ライセンス][avalondock-license])。

## ライセンス {#the-license}

SharpDevelop は当初 GPL でした。2005 年 12 月 18 日に LGPL に変更し ([4b887e05f8](https://github.com/icsharpcode/SharpDevelop/commit/4b887e05f8))、2014 年 1 月 25 日に MIT License に変更しました ([6d13efe414](https://github.com/icsharpcode/SharpDevelop/commit/6d13efe414))。OpenDevelop も MIT License です。

## 開発の終了 {#the-end-of-development}

2016 年 4 月のバージョン 5.1 が最後のリリースでした。2017 年 9 月に Daniel Grunwald が、プロジェクトの開発は終了したことを[確認しました][end]。C# 7 と .NET Core のサポートには少なくとも 2 人年が必要で、趣味のプロジェクトには大きすぎました。ソースには 2019 年 10 月に `v5.1-archival` のタグが付けられ、[リポジトリ][repo]は 2020 年 10 月 16 日にアーカイブされました。

MIT License は誰でもコードを変更して公開できるようにしますが、保守する時間のある人を連れてくるわけではありません。ILSpy や AvalonEdit のように、独自のユーザーとメンテナーを持つ部分は続き、IDE 全体は止まりました。

## チーム {#the-team}

最終版の README には次の名前があります。

- Mike Krüger (創設者)
- Daniel Grunwald (技術リーダー)
- Matt Ward
- Siegfried Pammer
- David Srbecky (デバッガー)
- Peter Forstmeier (SharpDevelop Reports)
- Andreas Weizel
- Christoph Wille (プロジェクト管理)
- Bernhard Spuida

さらに多くの人々が貢献しました。[リポジトリ][repo]にすべての記録があります。OpenDevelop はその履歴を git に保持し、ライセンスには "Copyright © 2002–2016 AlphaSierraPapa for the SharpDevelop team" の表示を残しています ([OpenDevelop](https://github.com/lextudio/OpenDevelop))。

[anniversary]: https://web.archive.org/web/2011/http://community.sharpdevelop.net/blogs/christophwille/archive/2010/09/11/happy-anniversary-10-years-of-sharpdevelop.aspx
[changes]: https://github.com/icsharpcode/SharpDevelop/wiki/Release-History
[kruger]: https://mkruegermono.blogspot.com/2008/03/background-story.html
[monodevelop]: https://tirania.org/blog/archive/2008/Mar-14.html
[mdwiki]: https://en.wikipedia.org/wiki/MonoDevelop
[evain]: https://devblogs.microsoft.com/visualstudio/visual-studio-and-unity-2018-1-even-better-together/
[mdend]: https://docs.lextudio.com/blog/the-end-of-monodevelop-80b383dab34b
[dotdevelop]: https://github.com/dotdevelop/dotdevelop
[gtk3]: https://github.com/dotdevelop/dotdevelop/issues/109
[avalonedit]: https://github.com/icsharpcode/AvalonEdit
[reflector]: https://wiert.me/2011/02/06/the-reflector-licensing-debacle/
[vs156]: https://learn.microsoft.com/en-us/visualstudio/releases/2017/vs2017-relnotes-v15.6
[ilspy11]: https://github.com/icsharpcode/ILSpy/releases/tag/v11.0
[avalondock-license]: https://github.com/icsharpcode/SharpDevelop/blob/master/src/Libraries/AvalonDock/License.rtf
[end]: https://github.com/icsharpcode/SharpDevelop/issues/799
[repo]: https://github.com/icsharpcode/SharpDevelop
