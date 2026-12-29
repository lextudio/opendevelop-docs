# 快速入門

本指南建立一個只有一個命令的擴充功能，執行它，並指出下一步該看什麼。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟著步驟操作，可以使用學習導覽：[撰寫簡單的增益集](../manual/walkthroughs/first-extension.md)。
<!-- /walkthroughs -->

## 開始之前 {#before-you-start}

你需要：

- OpenDevelop 6.0.0 或更新版本，其中包含 API 和建置工具；
- .NET 11 SDK。

你不需要 OpenDevelop 的原始碼。

## 建立專案 {#create-the-project}

在 OpenDevelop 中選擇**檔案 > 新增 > 方案**，然後選取 **OpenDevelop Extension** 範本。它會建立三個檔案：

| 檔案 | 用途 |
|---|---|
| 專案檔 | 設定 `OpenDevelopUseExtensibility`，並找出已安裝的 OpenDevelop 作為建置依據 |
| `ExtensionEntryPoint.cs` | 指定擴充功能的名稱、版本和發行者 |
| `HelloCommand.cs` | **工具**功能表中的一個命令 |

你也可以從 [HelloCommand](../../extensibility/samples/HelloCommand) 範例的副本開始。各範例的共用專案設定放在 [Directory.Build.props](../../extensibility/samples/Directory.Build.props) 中，所以也要複製該檔案。

## 看看命令 {#look-at-the-command}

```csharp
[Contribution]
public sealed class SayHelloCommand : Command
{
	public override CommandConfiguration CommandConfiguration => new("Say Hello") {
		Placements = [CommandPlacement.KnownPlacements.ToolsMenu],
	};

	public override async Task ExecuteCommandAsync(IClientContext context, CancellationToken cancellationToken)
	{
		string document = await context.GetActiveDocumentPathAsync(cancellationToken) ?? "none";
		await Extensibility.Shell().ShowPromptAsync("Active document: " + document, PromptOptions.OK, cancellationToken);
	}
}
```

- `[Contribution]` 告訴建置流程：這個類別會為 IDE 加入東西。
- `CommandConfiguration` 說明命令叫什麼、出現在哪裡。
- 使用者選擇命令時執行 `ExecuteCommandAsync`。
- `Extensibility` 是通往 API 各部分的入口。`Shell()` 是其中一個領域。

不需要撰寫資訊清單。建置時會從你的 `[Contribution]` 類別產生 `.addin` 檔案。

## 執行並偵錯 {#run-and-debug-it}

在 OpenDevelop 中按 **F5**。第二個 OpenDevelop 會啟動，載入你的擴充功能，並使用自己的組態，所以你平常的設定不受影響。選擇**工具 > Say Hello**；範本中的命令名稱類似。

如果不用 IDE，請建置專案，再以輸出資料夾啟動 OpenDevelop：

```bash
dotnet build
/Applications/OpenDevelop.app/Contents/MacOS/OpenDevelop -addindir:"$PWD/bin/Debug" -configdir:"$PWD/obj/od-config"
```

在 Windows 和 Linux 上，請使用你自己的 OpenDevelop 路徑。

## 如果無法運作 {#if-something-does-not-work}

| 症狀 | 原因 |
|---|---|
| `No OpenDevelop with the Addin SDK was found` | OpenDevelop 不在預設位置。請把 `OPENDEVELOP_APP_PATH` 設為它的可執行檔。 |
| 建置時找得到 OpenDevelop，但找不到 `OpenDevelop.Extensibility` | 那個 OpenDevelop 太舊。請安裝 6.0.0 或更新版本。 |
| 功能表中沒有命令 | 類別沒有 `[Contribution]` 屬性，或其組態沒有放置位置。 |

## 下一步 {#next}

閱讀[擴充功能如何運作](concepts.md)，再閱讀你需要的部分所對應的指南。
