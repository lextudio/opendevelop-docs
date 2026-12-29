# 一起翻译多个文件

翻译项目把所有带文本的文件放进同一个工作区。一种语言的全部文本显示在一个列表里，并注明各自来自哪个文件，所有地方使用同一套术语。OpenDevelop 自己就是用它翻译的。只编辑一个文件时，见[翻译 .resx 文件](translator.md)。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟着步骤操作，可以使用学习导览：[翻译一个程序](walkthroughs/translate-a-program.md)。
<!-- /walkthroughs -->

## 翻译 OpenDevelop {#translate-opendevelop}

1. 获取源代码：克隆 `https://github.com/lextudio/OpenDevelop`。
2. 选择**文件 > 打开 > 项目/解决方案**，打开其中的 `translations/OpenDevelop.transproj`。不需要编译 OpenDevelop。
3. 选项卡会列出各种语言和文件，以及各自的完成程度。如果没有自动打开，就在**项目**面板中右键单击该项目，选择**翻译**。
4. 在你的语言旁边选择**打开**。
5. 核对列表上方带人像图标的框中的姓名。登录了 GitHub 就取自 GitHub 帐户，否则取自 Git 设置，也可以改成别的名字。它会随你翻译或审阅的内容写入翻译文件，所有人都能看到。
6. 选中一条文本，在列表下方的两个大框中阅读原文和译文，译文不对就改正。然后按 Ctrl+Enter 或选择**已审阅，下一条**：这会标记为已审阅并转到下一条。想留给别人处理，就按 Ctrl+Shift+Enter 或选择**跳过**。
7. 用**文件 > 全部保存**保存。这会写入该语言的翻译文件，例如 `translations/xliff/fr.xlf`。
8. 用 Git 提交这个文件；如果改动了术语，再加上 `translations/OpenDevelop.tbx`，然后创建拉取请求。

OpenDevelop 读取的文件在编译时由翻译文件生成，因此不需要改动其他文件。英文原文在 `StringResources.resx` 和各插件的 `string-resources.json` 中。

不必完成整种语言，只审阅几条文本的拉取请求也有帮助。再次打开项目时，翻译器会回到上次的语言、筛选和文本。

### 如果你不用 Git {#if-you-do-not-use-git}

*还没有试过：在 IDE 中打开解压后的项目。用这种方式编译是成功的。*

我们推荐使用 Git 和拉取请求：这样能准确看到你改了什么，你的名字也会留在历史记录里。如果你不用 Git，也可以把文件发给我们：

