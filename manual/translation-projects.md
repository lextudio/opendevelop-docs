# Translate many files together

A translation project puts all files with texts into one work area. You see every text of a language in one list, with the
file it is in, and the same terms are used everywhere. OpenDevelop itself is translated with one. To edit a single file, see
[Translate .resx files](translator.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Translate a program](walkthroughs/translate-a-program.md).
<!-- /walkthroughs -->

## Translate OpenDevelop {#translate-opendevelop}

1. Get the source code: clone `https://github.com/lextudio/OpenDevelop`.
2. Choose **File > Open > Project/Solution** and open `translations/OpenDevelop.transproj` in it. You do not need to build
   OpenDevelop.
3. A tab lists the languages and the files, and how far each one is. If it does not open by itself, right-click the project in the
   **Projects** pad and choose **Translate**.
4. Choose **Open** beside your language.
5. Check your name above the list, in the box with the picture of a person. It comes from your GitHub account when you are signed in, or else from
   your Git settings, and you can type another one. It is written into the translation files with what you translate or review, so
   everybody can read it.
6. Select a text and read the original and the translation in the two large boxes below the list. Correct the translation if it
   is wrong. Then press Ctrl+Enter, or choose **Reviewed, next**: it marks the text as reviewed and goes to the next one. To leave a
   text for somebody else, press Ctrl+Shift+Enter or choose **Skip**.
7. Save with **File > Save All**. This writes the translation file of your language, such as `translations/xliff/fr.xlf`.
8. Commit this file with Git, and `translations/OpenDevelop.tbx` if you changed terms, and open a pull request.

The files that OpenDevelop reads are made from the translation files when it is built, so there is nothing else to change. The
English texts are in `StringResources.resx` and in the `string-resources.json` files of the add-ins.

You do not have to finish a language. A pull request with a few reviewed texts helps too. When you open the project again, the
Translator shows the language, the filters and the text where you stopped.

### If you do not use Git {#if-you-do-not-use-git}

*Not tried yet: opening the project from an extracted ZIP file in the IDE. Building it that way worked.*

Git and a pull request are the way that we recommend: we see exactly what you changed, and your name is in the history. If you
do not use Git, you can send the file instead:

