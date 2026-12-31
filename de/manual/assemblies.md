# Eine Assembly ohne Quellcode lesen {#browse-an-assembly}

<a id="浏览程序集"></a><a id="瀏覽組件"></a>

OpenDevelop zeigt ein kompiliertes .NET-Programm oder eine Bibliothek als C#-Code an. Nutzen Sie das, um zu sehen, wie eine Bibliothek funktioniert, die Sie verwenden, oder um in ein Programm zu schauen, das Sie erstellt haben. Der Decompiler ist die Engine von [ILSpy](https://github.com/icsharpcode/ILSpy).

Eine Assembly wird als schreibgeschütztes Projekt im Bereich **Projekte** geöffnet. Den Bereich **Assemblies** früherer Versionen gibt es nicht mehr. Für weitere Funktionen des Decompilers, etwa **Analysieren**, Metadatentabellen und Vergleichen, siehe [OpenDevelop als Ersatz für ILSpy verwenden](ilspy.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Um den Schritten in der IDE zu folgen, verwenden Sie eine Einführung: [In Code ohne Quelltext hineinsehen](walkthroughs/code-without-source.md).
<!-- /walkthroughs -->

## Eine Assembly öffnen {#open-an-assembly}

1. Wählen Sie **Datei > Öffnen > Assembly**.
2. Wählen Sie eine oder mehrere Dateien `.dll` oder `.exe`, ein NuGet-Paket (`.nupkg`) oder ein als einzelne Datei veröffentlichtes Programm.

Dafür brauchen Sie keine Projektmappe. Ist eine geöffnet, erscheint die Assembly neben ihren Projekten.

Ein Paket kann dieselbe Bibliothek für mehrere Versionen von .NET enthalten. OpenDevelop fragt dann, welche **Assemblies to open** sind, und die für das neueste .NET ist bereits ausgewählt. Wenn Sie zwei davon öffnen, haben beide im Bereich **Projekte** denselben Namen; die ersten Zeilen jeder Datei sagen, aus welcher sie stammt.

### Weitere Wege {#other-ways-in}

- **Datei > Öffnen > Aus laufendem Prozess öffnen** listet die .NET-Programme auf, die unter Ihrem Konto laufen. Wählen Sie eines aus, um seine Assemblys zu sehen, und fügen Sie dann die gewünschten hinzu oder wählen Sie **Einstiegsassembly hinzufügen**.
- **Datei > Öffnen > Assembly aus GAC öffnen** gibt es nur unter Windows.
- **Gehe zur Definition** auf einem Typ oder Member einer Bibliothek öffnet deren Code, wenn kein Quellcode vorhanden ist.
- Öffnen Sie beim Debuggen einen Rahmen ohne Quellcode. Siehe [Code ohne Quellcode debuggen](debugging.md#decompiled-code).

Die Assemblys, die Sie selbst geöffnet haben, werden beim nächsten Start wieder geöffnet. Die, die OpenDevelop für eine Definition geöffnet hat, nicht. Um eine zu schließen, klicken Sie im Bereich **Projekte** mit der rechten Maustaste darauf und wählen **Schließen**.

## Einen Typ oder Member finden {#find-a-type}

Klappen Sie die Assembly im Bereich **Projekte** auf, um ihre Namespaces zu sehen. Klappen Sie einen Namespace auf, um seine Typen zu sehen, und einen Typ, um seine Member zu sehen. Ein Typ hat außerdem **Base Types** und, wenn andere Typen von ihm ableiten können, **Derived Types**.

- Klicken Sie einmal auf einen Typ oder Member, um zu sehen, welche Datei seinen Code enthält. Der Ordner **Source** öffnet sich, und ein Rahmen markiert die Datei. Was Sie angeklickt haben, bleibt ausgewählt, und keine Datei wird geöffnet.
- Doppelklicken Sie auf einen Typ oder Member, um seinen Code an der richtigen Zeile zu öffnen.
- Klicken Sie mit der rechten Maustaste darauf und wählen Sie **Im Quellcode anzeigen**, um im Bereich zur Datei zu gelangen. Dasselbe Menü enthält **Analysieren**, **Decompile to new tab** und **Save Code**.

Der Ordner **Source** enthält alle C#-Dateien der Assembly, eine je Typ, und ist zunächst geschlossen. Die Datei, die Sie im Editor geöffnet haben, ist auch dort markiert.

<a id="the-toolbar"></a>

## Den Code lesen {#read-the-code}

Öffnen Sie einen Typ oder eine Datei unter **Source**. Ihre Registerkarte hat ein Schloss und **[decompiled]** hinter dem Namen. Sie können den Code lesen und kopieren, aber nicht ändern.

Die ersten Zeilen sagen, woher der Code stammt: die Assembly und ihre Version, die Datei oder das Paket sowie die Versionen der Decompiler-Engine und von OpenDevelop. Wenn die Assembly eine PDB hat, behalten lokale Variablen die Namen aus ihrem Quellcode.

- **Gehe zur Definition** und **Verweise suchen** funktionieren wie in Ihrem eigenen Code. **Verweise suchen** führt auch zwischen Ihrem Code und einer geöffneten Assembly hin und her.
- **Basissymbole suchen** und **Abgeleitete Symbole suchen** listen die Typen über und unter einem Typ auf.
- **Microsoft Docs durchsuchen** öffnet die Dokumentation eines .NET-Typs oder -Members in Ihrem Webbrowser.
- **IL anzeigen** öffnet den [IL-Code](ilspy.md#read-il) eines Typs oder einer Methode.

Diese Einträge befinden sich im Menü, das ein Rechtsklick auf einen Namen öffnet. Beim ersten Mal können dem Menü **Gehe zur Definition**, **Verweise suchen** und die beiden folgenden Einträge fehlen, weil OpenDevelop den Namen noch nachschlägt. Öffnen Sie das Menü erneut.

## Als Projekt speichern {#save-as-a-project}

Klicken Sie im Bereich **Projekte** mit der rechten Maustaste auf die Assembly, wählen Sie **Als C#-Projekt speichern** und dann einen Ordner. OpenDevelop legt darin einen Ordner mit dem Namen der Assembly an. Existiert dieser Ordner und ist nicht leer, wird nichts gespeichert. Um mehrere Assemblys zusammen zu speichern, wählen Sie sie aus und wählen **Als Projektmappe speichern**.

Eine Meldung sagt, wie viele Teile nicht dekompiliert werden konnten. Auch Ressourcen werden gespeichert, und kompiliertes XAML wird wieder zu `.xaml`-Dateien.

Der gespeicherte Code ist ein Ausgangspunkt und lässt sich möglicherweise nicht ohne Änderungen erstellen. Das Projekt einer .NET Standard-Bibliothek kann auf Dateien der .NET-Laufzeit auf Ihrem Computer verweisen. Wenn es sich nicht erstellen lässt, ersetzen Sie diese Verweise durch die NuGet-Pakete, die die Bibliothek verwendet.
<!-- RECHECK in 6.0.0: task 479, Serilog 4.4.2 (netstandard2.0). Remove the last two sentences when it builds. -->

## Optionen {#options}

**Extras > Optionen > Decompiler** legt die C#-Version und den Stil des Codes fest. Nach **OK** werden die geöffneten Assemblys erneut dekompiliert. Siehe [die Optionen des Decompilers](ilspy.md#options).

Deaktivieren Sie **Code ohne Symbole beim Debuggen dekompilieren**, wenn Sie während einer Debugsitzung keinen dekompilierten Code möchten.

## Ausprobiert und nicht ausprobiert {#tried-and-not-tried}

Ich habe diese Schritte unter macOS und Linux mit Newtonsoft.Json, Serilog, den Bibliotheken von .NET und eigenen Programmen ausprobiert, meist über die Automatisierung der IDE. Unter Windows haben die Entwickler das Öffnen aus dem GAC und aus einem laufenden Prozess ausprobiert.

Die Typen und Member im Bereich **Projekte** habe ich mit Newtonsoft.Json in einer Testversion von 6.0.0 unter macOS ausprobiert, über die Automatisierung, nicht mit einer echten Maus.
