---
description: C++- und C++/CLI-Projekte unter Windows in OpenDevelop öffnen und erstellen. Was installiert sein muss, wie man es prüft und was die Fehlermeldungen bedeuten.
---

# C++-Projekte

Unter Windows öffnet und erstellt das Add-In **C++ Binding** C++-Projekte (`.vcxproj`). Diese Seite sagt, was dafür installiert sein muss, wie OpenDevelop es findet und wie Sie den Fehler finden, wenn sich ein Projekt nicht laden oder erstellen lässt.

Sie brauchen OpenDevelop 6.0.0 oder neuer und das [Add-In](extra-addins.md). C++-Projekte können unter macOS und Linux nicht geöffnet werden.

## Was Sie brauchen {#what-you-need}

| Ihre Projektmappe enthält | Mit dem Visual Studio Installer installieren |
|---|---|
| Nur C#-, Visual Basic- oder F#-Projekte | Nichts. Das .NET SDK genügt |
| Ein C++-Projekt | Die Workload **Desktopentwicklung mit C++** |
| Ein C++/CLI-Projekt (mit `/clr` erstellt) | Dieselbe Workload und die einzelne Komponente **C++/CLI-Unterstützung** für Ihre Version der C++-Buildtools |

Sowohl Visual Studio als auch die kleineren **Build Tools for Visual Studio** enthalten sie. OpenDevelop bringt sie nicht mit. Microsoft bietet beide auf seiner [Downloadseite](https://visualstudio.microsoft.com/downloads/) an, jeweils mit eigenen [Lizenzbedingungen](https://visualstudio.microsoft.com/license-terms/). Die Build Tools allein genügen, auch für ein C#-Projekt für .NET 11, das eine C++/CLI-Bibliothek verwendet. Um später etwas hinzuzufügen, siehe [Visual Studio ändern](https://learn.microsoft.com/visualstudio/install/modify-visual-studio).

Wählen Sie dann **Datei > Neu > Projektmappe** und suchen Sie nach `C++`. Die Vorlagen sind **C++ Console Program**, **C++ Static Library** und **C++/CLI Class Library**. Das neue Projekt öffnet sich mit seiner Quelldatei, `main.cpp` oder `MyClass.cpp`.

C- und C++-Dateien erhalten ihre Farben vom Add-In. Für Vervollständigung und Probleme beim Tippen installieren Sie zusätzlich die einzelne Komponente **C++-Clang-Tools für Windows** oder LLVM: Das Add-In verwendet dann deren Sprachserver `clangd`. Starten Sie OpenDevelop danach neu. Ohne `clangd` gibt es keine Vervollständigung, Fehler erscheinen erst nach einem Build, und OpenDevelop sagt nicht, warum.

## So funktioniert es {#how-it-works}

Eine `.vcxproj`-Datei importiert Regeldateien, die nur mit den C++-Buildtools ausgeliefert werden. Ohne sie kann OpenDevelop das Projekt nicht einmal lesen. Deshalb öffnet es sich nicht, obwohl Sie noch keinen Build gestartet haben.

| Projekt | Was es erstellt |
|---|---|
| Ein C++-Projekt | `MSBuild.exe` der C++-Buildtools |
| Ein .NET-Projekt, das direkt oder über andere auf ein C++-Projekt verweist | Dieselbe `MSBuild.exe`, weil der Build auch das C++-Projekt liest |
| Jedes andere .NET-Projekt, auch in derselben Projektmappe | Das unter **Extras > Optionen > .NET SDK** gewählte .NET SDK, oder das MSBuild von Visual Studio, wenn Sie [es gewählt haben](installation.md#build-tools) |

Ein C#-Projekt, das auf ein C++-Projekt verweist, wird also nicht unbedingt mit dem .NET SDK aus den Optionen erstellt. Aus demselben Grund schlägt `dotnet build` dafür fehl.

OpenDevelop fragt `vswhere`, ein Programm des Visual Studio Installers, nach den Installationen auf Ihrem Computer. Standardmäßig nimmt es die neueste, die alles Nötige enthält. Ein Release hat Vorrang vor einer Vorschau. Sie können unter **Extras > Optionen > .NET SDK** auch eine auswählen oder einen Ordner angeben, siehe [Build Tools unter Windows](installation.md#build-tools). Das Add-In folgt dieser Auswahl ab OpenDevelop 6.0.1.

## Den Fehler finden {#find-the-fault}

Gehen Sie diese Prüfungen in dieser Reihenfolge durch. Die Befehle sind für PowerShell.

### 1. Gibt es eine Installation? {#check-the-installation}

```powershell
& "${env:ProgramFiles(x86)}\Microsoft Visual Studio\Installer\vswhere.exe" -all -prerelease -products * -property installationPath
```

Dies listet die Ordner aller Installationen auf. Ist die Liste leer oder existiert `vswhere.exe` nicht, wurde nichts mit dem Visual Studio Installer installiert. Ein von einem anderen Computer kopierter Ordner wird nicht gefunden.

### 2. Hat sie die C++-Buildtools? {#check-the-tools}

Setzen Sie einen Ordner aus der Liste in die erste Zeile:

```powershell
$vs = "C:\Program Files\Microsoft Visual Studio\..."
Test-Path "$vs\VC\Tools\MSVC"
Test-Path "$vs\MSBuild\Microsoft\VC\v*\Microsoft.Cpp.Default.props"
Test-Path "$vs\MSBuild\Current\Bin\MSBuild.exe"
```

Für mindestens eine Installation müssen alle drei `True` ergeben. Wenn nicht, fügen Sie im Visual Studio Installer die Workload **Desktopentwicklung mit C++** hinzu.

### 3. Hat sie C++/CLI? {#check-cpp-cli}

Nur für Projekte, die mit `/clr` erstellt werden:

```powershell
Get-ChildItem "$vs\VC\Tools\MSVC\*\lib\x64\msvcmrt.lib"
```

Für andere Plattformen schreiben Sie `x86` oder `arm64` anstelle von `x64`. Der Pfad enthält die Version der C++-Buildtools. Haben Sie mehrere Versionen, wird die Datei für die benötigt, die Ihr Projekt erstellt.

### 4. Lässt sich das Projekt außerhalb von OpenDevelop erstellen? {#build-outside}

Erstellen Sie dasselbe Projekt mit demselben Programm:

```powershell
& "$vs\MSBuild\Current\Bin\MSBuild.exe" MyLibrary.vcxproj -p:Configuration=Debug -p:Platform=x64
& "$vs\MSBuild\Current\Bin\MSBuild.exe" MyApp.csproj -restore -p:Configuration=Debug -p:Platform=x64
```

Die zweite Zeile ist für ein C#-Projekt, das auf das C++-Projekt verweist.

- **Es schlägt auch hier fehl:** Der Fehler liegt im Projekt oder in den installierten Werkzeugen. Die Meldung ist dieselbe wie in jedem anderen Werkzeug, Sie können also danach suchen.
- **Es funktioniert hier, aber nicht in OpenDevelop:** Bitte [melden Sie es](https://github.com/lextudio/OpenDevelop/issues) mit dem Text des Bereichs **Ausgabe**.

### 5. Nachdem Sie etwas installiert haben {#after-an-installation}

Schließen Sie die Projektmappe und öffnen Sie sie erneut. Hatte OpenDevelop vorher keine Werkzeuge gefunden, sucht es erneut, Sie müssen es also nicht neu starten. Hatte es bereits eine Installation gefunden, verwendet es diese weiter: Starten Sie OpenDevelop neu, um ein neueres Visual Studio zu verwenden, das Sie später installiert haben, oder [wählen Sie es in den Optionen aus](installation.md#build-tools).

## Meldungen {#messages}

### „C++ projects need the C++ build tools, which were not found“ {#build-tools-not-found}

Das Projekt wurde nicht geladen. OpenDevelop hat keine Installation gefunden, die den C++-Compiler, seine Regeldateien und `MSBuild.exe` enthält.

1. Installieren Sie mit dem Visual Studio Installer die Workload **Desktopentwicklung mit C++**.
2. Öffnen Sie die Projektmappe erneut.
3. Kommt die Meldung wieder, führen Sie die [erste](#check-the-installation) und die [zweite Prüfung](#check-the-tools) durch.

### „The project uses C++/CLI, whose support was not found“ {#cli-support-not-found}

Die C++-Buildtools sind vorhanden, aber der Teil für `/clr` fehlt für die Plattform, die Sie erstellen.

1. Wählen Sie im Visual Studio Installer **Ändern** und dann **Einzelne Komponenten**.
2. Suchen Sie nach `C++/CLI` und wählen Sie die Unterstützung für die Version Ihrer C++-Buildtools aus.
3. Erstellen Sie erneut. Kommt die Meldung wieder, führen Sie die [dritte Prüfung](#check-cpp-cli) durch. Beachten Sie die Version im Pfad.

### MSB4278 {#msb4278}

Dies besagt, dass eine importierte Datei nicht existiert und offenbar Teil einer Visual Studio-Komponente ist. Das .NET SDK hat versucht, ein C++-Projekt zu lesen. Sie sehen dies, wenn Sie `dotnet build` für ein C++-Projekt oder für ein darauf verweisendes Projekt verwenden. Verwenden Sie `MSBuild.exe` wie bei der [vierten Prüfung](#build-outside).

Erscheint es in OpenDevelop selbst, prüfen Sie, ob Sie 6.0.0 oder neuer haben.

### NETSDK1145 {#netsdk1145}

Dies besagt, dass ein Pack des .NET SDK fehlt. Bei einem C++-Projekt ist der übliche Grund die Plattform: Ohne Angabe gilt das C++-Projekt als Projekt für Win32, und das .NET SDK hat dafür kein solches Pack. Nennen Sie die Plattform, zum Beispiel `-p:Platform=x64`.

OpenDevelop nennt die Plattform selbst. Sehen Sie die Meldung dort oder bleibt sie trotz Plattform, suchen Sie nach einem zweiten Grund: Microsoft sagt, dass sie bei C++/CLI-Projekten oft von einem .NET SDK kommt, das neuer ist als das in Visual Studio. Die [Seite zu NETSDK1145](https://learn.microsoft.com/dotnet/core/tools/sdk-errors/netsdk1145) sagt, was zu tun ist.

## Was nicht funktioniert {#limits}

- C++-Projekte funktionieren nur unter Windows.
- Ein reines C++-Programm können Sie nicht mit F5 debuggen. Führen Sie es mit Strg+F5 aus. Die [C++-Bibliothek eines C#-Programms](debugging.md#native-code) können Sie debuggen.
- Eine neue C++-Projektmappe kann sich mit einer Registerkarte öffnen, die besagt, dass sie mit einer früheren Version erstellt wurde. Es gibt nichts zu aktualisieren: Schließen Sie die Registerkarte.
- C++/CLI ist für Bibliotheken gedacht. .NET unterstützt keine C++/CLI-Programme.
- Der C#-Editor vervollständigt die Typen einer C++/CLI-Bibliothek, nachdem Sie sie zum ersten Mal erstellt haben.

Die Entwickler haben unter Windows ein C#-Projekt für .NET 11 mit einem Verweis auf ein C++/CLI-Projekt ausprobiert, mit den Build Tools 2026 18.11 und dem .NET SDK 11.0.100, ohne Visual Studio. Es ließ sich erstellen, lief und hielt mit F5 an Haltepunkten im C#-Code an, und der C#-Editor vervollständigte die Typen der Bibliothek. Ältere Versionen wurden nicht ausprobiert. Sie haben auch ein Konsolenprogramm und eine statische Bibliothek in Debug und Release erstellt, das Programm ausgeführt und in der **Fehlerliste** auf Compilerfehler doppelgeklickt. Mit dem Add-In von Release `v6.0.0-rc12` haben sie das Konsolenprogramm auf einem Computer ohne `clangd` erstellt: Farben und die **Fehlerliste** funktionierten. Der Rest dieser Seite, einschließlich `clangd` selbst, stammt aus dem Quellcode des Add-Ins. Ich habe ihn nicht selbst ausprobiert.
