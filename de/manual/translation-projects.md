# Viele Dateien gemeinsam übersetzen

Ein Übersetzungsprojekt fasst alle Dateien mit Texten in einem Arbeitsbereich zusammen. Sie sehen jeden Text einer Sprache in einer Liste, mit der Datei, in der er steht, und überall werden dieselben Begriffe verwendet. OpenDevelop selbst wird mit einem solchen übersetzt. Um eine einzelne Datei zu bearbeiten, siehe [.resx-Dateien übersetzen](translator.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Um den Schritten in der IDE zu folgen, verwenden Sie eine Einführung: [Ein Programm übersetzen](walkthroughs/translate-a-program.md).
<!-- /walkthroughs -->

## OpenDevelop übersetzen {#translate-opendevelop}

1. Holen Sie den Quellcode: Klonen Sie `https://github.com/lextudio/OpenDevelop`.
2. Wählen Sie **Datei > Öffnen > Projekt/Projektmappe** und öffnen Sie darin `translations/OpenDevelop.transproj`. Sie müssen OpenDevelop nicht erstellen.
3. Eine Registerkarte listet die Sprachen und die Dateien auf und wie weit jede ist. Öffnet sie sich nicht von selbst, klicken Sie im Bereich **Projekte** mit der rechten Maustaste auf das Projekt und wählen **Übersetzen**.
4. Wählen Sie neben Ihrer Sprache **Öffnen**.
5. Prüfen Sie Ihren Namen über der Liste, im Feld mit dem Bild einer Person. Er stammt aus Ihrem GitHub-Konto, wenn Sie angemeldet sind, andernfalls aus Ihren Git-Einstellungen, und Sie können einen anderen eingeben. Er wird zusammen mit dem, was Sie übersetzen oder prüfen, in die Übersetzungsdateien geschrieben, sodass ihn jeder lesen kann.
6. Wählen Sie einen Text aus und lesen Sie Original und Übersetzung in den beiden großen Feldern unter der Liste. Korrigieren Sie die Übersetzung, wenn sie falsch ist. Drücken Sie dann Strg+Enter oder wählen Sie **Geprüft, weiter**: Das markiert den Text als geprüft und geht zum nächsten. Um einen Text jemand anderem zu überlassen, drücken Sie Strg+Umschalt+Enter oder wählen **Überspringen**.
7. Speichern Sie mit **Datei > Alles speichern**. Das schreibt die Übersetzungsdatei Ihrer Sprache, etwa `translations/xliff/fr.xlf`.
8. Committen Sie diese Datei mit Git und `translations/OpenDevelop.tbx`, falls Sie Begriffe geändert haben, und öffnen Sie einen Pull Request.

Die Dateien, die OpenDevelop liest, werden beim Erstellen aus den Übersetzungsdateien erzeugt, sodass nichts weiter zu ändern ist. Die englischen Texte stehen in `StringResources.resx` und in den Dateien `string-resources.json` der Add-Ins.

Sie müssen eine Sprache nicht abschließen. Ein Pull Request mit ein paar geprüften Texten hilft auch. Wenn Sie das Projekt erneut öffnen, zeigt der Übersetzer die Sprache, die Filter und den Text, bei dem Sie aufgehört haben.

### Wenn Sie Git nicht verwenden {#if-you-do-not-use-git}

*Noch nicht ausprobiert: das Öffnen des Projekts aus einer entpackten ZIP-Datei in der IDE. Das Erstellen auf diese Weise funktionierte.*

Git und ein Pull Request sind der Weg, den wir empfehlen: Wir sehen genau, was Sie geändert haben, und Ihr Name steht im Verlauf. Wenn Sie Git nicht verwenden, können Sie stattdessen die Datei schicken:

1. Laden Sie anstelle von Schritt 1 den [Quellcode als ZIP-Datei](https://github.com/lextudio/OpenDevelop/archive/refs/heads/master.zip) herunter und entpacken Sie ihn.
2. Führen Sie die Schritte 2 bis 7 aus.
3. Packen Sie die Übersetzungsdatei Ihrer Sprache in eine ZIP-Datei. GitHub akzeptiert `.xlf`-Dateien nicht unverändert.
4. Hängen Sie die ZIP-Datei an einen Kommentar im [Issue Ihrer Sprache](https://github.com/lextudio/OpenDevelop/issues?q=is%3Aissue+label%3Afeature%3Alocalization+%22Translation+feedback%22) an und nennen Sie den Tag, an dem Sie den Quellcode heruntergeladen haben. Wir fügen Ihre Änderungen für Sie ein.

Senden Sie die Datei bald nach dem Herunterladen des Quellcodes. Je länger Sie warten, desto mehr Texte haben sich inzwischen geändert.

## Finden, woran Sie arbeiten {#find-what-to-work-on}

- **Hier beginnen** zeigt nur die Texte, die Benutzer am häufigsten sehen, etwa das Hauptmenü und die Startseite. Das ist eine gute erste Runde.
- **Geprüfte ausblenden** lässt weg, was erledigt ist. Es wirkt zusammen mit den anderen Filtern.
- Das erste Feld zeigt nur einige der Texte, etwa die ohne Übersetzung oder mit einem Problem.
- **Nicht geprüft** im ersten Feld zeigt die Übersetzungen, die noch niemand geprüft hat.
- Das zweite Feld zeigt nur die Texte einer Datei.
- **Referenzsprache** zeigt eine weitere Sprache neben dem Original.

## Sehen, ob eine Übersetzung passt {#see-whether-a-translation-fits}

Ein kurzer Text kann oft auf mehrere Arten übersetzt werden. Unter der Liste sehen Sie, was bei der Entscheidung hilft:

- **Wo er erscheint** nennt die Stellen des Textes im Programm, bis zu drei.
- Ein Text eines Menüs wird in seinem Menü angezeigt, mit den Übersetzungen der Einträge um ihn herum. Ein Zugriffsschlüssel, den das Menü mehr als einmal hat, ist markiert. Klicken Sie auf einen Eintrag, um zu seinem Text zu gehen.
- Ein Diagramm zeigt verwandte Texte: die mit demselben oder einem ähnlichen Original, mit demselben Begriff oder aus demselben Bereich. Zeigen Sie auf eine Karte, um zu sehen, wie sie verwandt ist, und klicken Sie darauf, um dorthin zu gehen. Der Pfeil in der Symbolleiste geht zurück. Die Schaltfläche **Als Diagramm anzeigen** wechselt zwischen dem Diagramm und einer Liste.

Ein Teil, der zu einem Text nichts anzuzeigen hat, ist ausgeblendet. Die Schaltfläche **Details des ausgewählten Eintrags** in der Symbolleiste blendet alles aus und zeigt es wieder an.

Manche Texte haben einen Zugriffsschlüssel, etwa `&Open`, oder einen Platzhalter, etwa `{0}`. Lassen Sie die Maus auf dem Feld des Originals oder der Übersetzung ruhen, um zu lesen, was damit zu tun ist.

## Sehen, wer einen Text übersetzt und wer ihn geprüft hat {#see-who-translated-a-text-and-who-checked-it}

Die Spalte **Status** zeigt, wie weit jeder Text gekommen ist und was also zu tun ist:

| Status | Was zu tun ist |
|---|---|
| **Nicht übersetzt** | Schreiben Sie die Übersetzung. |
| **Ungeprüft** | Vergleichen Sie die Übersetzung mit dem Original und korrigieren Sie sie, zum Beispiel weil sich der Originaltext geändert hat. |
| **Zu prüfen** | Lesen Sie die Übersetzung und korrigieren Sie sie bei Bedarf. |
| **Teilweise geprüft** | Dasselbe. Der Text kam mit einem Pull Request, von dem eine Person nur einen Teil geprüft hat. |
| **Geprüft** | Nichts. Wenn Sie die Übersetzung ändern, muss sie erneut geprüft werden. |

Drücken Sie nach jedem der ersten vier Strg+Enter. Klicken Sie auf die Überschrift **Status**, um die Liste zu sortieren, mit den Texten, die Arbeit brauchen, zuerst.

Lassen Sie die Maus auf einem Status ruhen, um diese Schritte als kleines Diagramm zu sehen. Es markiert den gegenwärtigen Schritt und nennt, soweit bekannt, wer den Text übersetzt und wer ihn geprüft hat und was als Nächstes zu tun ist.

**Alle Spalten anzeigen** in der Symbolleiste zeigt in eigenen Spalten, was die Übersetzungsdatei festhält. Zwei davon sagen Ihnen, wie sehr Sie einer Übersetzung vertrauen können:

| Spalte | Was sie sagt |
|---|---|
| **Herkunft** | Wer die Übersetzung erstellt hat: der Name einer Person oder der Name eines KI-Werkzeugs. **Unbekannt** bedeutet, dass nichts zeigt, wer sie erstellt hat. Ein KI-Werkzeug, dessen Modell nicht bekannt ist, wird als solches genannt. |
| **Prüfung** | Ob eine Person sie geprüft hat: **Nicht geprüft**, **Teilweise geprüft** oder **Geprüft**, mit dem Namen der prüfenden Person. |

Eine Übersetzung durch KI wird immer als solche benannt. Sie bleibt normalerweise **Zu prüfen**, bis eine Person sie gelesen und markiert hat.

Die Ausnahme: Einige Texte sind **Geprüft** ohne den Namen einer prüfenden Person. Sie entsprechen Microsofts Übersetzung derselben Option, desselben Befehls oder derselben Eigenschaft, und die Notiz des ausgewählten Textes enthält den Link dazu.

Wenn sich der Originaltext ändert, muss seine Übersetzung erneut geprüft werden.

## Mit den Übersetzungsdateien arbeiten {#work-with-the-translation-files}

Übersetzende arbeiten an einer Datei je Sprache, etwa `xliff/fr.xlf` im Ordner des Projekts. Sie enthält die Texte aller Dateien des Programms und auch das, was diese Dateien nicht fassen können: die Herkunft, die Prüfung und Notizen. Das Programm liest sie nicht. Es liest seine eigenen Dateien `.resx` und `string-resources.json`, die aus der Übersetzungsdatei geschrieben werden.

In OpenDevelops eigenem Projekt schreibt der Build sie, und nur die Übersetzungsdateien sind im Repository. Wenn Sie OpenDevelop einen englischen Text hinzufügen, klicken Sie im Bereich **Projekte** mit der rechten Maustaste auf das Projekt, wählen **Übersetzungsdateien aktualisieren** und committen die geänderten `.xlf`-Dateien mit.

Die Übersetzungsdateien sind XLIFF 2.1, ein Standardformat, sodass auch ein Übersetzungswerkzeug, das XLIFF 2.1 liest, sie bearbeiten kann. Die Herkunft eines so geänderten Textes ist **Unbekannt**, und er gilt als **Nicht geprüft**, bis jemand ihn im Übersetzer markiert.

## Dieselben Begriffe verwenden {#use-the-same-terms}

Die Begriffe stehen rechts. Jeder hat eine bevorzugte Übersetzung und kann weitere erlaubte, Wortformen und Übersetzungen haben, die nicht verwendet werden dürfen.

- Wählen Sie einen Text aus, um die Begriffe darin zu sehen.
- Wählen Sie einen Begriff aus und dann die Filterschaltfläche, um alle Texte zu sehen, die ihn verwenden. Die Liste sagt auch, wie viele davon dem Begriff nicht folgen.
- Ändern Sie die bevorzugte Übersetzung eines Begriffs, und der Übersetzer listet die Texte mit der alten auf, mit dem neuen Text daneben. Deaktivieren Sie das Kästchen bei denen, die unverändert bleiben sollen, und wählen Sie **Ausgewählte ersetzen**.
- Geben Sie für eine Sprache mit Endungen, etwa Russisch oder Finnisch, den Teil des Wortes, der sich nie ändert, als Wortform ein.

Die Begriffe stehen in einer TBX-Datei, einem Standardformat, das auch andere Übersetzungswerkzeuge lesen. Die Importschaltfläche übernimmt die Begriffe einer anderen TBX-Datei, die Ihre Texte verwenden.

## Ein Projekt für Ihre eigene App anlegen {#make-a-project-for-your-own-app}

Wählen Sie **Datei > Neu > Projektmappe** und dann **Translation Project**. Die Datei `.transproj` nennt die zu übersetzenden Dateien:

```xml
<ItemGroup>
  <TranslationSource Include="**/*.resx" Exclude="**/bin/**;**/obj/**" />
</ItemGroup>
```

Sie nennt die Dateien mit den Originaltexten. Die Übersetzungen, etwa `Text.fr.resx` zu `Text.resx`, werden an ihren Namen erkannt, und eine fehlende Datei wird mit ihrer ersten Übersetzung angelegt. `<Languages>` listet die Sprachen auf, etwa `de;fr`. Ist es leer, hat das Projekt die Sprachen, die seine Dateien haben.

`<XliffFolder>` nennt den Ordner der Übersetzungsdateien. Ein neues Projekt hat ihn. Fügen Sie diese Zeile einer `<PropertyGroup>` eines älteren Projekts hinzu:

```xml
<XliffFolder>xliff</XliffFolder>
```

Ohne sie hat das Projekt keine Übersetzungsdateien, und der Übersetzer zeigt nicht an, wer einen Text übersetzt und wer ihn geprüft hat.

### Beide Arten von Dateien gleich halten {#keep-both-kinds-of-files-the-same}

Legen Sie in einem Projekt aus der Vorlage die Übersetzungsdateien und die Dateien des Programms in das Repository. Das Speichern einer Sprache im Übersetzer schreibt beide. Um es von Hand zu tun, klicken Sie im Bereich **Projekte** mit der rechten Maustaste auf das Projekt:

- **Übersetzungsdateien aktualisieren** übernimmt Texte, die in den Dateien des Programms hinzugefügt, geändert oder entfernt wurden, zum Beispiel nachdem Sie neue Commits gepullt haben.
- **Programmdateien schreiben** schreibt die Dateien des Programms aus den Übersetzungsdateien, zum Beispiel nachdem Sie eine `.xlf`-Datei mit einem anderen Werkzeug bearbeitet haben.

Wurde eine Übersetzung an beiden Stellen geändert, wird der Text der Programmdatei behalten und muss erneut geprüft werden. Der andere steht in der Notiz des Textes.

### Nur die Übersetzungsdateien behalten {#keep-only-the-translation-files}

Mit dem Paket [LeXtudio.Translation.Sdk](https://www.nuget.org/packages/LeXtudio.Translation.Sdk) erzeugt der Build die `.resx`-Dateien der anderen Sprachen, wie in OpenDevelops eigenem Projekt. Dann sind nur die `.xlf`-Dateien im Repository. Das Paket ist eine Vorschauversion. Die Vorlage **Translation Project** verwendet es nicht, ändern Sie das Projekt also von Hand:

1. Hat Ihr Programm bereits Übersetzungen, wählen Sie zuerst **Übersetzungsdateien aktualisieren**, damit die `.xlf`-Dateien alle enthalten. Committen Sie die `.xlf`-Dateien und löschen Sie dann die alten Dateien der anderen Sprachen, etwa `Texts.fr.resx`. Bleiben sie, bricht der Build des Programms mit dem Fehler MSB3577 ab, weil jede Sprache zweimal vorhanden ist.
2. Nennen Sie das SDK und seine Version in der ersten Zeile der Datei `.transproj` und listen Sie die Sprachen auf. Dieses Beispiel liegt in einem Ordner `translations` neben dem Ordner `App` des Programms:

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

   `<TranslationRoot>` ist ein Ordner, unterhalb dessen alle Dateien mit Originaltexten liegen.
3. Fügen Sie der Projektdatei des Programms dieses Target hinzu. Der Ordner in `Link` ist der, der die originale `.resx`-Datei enthält:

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

4. Erstellen Sie das Programm und prüfen Sie, ob es die Übersetzungen anzeigt. Der Build schreibt die Dateien der anderen Sprachen unter `obj/culture` in den Ordner des Übersetzungsprojekts.

OpenDevelop bringt das SDK mit. `dotnet build` holt es von nuget.org und braucht .NET 10 oder neuer.

### Die Begriffe eines anderen Projekts verwenden {#use-the-terms-of-another-project}

Eine Erweiterung sollte dieselben Wörter verwenden wie das Programm, das sie erweitert. Mit dem SDK kann ihr Übersetzungsprojekt auf das des Programms verweisen:

```xml
<ItemGroup>
  <ProjectReference Include="../../App/translations/App.transproj" />
</ItemGroup>
```

- Die Begriffe des anderen Projekts gelten auch hier. Geändert werden können sie nur dort.
- Ein Begriff gehört nur zu einem Projekt. Steht ein Wort in beiden Listen, bricht der Build mit dem Fehler LXTR005 ab, der es nennt. Entfernen Sie es aus Ihrer eigenen Liste.
- Ohne `<Languages>` hat das Projekt die Sprachen des anderen.
- Die Texte des anderen Projekts bleiben dort. Sie werden hier weder erstellt noch gezählt.

Dies braucht Version 0.1.0-preview.12.1 des SDK oder eine neuere.
