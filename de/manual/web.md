---
description: Verwenden Sie die kostenlose IDE OpenDevelop in Chrome oder Edge, ohne sie zu installieren. Was funktioniert, was nicht, wo der Browser Ihre Dateien aufbewahrt und wie Sie sie nicht verlieren.
---

# OpenDevelop im Browser

Die Webversion ist die IDE in einer Webseite: [ide.opendevelop.net](https://ide.opendevelop.net/). Es gibt nichts zu installieren, nicht einmal .NET. Der Editor, der Compiler und Ihre Programme laufen im Browser, auf Ihrem Computer. [Legen Sie ein neues Projekt an](#make-a-project), wann immer Sie eine Idee ausprobieren wollen. Sie können auch [ein Repository von GitHub öffnen](#open-a-repository), über seine Adresse.

::: warning Dies ist eine Vorschau
Es ist ein Entwicklungsbuild. Er kann neuer sein als das neueste Release und ist nicht so stabil wie die Desktopversion. Bewahren Sie wichtige Projekte in [einem Ordner Ihres Computers](#where-your-files-are) auf oder pushen Sie sie zu GitHub. Für die tägliche Arbeit [installieren Sie OpenDevelop](installation.md).
:::

## Wann man die Desktopversion verwendet {#desktop-version}

Die Webversion eignet sich gut, um jederzeit eine Idee in einem neuen Projekt auszuprobieren, in ein Repository zu schauen und für kleine Programme. [Installieren Sie die Desktopversion](installation.md), wenn Sie:

- ASP.NET Core-Programme ausführen oder Unit-Tests ausführen wollen
- Code ändern wollen, während das Programm läuft, mit Hot Reload
- ein Programm veröffentlichen wollen
- mit Codierungsagenten im Bereich **Chat** arbeiten oder Add-Ins installieren wollen
- einen anderen Git-Server als GitHub verwenden wollen

[Diese Tabelle](../features/mobile-and-web.md#at-a-glance) vergleicht alle Versionen, und [die Liste unten](#what-does-not-work) enthält die Einzelheiten.

## Open Source, ohne versteckten Server {#open-source}

- **Jeder kann den Code haben.** OpenDevelop ist Open Source unter der MIT-Lizenz, einschließlich der Webversion: Hier ist [ihr Quellcode](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Launchers/Browser), und hier ist [die fertige Website](https://github.com/lextudio/opendevelop-web). Sie können sie lesen, erstellen, ändern und [auf Ihrem eigenen Server betreiben](web-server.md). Der Verlauf des Repositorys der Website nennt den OpenDevelop-Commit, aus dem jedes Update erstellt wurde.
- **Die ganze Arbeit an einem Programm, in einer Seite.** Legen Sie ein Projekt an oder klonen Sie eines, bearbeiten Sie es, entwerfen Sie seine Fenster, erstellen, führen und debuggen Sie es und pushen Sie Ihre Änderungen. [Die Tabelle unten](#project-types) sagt, was bei welchem Projekt funktioniert.
- **Alles läuft in der Sandbox des Browsers.** Die IDE, die Compiler und Ihre Programme sind WebAssembly in Chrome oder Edge. Es gibt kein Konto bei uns.
- **Der Server tut zwei Dinge.** Er sendet die Dateien der Website. Und wenn Sie Git mit GitHub verwenden, leitet er die Anfragen von Git weiter, weil GitHub Seiten anderer Websites nicht antwortet. Was Sie klonen oder pushen, läuft dann über ihn, aber er hat keinen Code, der es speichert. Die [Datenschutzseite](../privacy.md#opendevelop-in-the-browser) sagt, was Cloudflare protokollieren darf. Sie können auch [sein Programm](https://github.com/lextudio/opendevelop-web/blob/master/server.js) lesen.

Sie müssen uns nicht beim Wort nehmen. Öffnen Sie die Entwicklertools des Browsers und sehen Sie sich die Registerkarte **Network** an. Abgesehen von der Website selbst kontaktiert die IDE nuget.org und die von Ihnen hinzugefügten Paketquellen, wenn Sie Pakete suchen oder wiederherstellen. Die Anfragen von Git gehen an die Website, an Adressen, die mit `/github/` beginnen. Ein Programm, das Sie ausführen, kann selbst andere Server kontaktieren. Siehe die [Datenschutzseite](../privacy.md#opendevelop-in-the-browser).

## Was Sie brauchen {#what-you-need}

- Ein aktuelles Chrome oder Edge auf einem Computer, mit eingeschalteter Grafikbeschleunigung. Firefox, Safari und Telefone funktionieren nicht.
- Einen Bildschirm von 1440 × 900 oder mehr. Für die Designer ist 1920 × 1080 besser. Dies sind die Größen nach der Skalierung Ihres Systems: Ein Bildschirm von 2880 × 1800 bei 200 % zählt als 1440 × 900. Die Seite startet nicht auf einem Bildschirm, dessen kürzere Seite unter 500 liegt.
- Eine gute Verbindung für den ersten Besuch: etwa 90 MB, bevor das Fenster erscheint, und etwa 130 MB mehr, wenn Sie das erste Projekt öffnen, für das .NET SDK, den Build und den C#-Dienst. Diese Zahlen sind aus den Dateien der Website berechnet. Der Browser behält die Dateien, sodass spätere Besuche schneller starten.

Schaffen Sie auf einem kleineren Bildschirm Platz für den Designer: Schalten Sie das [automatische Ausblenden](windows.md) für Bereiche wie **Ausgabe** und **Git-Änderungen** ein, oder schließen Sie sie.

Kann der Browser oder der Bildschirm OpenDevelop nicht ausführen, sagt die Seite, was fehlt, bevor der große Download beginnt, und verlinkt zur Desktopversion.

## Eine Idee in einem neuen Projekt ausprobieren {#make-a-project}

Wenn Sie etwas ausprobieren möchten, legen Sie ein neues Projekt an. Es braucht keine Anmeldung, keine Installation und keinen Ordner Ihres Computers. Wählen Sie die passende Vorlage:

| Zum Ausprobieren | Vorlage |
|---|---|
| Ein Stück Code, ein Algorithmus oder ein NuGet-Paket | **Console App** |
| Ein Fenster mit XAML | **OpenAvalon WPF Application** |
| Ein Formular mit Steuerelementen | **OpenAvalon Windows Forms App** |
| Code, den mehrere Programme gemeinsam nutzen | **Class Library** |

Jede gibt es für C#, Visual Basic und F#. [Diese Tabelle](#project-types) sagt, was bei welcher funktioniert.

Für ein Konsolenprogramm sind dies die Schritte. Sie unterscheiden sich von [denen der Desktopversion](first-project.md).

1. Wählen Sie **Datei > Neu > Projektmappe**, wählen Sie **Console App** aus und dann **Weiter**. Ist die Liste kurz, enthält sie nur die zuvor von Ihnen verwendeten Vorlagen: Wählen Sie **Alle Projekttypen**.
2. Geben Sie den Namen `HelloWorld` ein. Behalten Sie den Speicherort `/home/OpenDevelop Projects`, der im Browser liegt, oder geben Sie einen Ordner Ihres Computers unterhalb von `/folders` ein: siehe [unten](#open-a-folder-of-your-computer).
3. Lassen Sie **Verzeichnis für Projektmappe erstellen** aktiviert und wählen Sie **Erstellen**. Ein Projekt, das direkt in `/home` oder `/folders` liegt, wird nicht erstellt.
4. Mit dem ersten Projekt lädt die Seite das .NET SDK herunter und sagt **Loading the .NET SDK…**. Warten Sie, bis das Projekt im Bereich **Projekte** ist. Dann öffnet sich seine Hauptquelldatei.
5. Drücken Sie Strg+F5. Das Programm wird erstellt und läuft im Bereich **Terminal**, da es kein Konsolenfenster gibt.
6. Drücken Sie F5, um es zu debuggen. Der Debugger ist einer für den Browser, und er [kann weniger](#what-does-not-work) als der der Desktopversion.

Chrome und Edge behalten einige Tastenkombinationen für sich, etwa Strg+N, Strg+T und Strg+W. Verwenden Sie für diese Befehle die Menüs.

Ein WPF- oder Windows Forms-Projekt startet auf dieselbe Weise. Sein Fenster oder Formular öffnet sich im Designer, außer bei einem Formular in F#, und [das Programm läuft in einem eigenen Tab](#run-a-wpf-program).

Um ein Paket auszuprobieren, wählen Sie **Projekt > Pakete verwalten**. Um das Projekt zu behalten, [kopieren Sie es auf Ihren Datenträger oder pushen Sie es](#where-your-files-are).

### Wenn Sie C# lernen {#learn-csharp}

Sie können Ihr erstes Programm schreiben und ausführen, ohne einen Computer dafür einzurichten. Sie brauchen kein Visual Studio, kein Visual Studio Code, kein .NET SDK und kein Konto: Öffnen Sie die Seite, legen Sie eine **Console App** an und drücken Sie Strg+F5. Vervollständigung, Fehlermarkierungen und ein Debugger mit Haltepunkten sind von Anfang an da. Das hilft auch auf einem Computer, auf dem Sie keine Programme installieren dürfen, wenn er Chrome oder Edge hat.

Visual Studio Code hat ebenfalls eine Webversion, sie ist aber zum Lesen und Bearbeiten gedacht. Ihre [Dokumentation](https://code.visualstudio.com/docs/setup/vscode-web) sagt, dass Terminal und Debugger dort nicht verfügbar sind, und empfiehlt zum Ausführen von Code die Desktopanwendung, GitHub Codespaces oder einen Tunnel zu einem anderen Computer. OpenDevelop erstellt, startet und debuggt Ihr Programm in der Seite selbst, ohne Computer dahinter.

Bevor Sie beginnen, sollten Sie wissen: Der erste Besuch ist [ein großer Download](#what-you-need), und Ihre Programme sind nur in diesem Browser, bis Sie [sie anderswo speichern](#where-your-files-are).

## Ein Beispiel ausprobieren {#try-a-sample}

1. Wählen Sie **Datei > Öffnen > Projekt/Projektmappe**. Das Fenster beginnt im Ordner `samples`.
2. Öffnen Sie `Menu` und wählen Sie `Menu.csproj` aus. OpenDevelop fragt, ob Sie dem Ordner vertrauen; wählen Sie **Ordner vertrauen**.
3. Drücken Sie Strg+F5. Das Programm wird erstellt und läuft im Bereich **Terminal**, wo es nach Ihrem Namen fragt.
4. Um es zu debuggen, setzen Sie einen Haltepunkt in `Program.cs` und drücken F5. Siehe [Debuggen](debugging.md).

Die anderen Beispiele sind `FSharp`, `VisualBasic` und `Mouse`.

## Ein Repository von GitHub öffnen {#open-a-repository}

### Aus der IDE {#from-the-ide}

1. Wählen Sie **Datei > GitHub-Repository öffnen** oder die Schaltfläche auf der Startseite.
2. [Melden Sie sich an](#github-sign-in). Das Fenster listet dann Ihre Repositorys auf.
3. Wählen Sie eines aus, oder geben Sie `owner/name` oder eine Adresse von github.com in **Repository** ein. Sie können einen anderen Branch wählen.
4. Wählen Sie **Klonen**. OpenDevelop klont das Repository mit seinen Submodulen und öffnet es.

### Über eine Adresse {#by-an-address}

Setzen Sie den Besitzer und den Namen des Repositorys hinter `https://ide.opendevelop.net/open/`:

```text
https://ide.opendevelop.net/open/<owner>/<repository>
https://ide.opendevelop.net/open/<owner>/<repository>/tree/<branch>
```

1. Öffnen Sie diese Adresse in Chrome oder Edge. Während die IDE lädt, bittet die Seite Sie, sich bei GitHub anzumelden. Wählen Sie **Anmelden** und erlauben Sie die App **OpenDevelop Web** im Fenster, das sich öffnet. Siehe [Bei GitHub anmelden](#github-sign-in).
2. Das Repository wird mit seinen Submodulen geklont, und die Seite zeigt den Fortschritt. **Abbrechen** hält ihn an.
3. OpenDevelop fragt, ob Sie dem Ordner vertrauen. Dann öffnet es die Projektmappe. Gibt es keine, öffnet es ein Projekt oder die README.

Der Klon liegt in `/home/repos/<owner>/<repository>` im Browser. Wenn Sie dieselbe Adresse erneut öffnen, öffnet OpenDevelop diesen Klon mit Ihren Änderungen und lädt ihn nicht noch einmal herunter. Um neue Commits zu erhalten, verwenden Sie `git pull`.

### Auf Ihr eigenes Repository verlinken {#link-to-your-repository}

Mit einer solchen Adresse in Ihrer README können andere Ihr Projekt öffnen, ohne etwas zu installieren. Kopieren Sie diese Zeile und setzen Sie den Besitzer und den Namen Ihres Repositorys ein:

```markdown
[Open in OpenDevelop](https://ide.opendevelop.net/open/<owner>/<repository>)
```

- Besucher brauchen Chrome oder Edge auf einem Computer und müssen sich bei GitHub anmelden, auch für ein öffentliches Repository. Schreiben Sie das neben den Link.
- Öffnen Sie den Link zuerst selbst und erstellen Sie dort das Projekt. [Nicht jedes Projekt funktioniert](#project-types).

## Git verwenden {#git}

[Git-Änderungen und Git Workbench](git.md) funktionieren wie in der Desktopversion: Dort können Sie stagen, committen, Dateien vergleichen und den Verlauf ansehen. Sie können auch `git`-Befehle im Bereich **Terminal** eingeben. Es ist [Git selbst](https://github.com/lextudio/web-git), Version 2.98, in der Seite. Teilen Sie Git vor Ihrem ersten Commit mit, wer Sie sind, und verwenden Sie den Namen und die Adresse, die die Commits zeigen sollen:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

Dann, im Ordner des Repositorys:

```bash
git status
git add .
git commit -m "Describe the change"
git push
```

Branches, `merge`, `rebase`, `stash`, `tag`, `submodule` und Klone mit `--depth` funktionieren ebenfalls. Was ein anderes Programm braucht, funktioniert nicht: Hooks, SSH, Git LFS, ein Pager und ein Editor. Geben Sie die Nachricht eines Commits also mit `-m` an.

Wenn Sie und jemand anderes beide Commits gemacht haben, fragt `git pull`, wie sie zusammengeführt werden sollen. Verwenden Sie `git pull --rebase` oder `git pull --no-rebase`.

Um Git in einem neuen Projekt zu verwenden, geben Sie in dessen Ordner `git init` ein. Neue Projekte haben keine `.gitignore`, legen Sie also vor dem ersten `git add .` eine mit den Zeilen `bin/`, `obj/` und `.od/` an.

- Nur Repositorys von github.com funktionieren, über HTTPS. Eine SSH-Adresse von GitHub wird als HTTPS-Adresse verwendet.
- In [einem Ordner Ihres Computers](#open-a-folder-of-your-computer) gibt es kein Git, weil dessen `.git` nicht in die Seite gelangt. Verwenden Sie dort das Git Ihres Computers.
- Das gesamte Repository muss in den Speicher des Browsers passen, und ein Push kann höchstens etwa 100 MB haben.
- Ein Repository, das sich öffnet, lässt sich möglicherweise trotzdem nicht erstellen. Bei einem Uno Platform-Projekt ging der Wiederherstellung der Pakete der Speicher aus.

### Bei GitHub anmelden {#github-sign-in}

Alles, was an GitHub geht, braucht eine Anmeldung: Klonen, auch eines öffentlichen Repositorys, `git pull` und `git push`. Die Seite fragt danach, wenn sie gebraucht wird, und Sie melden sich auf der eigenen Seite von GitHub an. Sie können sich auch selbst anmelden: Wählen Sie **Anmelden** am rechten Ende der Menüzeile. Eine Tabelle zeigt, was ohne und was mit Anmeldung funktioniert. Danach stehen dort Ihr Bild und Ihr Name, mit einem Menü zum Verwalten des Zugriffs und zum Abmelden.

**OpenDevelop Web** ist eine GitHub App, und die Website führt kein Konto und kein Kennwort. Die Anmeldung liegt nur im Arbeitsspeicher der Seite. Sie endet, wenn Sie die Seite schließen oder neu laden, und spätestens nach acht Stunden.

| Dazu | Sie brauchen |
|---|---|
| Ein öffentliches Repository klonen | Die Anmeldung |
| Ein privates Repository klonen | Die Anmeldung und die für dieses Repository installierte App |
| Pushen | Die Anmeldung, die für dieses Repository installierte App und das Recht, darauf zu schreiben |

Ist die App für ein Repository nicht installiert, wählen Sie **Zugriff auf Repositorys verwalten** im Menü unter Ihrem Namen. Die Fehlermeldung von `git` enthält die Adresse auch. GitHub lässt Sie wählen, welche Repositorys die App verwenden darf. Um das Repository einer anderen Person zu ändern, forken Sie es zuerst bei GitHub und öffnen Ihren Fork.

Für neue Projekte, für Ordner Ihres Computers, für Commits oder zum Bearbeiten, Erstellen, Ausführen und Debuggen brauchen Sie keine Anmeldung.

Die Entwickler haben **Anmelden** und **GitHub-Repository öffnen** mit einem Programm getestet, das GitHub ersetzt, noch nicht mit GitHub selbst.

## Welche Projekte funktionieren {#project-types}

**Datei > Neu > Projektmappe** bietet alle Typen dieser Tabelle außer den letzten beiden an. Ein neues Konsolenprogramm oder eine neue Bibliothek ist für .NET 11, ein neues WPF-Programm für .NET 10, sofern Sie kein anderes **Framework** wählen. Beide Arten laufen.

| Projekt | Bearbeiten | Erstellen | Entwerfen | Ausführen | Debuggen |
|---|---|---|---|---|---|
| **Console App** in C#, Visual Basic oder F# | Ja | Ja | | Ja, im Bereich **Terminal** | Ja |
| **Class Library** in C#, Visual Basic oder F# | Ja | Ja | | Aus einem Programm, das sie verwendet | Aus einem Konsolenprogramm, das sie verwendet |
| **OpenAvalon WPF Application** in C# oder Visual Basic | Ja | Ja | Ja | Ja, in [einem eigenen Tab](#run-a-wpf-program) | [Ja](#debug-a-wpf-program) |
| **OpenAvalon WPF Application** in F# | Ja | Ja | Nicht ausprobiert | Ja, in [einem eigenen Tab](#run-a-wpf-program) | [Ja](#debug-a-wpf-program) |
| **OpenAvalon Windows Forms App** in C# oder Visual Basic | Ja | Ja | [Ja](#design-a-form) | Ja, in [einem eigenen Tab](#run-a-wpf-program) | [Ja](#debug-a-wpf-program) |
| **OpenAvalon Windows Forms App** in F# | Ja | Ja | Nein, schreiben Sie das Formular im Code | Ja, in [einem eigenen Tab](#run-a-wpf-program) | [Ja](#debug-a-wpf-program) |
| Testprojekte (xUnit, NUnit, MSTest) | Ja | Ja | | Nein | Nein |
| ASP.NET Core und Node.js | Als Text | Nein | | Nein | Nein |

Sie können vorhandene Projekte der letzten beiden Typen öffnen, zum Ausführen verwenden Sie aber die [Desktopversion](installation.md).

## Ein Windows Forms-Formular entwerfen {#design-a-form}

Ein neues Windows Forms-Projekt öffnet sein Formular im [Designer](designers.md#windows-forms-programs), mit dem Quellcode darunter. Ziehen Sie Steuerelemente aus dem Bereich **Toolbox** auf das Formular, ändern Sie sie im Bereich **Eigenschaften** und doppelklicken Sie auf eine Schaltfläche, um ihren Klickhandler zu schreiben.

- **Erstellen Sie ein neues Projekt einmal.** Bis dahin kann eine Zeile unter dem Formular melden, dass der Typ `System.ComponentModel.Container` nicht gefunden wurde. Der Build beseitigt sie.
- Steuerelemente Ihres eigenen Projekts erscheinen im Formular ebenfalls nach einem Build.

## Ein WPF- oder Windows Forms-Programm ausführen {#run-a-wpf-program}

Drücken Sie Strg+F5, oder wählen Sie **Debuggen > Ohne Debugger ausführen**. Das Programm öffnet sich in einem neuen Tab des Browsers.

- Öffnet sich kein Tab, hat der Browser ihn blockiert. Klicken Sie auf den Link **Show** mit dem Namen des Programms, das dann in der Seite der IDE erscheint.
- Alle Fenster des Programms sind in diesem einen Tab. Das Programm endet, wenn Sie sein letztes Fenster oder den Tab schließen.
- Dateien, die das Programm geändert hat, kommen zur IDE zurück, wenn es auf diese Weise endet. Beenden Sie es aus der IDE, gehen diese Änderungen verloren.
- Ein Tab im Hintergrund steht still, sodass ein Programm, das Sie nicht debuggen, wartet, während Sie in die IDE schauen.
- Die Fenster zeichnet die eigene OpenAvalon-Version der Seite, nicht die Version, die Ihr Projekt nennt.
- Bei Windows Forms ist der Tab der Bildschirm: Jedes Formular hat darin eine Titelleiste, und Sie können das Formular dort verschieben, in der Größe ändern, maximieren und minimieren, aber nicht hinausbewegen. Drag & Drop funktioniert innerhalb des Programms, nicht von oder zu anderen Fenstern.

### Ein WPF- oder Windows Forms-Programm debuggen {#debug-a-wpf-program}

Drücken Sie F5. Das Programm öffnet sich in einem eigenen Browserfenster, sodass Sie es neben die IDE legen können. Haltepunkte, lokale Variablen und Einzelschritte funktionieren wie bei einem Konsolenprogramm, und das Fenster des Programms nimmt keine Eingaben an, während das Programm angehalten ist. Umschalt+F5 beendet das Programm und schließt sein Fenster.

**Debuggen > Unterbrechen** hält ein solches Programm nur an, wenn in seinem Fenster etwas passiert, zum Beispiel wenn Sie auf eine Schaltfläche klicken.

In einem F#-Projekt für WPF steht ein Fehler im XAML nur in der Ausgabe des Builds. Der Bereich **Fehlerliste** sagt nur, dass der Build fehlgeschlagen ist.

## Einen Ordner Ihres Computers öffnen {#open-a-folder-of-your-computer}

1. Wählen Sie **Datei > Öffnen > Projekt/Projektmappe** und dann **Open a folder of this computer...**. Sie können den Ordner auch auf die Seite ziehen.
2. Der Browser fragt, ob die Seite die Dateien sehen und ändern darf. Erlauben Sie es.
3. Der Ordner ist jetzt unter seinem eigenen Namen in `/folders`. Öffnen Sie dort Ihr Projekt.

Was Sie speichern, geht auf Ihren Datenträger, und was andere Programme dort ändern, kommt in die Seite. Wurde eine Datei auf beiden Seiten geändert, fragt OpenDevelop, welche behalten werden soll. Wenn Sie mehr als zehn Dateien löschen, fragt es, bevor es sie auf dem Datenträger löscht.

- `bin`, `obj`, `.git` und `node_modules` werden nicht ausgetauscht. In einem solchen Ordner gibt es also [kein Git](#git).
- Ein Ordner kann bis zu 20.000 Dateien und 1 GB enthalten. Dateien von mehr als 100 MB werden ausgelassen.
- Beim nächsten Besuch fragt der Browser möglicherweise erneut nach der Berechtigung.

## Wo Ihre Dateien sind {#where-your-files-are}

| Dateien | Wo | Wann sie weg sind |
|---|---|---|
| Ein von Ihnen geöffneter Ordner Ihres Computers | Auf Ihrem Datenträger | Wie bei jedem anderen Programm |
| Alles andere: neue Projekte, Klone von Repositorys, Pakete, Einstellungen | In diesem Browser, auf diesem Computer, für diese Adresse | Wenn Sie die Browserdaten für `ide.opendevelop.net` löschen oder ein privates Fenster schließen |

**Das Löschen der Daten der Website löscht Ihre Projekte und Klone mit allen Commits, die Sie nicht gepusht haben.** Nichts wird auf einem Server von uns gespeichert, daher kann es niemand zurückholen, und ein anderer Browser oder Computer zeigt es nicht. Pushen Sie Ihre Commits mit `git push`, oder kopieren Sie das Projekt rechtzeitig auf Ihren Datenträger. Um ein Projekt aus dem Browser auf Ihren Datenträger zu verschieben, öffnen Sie einen Ordner Ihres Computers und kopieren das Projekt im Bereich **Terminal**, zum Beispiel mit `cp -r "/home/OpenDevelop Projects/HelloWorld" /folders/Projects`.

Verwenden Sie nur einen Tab. Ein zweiter meldet, dass OpenDevelop in einem anderen Tab geöffnet ist, und behält Ihre Änderungen nicht.

## Was funktioniert {#what-works}

- C# und Visual Basic mit Vervollständigung und Fehlermarkierungen bearbeiten. F# hat nur Farben.
- Konsolenprogramme in C#, Visual Basic und F# erstellen, ausführen und debuggen, mit bedingten Haltepunkten, Einzelschritten, der Aufrufliste, Variablen und Ausnahmen.
- WPF-Fenster von Projekten entwerfen, die [OpenAvalon](../ui-framework/use-openavalon.md) verwenden, und [diese Programme ausführen und debuggen](#run-a-wpf-program), in C#, Visual Basic und F#. Der Designer wurde mit F#-Projekten nicht ausprobiert.
- [Windows Forms-Formulare entwerfen](#design-a-form) in C# und Visual Basic und [die Programme ausführen und debuggen](#run-a-wpf-program), in C#, Visual Basic und F#, in Projekten, die OpenAvalon verwenden.
- [Ein Repository von GitHub klonen](#open-a-repository) und [Git](#git) in der IDE und im Bereich **Terminal** verwenden.
- NuGet-Pakete von nuget.org wiederherstellen. Eine andere Paketquelle funktioniert nur, wenn sie Webseiten das Lesen erlaubt (CORS).
- Mit dem [Decompiler](assemblies.md) in Assemblys hineinschauen. Um den Code zu erhalten, klicken Sie mit der rechten Maustaste auf den Ordner **Source** der Assembly und wählen **Quellcode herunterladen (.zip)**. Die Datei enthält alle C#-Dateien, aber keine Projektdatei und keine Ressourcen, Sie können sie also nicht unverändert erstellen.
- Den Bereich **Terminal** mit einem kleinen Satz von Befehlen verwenden, darunter `dotnet build` und `dotnet run`. Geben Sie `help` ein, um die anderen zu sehen.

## Was die Desktopversion hat und diese nicht {#what-does-not-work}

- **Ihr Programm:** ASP.NET Core-Programme laufen nicht. Ein Programm kann keine anderen starten und keine Netzwerksockets öffnen. Es gibt kein `dotnet publish`: Um ein Programm zu veröffentlichen, verwenden Sie die Desktopversion. C#-Dateien ohne Projekt laufen nicht.
- **Debugger:** kein Hot Reload, kein Anhängen, keine Speicherabbilder, kein **Nächste Anweisung festlegen**, keine Lambdas in Überwachungen und kein Hineinspringen in Code ohne Symbole, etwa in .NET selbst.
- **Tests:** Der Bereich **Unit-Tests** führt sie nicht aus.
- **Git:** Der einzige Server ist [GitHub](#git), und es gibt keine Hooks, kein SSH und kein Git LFS.
- **Werkzeuge:** kein Chat, kein C# und F# Interactive, keine Android- und iOS-Werkzeuge und keine Sprachserver für andere Sprachen. Sie können keine Add-Ins installieren.
- **SDK:** Die Seite hat ein .NET 11 SDK. Sie können kein anderes wählen.

## Projektdateien, die nach dem System fragen {#msbuild}

Ein Projekt kann Bedingungen für das Betriebssystem und Schritte haben, die andere Programme starten. In der Webversion sieht MSBuild Folgendes:

| Ausdruck | Wert |
|---|---|
| `$(OS)` | `Unix` |
| `$([MSBuild]::IsOSPlatform('Browser'))` | `True` |
| `$([MSBuild]::IsOSPlatform('Windows'))`, auch mit `'Linux'` oder `'OSX'` | `False` |
| `$([MSBuild]::IsOsUnixLike())` | `False` |

Das Verzeichnistrennzeichen ist `/`. Verlassen Sie sich hier nicht auf `$(NETCoreSdkRuntimeIdentifier)`: Sein Wert sagt nichts über den Browser und kann sich ändern.

Eine Bedingung wie `'$(OS)' != 'Windows_NT'` ist also wahr, aber es gibt keine Shell und keinen Systembefehl. Ein `Exec`-Task oder ein anderer Task, der ein Programm wie Git oder npm startet, schlägt mit dem Fehler MSB6003 fehl, der sagt, dass `sh` nicht ausgeführt werden konnte. Mit `ContinueOnError="true"` ist es eine Warnung, und der Build läuft weiter.

Um einen solchen Schritt nur in der Webversion auszulassen, fragen Sie nach dem Browser:

```xml
<Target Name="AfterBuildStep" AfterTargets="Build" Condition="!$([MSBuild]::IsOSPlatform('Browser'))">
  <Exec Command="git rev-parse HEAD" />
</Target>
```

Auf dem Desktop läuft der Schritt wie zuvor. Die obigen Werte, diese Bedingung und den Fehler habe ich am 26. Dezember 2026 auf der öffentlichen Website mit dem .NET SDK 11.0.101 geprüft, die Bedingung auch unter macOS, wo der Schritt läuft.

## Führen Sie nur Code aus, dem Sie vertrauen {#only-run-code-that-you-trust}

Ein Programm erhält nur die Dateien der geöffneten Projektmappe. Aber es läuft unter derselben Adresse wie die IDE, und Code darin, der die eigenen Funktionen des Browsers verwendet, kann alles lesen und ändern, was der Browser für diese Adresse aufbewahrt: Ihre anderen Projekte dort und die Einstellungen. Sehen Sie sich also ein Projekt von jemand anderem an, bevor Sie es ausführen, wie Sie es auf dem Desktop tun würden. Siehe [Warum OpenDevelop fragt, ob Sie einem Ordner vertrauen](workspace-trust.md).

## Wenn es anhält {#if-it-stops}

- Wenn OpenDevelop wegen eines Fehlers anhält, startet die Seite von selbst neu. Passiert das zweimal innerhalb von drei Minuten, bietet sie **Start again** und **Start with nothing open** an.
- Gespeicherte Dateien bleiben erhalten. Auch nicht gespeicherter Text kommt zurück, selbst nachdem Sie den Tab geschlossen haben. Text, der nicht zurückgeholt werden konnte, liegt in einem Ordner `/home/unsaved-` mit der Zeit im Namen.
- Gibt es eine neue Version der Website, sagt die Seite das. **Load it now** behält Ihre Dateien.

## Ihren eigenen Server verwenden {#use-your-own-server}

Sie können [die Webversion auf Ihrem eigenen Server betreiben](web-server.md), zum Beispiel um selbst zu entscheiden, wann sie sich ändert.

## Lizenzen und Datenschutz {#licenses-and-privacy}

Siehe die [Lizenzen](https://ide.opendevelop.net/licenses/) von allem, was die Seite sendet. Git hat eine eigene Lizenz, die GPL 2, und [sein Quellcode ist öffentlich](https://github.com/lextudio/web-git). Siehe auch die [Datenschutzseite](../privacy.md#opendevelop-in-the-browser).

## Was ausprobiert wurde {#what-was-tried}

Am 23. Dezember 2026 habe ich einen Entwicklungsbuild in Chrome unter macOS ausprobiert: das Beispiel, das Erstellen, Ausführen und Haltepunkte in den drei Sprachen, einen Ordner des Computers, den Decompiler, eine Paketaktualisierung, gespeicherte Dateien nach dem Neuladen und den zweiten Tab. Am 26. Dezember 2026 habe ich die öffentliche Website unter macOS ausprobiert, in einem auf Chromium basierenden Browser, der Teil eines anderen Programms ist: das C#-Beispiel mit einem Haltepunkt und Einzelschritten, ein neues Konsolenprojekt, Befehle im Bereich **Terminal** und ein neues WPF-Projekt in C#. Ich habe sein Fenster im XAML geändert, die Änderung im Designer gesehen, das Programm ausgeführt und mit einem Haltepunkt im Klickhandler einer Schaltfläche debuggt. Nach dem Neuladen waren die Dateien noch da. Dieser Browser kann keine Ordner des Computers öffnen und öffnete den Tab des Programms nicht von selbst, daher habe ich diese beiden auf der öffentlichen Website nicht ausprobiert.

Die Entwickler haben außerdem ein C#-WPF-Programm auf der öffentlichen Website in Ardia, einem anderen auf Chromium basierenden Browser, ausgeführt und debuggt. In F# haben sie ein solches Programm auf der fertigen Website vor ihrer Veröffentlichung ausgeführt und debuggt. Ein WPF-Programm in Visual Basic haben sie nicht debuggt. Der Rest dieser Seite stammt aus dem Quellcode der Webversion und von ihren Entwicklern, deren automatische Tests auch den WPF-Designer und das Ausführen eines WPF-Programms abdecken. Edge, Windows und Linux wurden nicht ausprobiert. Am 27. Dezember 2026 habe ich die nächste Version auf der öffentlichen Website im selben Browser ausprobiert: ein über seine Adresse geöffnetes öffentliches Repository, `git status`, `git log` und `git pull`, wofür damals keine Anmeldung nötig war, `dotnet build` und `dotnet run` und ein neues Windows Forms-Projekt in C#, das erstellt wurde und sein Formular zeigte. Später an diesem Tag wurde die Anmeldung bei GitHub eingeschaltet, und ich habe gesehen, dass die Seite danach fragte. Angemeldet habe ich mich nicht.

Am Abend dieses Tages habe ich die Version mit dem Windows Forms-Designer und mit Git selbst auf der öffentlichen Website ausprobiert: ein neues Windows Forms-Projekt in C# und eines in Visual Basic, mit einer aus dem Bereich **Toolbox** gezogenen Schaltfläche und in Visual Basic ihrem Klickhandler. In einem neuen Repository im Browser habe ich Commits, ein Tag, `git stash` und `git rebase` im Bereich **Terminal**, einen Commit in **Git-Änderungen** und **Git Workbench** ausprobiert. Nicht ausprobiert habe ich `git push`, Submodule, Bilder in einem Formular, Steuerelemente des Projekts in einem Formular, das Debuggen eines Windows Forms-Programms, das Herunterladen dekompilierten Codes und eine vollständige Anmeldung: Diese Teile folgen dem Quellcode und den Tests der Entwickler. Sie haben die Anmeldung und das Pushen nur mit einem simulierten GitHub ausprobiert.

Die Bildschirmgrößen stammen aus einem Test der Entwickler vom 28. Dezember 2026: ein neues WPF-Projekt mit allen Bereichen geöffnet, auf der öffentlichen Website in Ardia. Der Windows Forms-Designer und eine einzelne C#-Datei wurden nicht in verschiedenen Größen getestet.