1. In place of step 1, download the [source code as a ZIP file](https://github.com/lextudio/OpenDevelop/archive/refs/heads/master.zip) and extract it.
2. Do steps 2 to 7.
3. Put the translation file of your language into a ZIP file. GitHub does not accept `.xlf` files as they are.
4. Attach the ZIP file to a comment in the [issue of your language](https://github.com/lextudio/OpenDevelop/issues?q=is%3Aissue+label%3Afeature%3Alocalization+%22Translation+feedback%22),
   and say on which day you downloaded the source code. We add your changes for you.

Send the file soon after you downloaded the source code. The longer you wait, the more texts have changed in the meantime.

## Find what to work on {#find-what-to-work-on}

- **Start here** shows only the texts that users see most, such as the main menu and the Start Page. It is a good first round.
- **Hide reviewed** leaves out what is done. It works together with the other filters.
- The first box shows only some of the texts, such as those without a translation or with a problem.
- **Not reviewed** in the first box shows the translations that nobody has checked yet.
- The second box shows only the texts of one file.
- **Reference language** shows another language beside the original.

## See whether a translation fits {#see-whether-a-translation-fits}

A short text can often be translated in several ways. Below the list you see what helps to decide:

- **Where it appears** names the places of the text in the program, up to three.
- A text of a menu is shown in its menu, with the translations of the items around it. An access key that the menu has more than
  once is marked. Click an item to go to its text.
- A diagram shows related texts: those with the same or a similar original, with the same term, or from the same area. Point at a
  card to see how it is related, and click it to go there. The arrow in the toolbar goes back. The button **Show as diagram**
  switches between the diagram and a list.

A part that has nothing to show for a text is hidden. The button **Details of the selected entry** in the toolbar hides all of it
and shows it again.

Some texts have an access key, such as `&Open`, or a placeholder, such as `{0}`. Rest the mouse on the box of the original or of
the translation to read what to do with it.

## See who translated a text, and who checked it {#see-who-translated-a-text-and-who-checked-it}

The column **State** shows how far each text has come, and so what there is to do:

| State | What to do |
|---|---|
| **Untranslated** | Write the translation. |
| **Needs checking** | Compare the translation with the original and correct it, for example because the original text has changed. |
| **To review** | Read the translation, and correct it if necessary. |
| **Partly reviewed** | The same. The text came with a pull request of which a person checked only a part. |
| **Reviewed** | Nothing. If you change the translation, it has to be reviewed again. |

After each of the first four, press Ctrl+Enter. Click the heading **State** to sort the list, with the texts that need work first.

Rest the mouse on a state to see these steps as a small diagram. It marks the present step and names who translated and who
reviewed the text, as far as that is known, and what to do next.

**Show all columns** in the toolbar shows what the translation file records, in separate columns. Two of them tell you how far you
can trust a translation:

| Column | What it says |
|---|---|
| **Origin** | Who made the translation: the name of a person, or the name of an AI tool. **Unknown** means that nothing shows who made it. An AI tool whose model is not known is named as such. |
| **Review** | Whether a person has checked it: **Not reviewed**, **Partly reviewed** or **Reviewed**, with the name of the reviewer. |

A translation by AI is always named as one. It normally stays **To review** until a person has read it and marked it.

The exception: some texts are **Reviewed** without the name of a reviewer. They are the same as Microsoft's translation of the same option,
command or property, and the note of the selected text has the link to it.

When the original text changes, its translation has to be checked again.

## Work with the translation files {#work-with-the-translation-files}

Translators work on one file for each language, such as `xliff/fr.xlf` in the folder of the project. It has the texts of all
files of the program, and also what those files cannot hold: the origin, the review and notes. The program does not read it.
It reads its own `.resx` and `string-resources.json` files, which are written from the translation file.

In OpenDevelop's own project the build writes them, and only the translation files are in the repository. If you add an English text to OpenDevelop, right-click
the project in the **Projects** pad, choose **Update Translation Files**, and commit the changed `.xlf` files with it.

The translation files are XLIFF 2.1, a standard format, so a translation tool that reads XLIFF 2.1 can edit them too.
The origin of a text changed that way is **Unknown**, and it
counts as **Not reviewed** until somebody marks it in the Translator.

## Use the same terms {#use-the-same-terms}

The terms are on the right. Each has a preferred translation, and may have others that are allowed, forms of the word, and
translations that must not be used.

- Select a text to see the terms in it.
- Select a term and choose the filter button to see all texts that use it. The list also says how many of them do not follow
  the term.
- Change the preferred translation of a term, and the Translator lists the texts that have the old one, with the new text beside
  it. Clear the box of those to leave alone, and choose **Replace selected**.
- For a language with endings, such as Russian or Finnish, enter the part of the word that never changes as a word form.

The terms are in a TBX file, a standard format that other translation tools read too. The import button takes over the
terms of another TBX file that your texts use.

## Make a project for your own app {#make-a-project-for-your-own-app}

Choose **File > New > Solution** and pick **Translation Project**. The `.transproj` file names the files to translate:

```xml
<ItemGroup>
  <TranslationSource Include="**/*.resx" Exclude="**/bin/**;**/obj/**" />
</ItemGroup>
```

It names the files with the original texts. The translations, such as `Text.fr.resx` for `Text.resx`, are found by
their names, and a file that is missing is made with its first translation. `<Languages>` lists the languages, such as
`de;fr`. When it is empty, the project has the languages that its files have.

`<XliffFolder>` names the folder of the translation files. A new project has it. Add this line to a `<PropertyGroup>` of an
older one:

```xml
<XliffFolder>xliff</XliffFolder>
```

Without it the project has no translation files, and the Translator does not show who translated and who checked a text.

### Keep both kinds of files the same {#keep-both-kinds-of-files-the-same}

In a project from the template, put the translation files and the files of the program into the repository. Saving a language in
the Translator writes both. To do it by hand, right-click the project in the **Projects** pad:

- **Update Translation Files** takes over texts that were added, changed or removed in the files of the program, for example after you pulled new commits.
- **Write Program Files** writes the files of the program from the translation files, for example after you edited an `.xlf` file with another tool.

If a translation was changed in both places, the text of the program's file is kept and has to be checked again. The other one is in the note of the text.

### Keep only the translation files {#keep-only-the-translation-files}

With the [LeXtudio.Translation.Sdk](https://www.nuget.org/packages/LeXtudio.Translation.Sdk) package, the build makes
the `.resx` files of the other languages, as in OpenDevelop's own project. Only the `.xlf` files are then in the repository. The
package is a preview version. The **Translation Project** template does not use it, so change the project by hand:

1. If your program already has translations, choose **Update Translation Files** first, so that the `.xlf` files have all of them.
   Commit the `.xlf` files, then delete the old files of the other languages, such as `Texts.fr.resx`. If they stay, the
   build of the program stops with error MSB3577, because each language is there twice.
2. Name the SDK and its version in the first line of the `.transproj` file, and list the languages. This example is in a
   `translations` folder beside the `App` folder of the program:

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

   `<TranslationRoot>` is a folder that has all files with original texts below it.
3. Add this target to the project file of the program. The folder in `Link` is the one that has the original `.resx` file:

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

4. Build the program, and check that it shows the translations. The build writes the files of the other languages below
   `obj/culture` in the folder of the translation project.

OpenDevelop has the SDK in it. `dotnet build` takes it from nuget.org, and needs .NET 10 or later.

### Use the terms of another project {#use-the-terms-of-another-project}

An extension should use the same words as the program that it extends. With the SDK, its translation project can refer to the one
of the program:

```xml
<ItemGroup>
  <ProjectReference Include="../../App/translations/App.transproj" />
</ItemGroup>
```

- The terms of the other project count here too. They can only be changed there.
- A term belongs to one project only. If a word is in both lists, the build stops with error LXTR005, which names it. Remove it from
  your own list.
- Without `<Languages>`, the project has the languages of the other one.
- The texts of the other project stay there. They are neither built nor counted here.

This needs version 0.1.0-preview.12.1 of the SDK or a later one.
