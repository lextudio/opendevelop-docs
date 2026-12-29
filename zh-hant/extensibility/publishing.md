# 封裝與發佈

擴充功能以 `.odaddin` 檔案的形式發佈在 GitHub Releases 上。不需要註冊，也沒有中央審核。

擴充功能需要 OpenDevelop 6.0.0 或更新版本，請在你的 README 和版本資訊中說明。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟著步驟操作，可以使用學習導覽：[發佈增益集](../manual/walkthroughs/publish-extension.md)。
<!-- /walkthroughs -->

## 建立套件 {#create-the-package}

```bash
dotnet build -c Release -t:PackOdAddin \
  -p:OpenDevelopDistributionBuild=true \
  -p:OpenDevelopAddinReleaseVersion=1.2.3
```

產出是 `bin/odaddin/<project name>.odaddin`。版本號會自動寫入資訊清單。它必須是[語意化版本](https://semver.org/)（英文），例如 `1.2.3` 或 `1.2.3-rc.1`。

要測試套件，請在增益集管理器中選擇**從歸檔安裝...**。

## 發佈 {#publish-it}

在**公開**的 GitHub 存放庫中建立發行版本。它的標籤是 `v` 加上套件版本：

```bash
gh release create v1.2.3 bin/odaddin/MyExtension.odaddin
```

- 標籤與套件中的版本必須一致，否則 OpenDevelop 不會安裝它。
- 每次發行都要保持相同的檔案名稱。OpenDevelop 靠它辨識擴充功能。
- 一個發行版本可以包含多個擴充功能，它們共用該版本號。
- 把測試版本標記為發行前版本。OpenDevelop 的正式版只有在增益集管理員中勾選**顯示預發行版**後才會列出它們。

## 使用者如何安裝 {#how-users-install-it}

使用者在**工具 > 選項 > 增益集 > 受信任的存放庫**中，以 `owner/repo` 的形式加入你的存放庫。之後增益集管理器就會提供你的擴充功能和它們的更新。請告訴使用者為什麼可以信任你，因為擴充功能即使在自己的處理序中執行，也擁有使用者的全部權限。

## 其他發佈方式 {#other-ways-to-publish}

採用 MIT 授權的實用擴充功能，可以提議收錄到預設受信任的 [opendevelop-addins](https://github.com/lextudio/opendevelop-addins)（英文）。請在 [lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose)（英文）開一個「New add-in proposal」issue 提出。不保證會通過。[OpenDevelop 的貢獻指南](https://github.com/lextudio/OpenDevelop/blob/master/CONTRIBUTING.md)（英文）比較了各個選項。