1. 第 1 步改为下载[源代码的 ZIP 文件](https://github.com/lextudio/OpenDevelop/archive/refs/heads/master.zip)并解压。
2. 完成第 2 到第 7 步。
3. 把你的语言的翻译文件压缩成 ZIP 文件。GitHub 不接受直接上传 `.xlf` 文件。
4. 在[你的语言对应的 issue](https://github.com/lextudio/OpenDevelop/issues?q=is%3Aissue+label%3Afeature%3Alocalization+%22Translation+feedback%22) 中发表评论，附上这个 ZIP 文件，并写明你是哪一天下载源代码的。我们会替你合并改动。

下载源代码后请尽早把文件发来。间隔越久，期间变动的文本就越多。

## 找到要处理的内容 {#find-what-to-work-on}

- **从这里开始**只显示用户最常看到的文本，例如主菜单和起始页，适合第一轮。
- **隐藏已审阅**会略去已经完成的文本，可以与其他筛选一起使用。
- 第一个框只显示一部分文本，例如没有译文的或有问题的。
- 第一个框中的**未审阅**只显示还没有人检查过的译文。
- 第二个框只显示一个文件的文本。
- **参照语言**在原文旁边显示另一种语言。

## 判断译文是否合适 {#see-whether-a-translation-fits}

短文本往往有几种译法。列表下方的内容可以帮助你判断：

- **出现位置**列出这条文本在程序中的位置，最多三处。
- 菜单中的文本会显示在它所在的菜单里，周围的菜单项也显示译文。同一菜单中重复的访问键会标出。单击菜单项可以转到它的文本。
- 关系图显示相关的文本：原文相同或相似、包含同一术语，或属于同一区域。将鼠标指向卡片可以查看关联原因，单击就转到那一条。工具栏中的箭头可以返回。**显示为关系图**按钮在关系图和列表之间切换。

对某条文本没有内容可显示的部分会自动隐藏。工具栏中的**所选条目的详细信息**按钮可以隐藏或显示整个部分。

有些文本带有访问键（例如 `&Open`）或占位符（例如 `{0}`）。将鼠标停在原文或译文的框上，可以看到该如何处理。

## 查看译文由谁翻译、由谁检查 {#see-who-translated-a-text-and-who-checked-it}

**状态**列显示每条文本进行到了哪一步，也就是还要做什么：

| 状态 | 要做什么 |
|---|---|
| **未翻译** | 写出译文。 |
| **待确认** | 对照原文并修正译文，例如原文已经改动。 |
| **待审阅** | 阅读译文，必要时修正。 |
| **部分审阅** | 同上。这条文本来自一个拉取请求，而审阅者只检查了其中一部分。 |
| **已审阅** | 无需操作。译文修改后需要重新审阅。 |

前四种状态处理完后，按 Ctrl+Enter。单击列标题**状态**可以排序，需要处理的文本排在前面。

将鼠标停在状态上，会以小流程图显示这些步骤。图中标出当前的一步，并在有记录时写明译者和审阅者，以及下一步要做什么。

选择工具栏中的**显示所有列**，会分列显示翻译文件中的记录。其中两列说明一条译文有多可靠：

| 列 | 含义 |
|---|---|
| **来源** | 译文由谁完成：人的姓名，或 AI 工具的名称。**未知**表示没有记录能说明是谁翻译的。型号不明的 AI 工具也会注明是 AI。 |
| **审阅** | 是否有人检查过：**未审阅**、**部分审阅**或**已审阅**，并附审阅者的姓名。 |

AI 翻译的内容始终会注明。在有人读过并标记之前，它一般都是**待审阅**。

例外情况：有些文本显示**已审阅**，但没有审阅者姓名。它们与微软对同一选项、命令或属性的译文相同，选中这条文本后，它的说明中有对应的链接。

原文改动后，译文需要重新检查。

## 使用翻译文件 {#work-with-the-translation-files}

译者为每种语言编辑一个文件，例如项目文件夹中的 `xliff/fr.xlf`。它包含程序所有文件的文本，还记录那些文件无法保存的信息：来源、审阅和说明。程序不读取它，而是读取自己的 `.resx` 和 `string-resources.json` 文件，这些文件由翻译文件写出。

在 OpenDevelop 自己的项目中，它们由编译生成，仓库里只有翻译文件。如果你为 OpenDevelop 添加了英文文本，请在**项目**面板中右键单击该项目，选择**更新翻译文件**，并把改动过的 `.xlf` 文件一起提交。

翻译文件采用标准格式 XLIFF 2.1，因此能读取 XLIFF 2.1 的翻译工具也可以编辑它们。这样改过的文本来源为**未知**，并且在有人于翻译器中标记之前算作**未审阅**。

## 使用相同的术语 {#use-the-same-terms}

术语在右侧。每个术语有一个首选译法，还可以有其他允许的译法、词形，以及禁用的译法。

- 选择一条文本，可以看到其中的术语。
- 选择一个术语，再选择筛选按钮，可以看到所有用到它的文本。列表还会显示其中有多少条没有遵循这个术语。
- 更改术语的首选译法后，翻译器会列出仍使用旧译法的文本，并在旁边显示新文本。取消勾选不想改的，再选择**替换所选项**。
- 对于有词尾变化的语言，例如俄语或芬兰语，把单词中不变的部分填为词形。

术语保存在 TBX 文件中，这是其他翻译工具也能读取的标准格式。导入按钮可以从另一个 TBX 文件中取得你的文本用到的术语。

## 为自己的应用创建项目 {#make-a-project-for-your-own-app}

选择**文件 > 新建 > 解决方案**，再选择 **Translation Project**。`.transproj` 文件写明要翻译哪些文件：

```xml
<ItemGroup>
  <TranslationSource Include="**/*.resx" Exclude="**/bin/**;**/obj/**" />
</ItemGroup>
```

这里写的是原文文件。译文文件（例如 `Text.resx` 对应的 `Text.fr.resx`）按名称查找，缺少的文件会在写入第一条译文时创建。`<Languages>` 列出语言，例如 `de;fr`；留空时使用文件已有的语言。

`<XliffFolder>` 指定翻译文件所在的文件夹。新建的项目已经包含它；较旧的项目需要在 `<PropertyGroup>` 中加入这一行：

```xml
<XliffFolder>xliff</XliffFolder>
```

没有这一行，项目就没有翻译文件，翻译器也不会显示译文由谁翻译、由谁检查。

### 让两种文件保持一致 {#keep-both-kinds-of-files-the-same}

在用模板创建的项目中，翻译文件和程序的文件都要放进仓库。在翻译器中保存一种语言时，两者都会写入。需要手动操作时，在**项目**面板中右键单击该项目：

- **更新翻译文件**：取得程序文件中新增、更改和删除的文本，例如在拉取新提交之后使用。
- **写入程序文件**：根据翻译文件写出程序的文件，例如在用其他工具编辑 `.xlf` 文件之后使用。

如果同一条译文在两处都有改动，会保留程序文件中的文本，并需要重新检查；另一条在这条文本的说明中。

### 只保留翻译文件 {#keep-only-the-translation-files}

使用 [LeXtudio.Translation.Sdk](https://www.nuget.org/packages/LeXtudio.Translation.Sdk) 包时，其他语言的 `.resx` 文件由编译生成，与 OpenDevelop 自己的项目一样，仓库里只需要 `.xlf` 文件。这个包目前是预览版。**Translation Project** 模板没有使用它，需要手动修改项目：

1. 如果程序已经有译文，先选择**更新翻译文件**，让 `.xlf` 文件包含全部译文。提交 `.xlf` 文件，然后删除其他语言的旧文件，例如 `Texts.fr.resx`。如果保留它们，每种语言就会出现两次，程序的编译会因错误 MSB3577 而停止。
2. 在 `.transproj` 文件的第一行写明 SDK 及其版本，并列出语言。下面的示例位于 `translations` 文件夹，与程序的 `App` 文件夹并列：

   ```xml
   <Project Sdk="LeXtudio.Translation.Sdk/0.1.0-preview.12.1">
     <PropertyGroup>
       <Languages>de;fr</Languages>
       <TranslationRoot>..</TranslationRoot>
     </PropertyGroup>
     <ItemGroup>
       <TranslationSource Include="../App/Resources/*.resx" />
     </ItemGroup>
   </Project>
   ```

   `<TranslationRoot>` 是一个文件夹，所有原文文件都在它下面。
3. 在程序的项目文件中加入这个目标。`Link` 中的文件夹就是原文 `.resx` 文件所在的文件夹：

   ```xml
   <Target Name="AddTranslations" BeforeTargets="AssignTargetPaths">
     <MSBuild Projects="../translations/App.transproj" RemoveProperties="TargetFramework;RuntimeIdentifier;OutputPath">
       <Output TaskParameter="TargetOutputs" ItemName="Translation" />
     </MSBuild>
     <ItemGroup>
       <EmbeddedResource Include="@(Translation)" Link="Resources\%(Filename)%(Extension)" />
     </ItemGroup>
   </Target>
   ```

4. 编译程序，确认它能显示译文。编译会把其他语言的文件写到翻译项目文件夹的 `obj/culture` 下面。

OpenDevelop 自带这个 SDK。`dotnet build` 从 nuget.org 获取它，并且需要 .NET 10 或更高版本。

### 使用另一个项目的术语 {#use-the-terms-of-another-project}

扩展应当与它所扩展的程序用词一致。使用这个 SDK 时，扩展的翻译项目可以引用程序的翻译项目：

```xml
<ItemGroup>
  <ProjectReference Include="../../App/translations/App.transproj" />
</ItemGroup>
```

- 被引用项目的术语在这里同样有效，但只能在那个项目中修改。
- 一个术语只属于一个项目。如果两边的列表中有同一个词，编译会以错误 LXTR005 停止，并指出是哪个词。请从自己的列表中删除它。
- 不写 `<Languages>` 时，项目使用被引用项目的语言。
- 被引用项目的文本仍留在那个项目中，不在这里编译，也不计入数量。

这需要 0.1.0-preview.12.1 或更高版本的 SDK。
