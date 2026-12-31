# パッケージ化と公開

拡張機能は、`.odaddin` ファイルとして GitHub Releases で公開します。登録も中央の承認もありません。

拡張機能には OpenDevelop 6.0.0 以降が必要なので、README とリリース ノートにそのことを書いてください。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Publish an add-in](../manual/walkthroughs/publish-extension.md).
<!-- /walkthroughs -->

## パッケージを作成する {#create-the-package}

```bash
dotnet build -c Release -t:PackOdAddin \
  -p:OpenDevelopDistributionBuild=true \
  -p:OpenDevelopAddinReleaseVersion=1.2.3
```

結果は `bin/odaddin/<project name>.odaddin` です。バージョンはマニフェストに自動的に書き込まれます。`1.2.3` や `1.2.3-rc.1` のような [Semantic Version](https://semver.org/) である必要があります。

パッケージをテストするには、アドイン マネージャーで **[圧縮ファイルからインストール...]** を選びます。

## 公開する {#publish-it}

**公開 (public)** の GitHub リポジトリでリリースを作成します。そのタグは `v` の後にパッケージのバージョンを続けたものです。

```bash
gh release create v1.2.3 bin/odaddin/MyExtension.odaddin
```

- タグとパッケージ内のバージョンは一致している必要があります。一致しない場合、OpenDevelop はインストールしません。
- ファイル名は、すべてのリリースで同じにしてください。OpenDevelop は、ファイル名で拡張機能を識別します。
- 1 つのリリースに複数の拡張機能を含められます。その場合、それらはバージョンを共有します。
- テスト版はプレリリースとして指定してください。OpenDevelop の正式版では、アドイン マネージャーの **[リリース前バージョンを表示]** にチェックを入れた場合にのみ表示されます。

## ユーザーのインストール方法 {#how-users-install-it}

ユーザーは、**[ツール] > [オプション] > [アドイン] > [信頼するリポジトリ]** で、あなたのリポジトリを `owner/repo` の形式で追加します。その後、アドイン マネージャーが拡張機能とその更新を提供します。拡張機能は、専用のプロセスで動く場合でも、ユーザーのすべての権限で実行されます。なぜ信頼できるのかをユーザーに伝えてください。

## その他の公開方法 {#other-ways-to-publish}

MIT License の有用な拡張機能は、既定で信頼されている [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) に提案できます。[lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose) の "New add-in proposal" Issue で提案してください。承認は保証されません。[OpenDevelop のコントリビューション ガイド](https://github.com/lextudio/OpenDevelop/blob/master/CONTRIBUTING.md)で、各方法を比較しています。
