# OpenWharf {#openwharf}

OpenWharf はコンテナーを管理します。OpenDevelop のコンテナー マネージャー アドインを、IDE なしで単独にしたものです。まず、どのような状態かを[スタンドアロン ツール](README.md)で確認してください。Apple シリコン搭載の macOS でのみビルドと動作確認を行っており、まだダウンロードできるものはありません。

## できること {#what-you-can-do}

- コンテナー、イメージ、ボリューム、ネットワークを参照、管理します。
- それらが使う容量を確認し、不要になったものを削除します。
- Dockerfile と Compose ファイルのあるフォルダーを開き、コード エディターで編集します。エディターが扱うファイル名は、[IDE](../manual/dockerfile.md#which-files) と同じです。
- Dockerfile や Compose ファイルの行から、そこに指定されたイメージやコンテナーにたどります。行の上の CodeLens で行います。

## ないもの {#what-it-does-not-have}

OpenWharf は、これらの作業に必要なウィンドウ (エディター、フォルダー ビュー、ターミナル、オプション、テーマ) だけを表示します。プロジェクト、ビルド、デバッガーはありません。

## 試していないこと {#not-tried}

- Windows と Linux。
- 私が使ったもの以外のコンテナー エンジンでの動作。このページではまだ要件を示していません。

## 関連項目 {#see-also}

- [Dockerfile の強調表示と入力候補](../manual/dockerfile.md): IDE 内の同じエディター サポート。
