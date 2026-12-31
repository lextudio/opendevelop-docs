---
description: Ihre erste C#-Konsolen-App in OpenDevelop anlegen, erstellen und ausführen, und ein vorhandenes Projekt öffnen.
---

# Ihr erstes Projekt

Auf dieser Seite wird eine Konsolen-App angelegt, erstellt und ausgeführt.

Sie behandelt die Version, die Sie installieren. Die [Webversion](web.md) führt weniger Projekttypen aus und hat [eigene Schritte](web.md#make-a-project).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Um den Schritten in der IDE zu folgen, verwenden Sie eine Einführung: [Ein vorhandenes Projekt öffnen](walkthroughs/open-existing-project.md), [C# lernen](walkthroughs/learn-csharp.md), [Ihr erstes Konsolenprogramm](walkthroughs/first-console-program.md), [Visual Basic lernen](walkthroughs/learn-visual-basic.md).
<!-- /walkthroughs -->

## Das Projekt anlegen {#create-the-project}

1. Wählen Sie **Datei > Neu > Projektmappe**. Das Fenster „Neues Projekt“ wird geöffnet. Es kann einen Moment dauern, bis die Liste der Vorlagen
   gefüllt ist.
2. Geben Sie `console` in das Suchfeld ein, wählen Sie **Konsolen-App** (Console App) aus und dann **Weiter**. Die Vorlagen kommen vom .NET SDK, daher
   stehen auch Vorlagen in der Liste, die Sie mit `dotnet new install` installiert haben.
3. Geben Sie den Projektnamen `HelloWorld` ein und wählen Sie einen Speicherort. Die Projektmappe bekommt denselben Namen, wenn Sie ihn nicht ändern.
4. Lassen Sie **Verzeichnis für Projektmappe erstellen** ausgewählt und wählen Sie **Erstellen**.

OpenDevelop legt eine Projektmappendatei, `HelloWorld.slnx`, und einen Ordner für das Projekt an und öffnet die Projektmappe. Der Bereich
**Projekte** zeigt ihren Inhalt, und `Program.cs` wird im Editor geöffnet. Wenn nicht, doppelklicken Sie dort darauf; ich habe diesen Schritt in der endgültigen Version nicht ausprobiert.

![Die neue Projektmappe im Bereich „Projekte“ und Program.cs im Editor](../../manual/images/first-project.png)

Eine Vorlage kann eigene Optionen haben, etwa das Zielframework. Sie stehen im zweiten Schritt des
Fensters, neben dem Namen. [Projekttypen und Sprachen](templates.md) beschreibt beide Schritte.

## Erstellen und ausführen {#build-and-run}

1. Wählen Sie **Erstellen > Projektmappe erstellen** oder drücken Sie Strg+Umschalt+B (unter macOS Cmd+Umschalt+B). Der Bereich **Ausgabe** zeigt, was beim Erstellen geschieht. Werden Fehler im Code gefunden, listet der Bereich **Fehlerliste** sie auf; doppelklicken Sie auf einen, um dorthin zu springen.
2. Wählen Sie **Debuggen > Ohne Debugger ausführen** oder drücken Sie Strg+F5 (unter macOS Alt+F5). Das Programm startet.
3. Drücken Sie F5, um es stattdessen im Debugger auszuführen. [Debuggen](debugging.md) zeigt, was Sie dort tun können.

## Ein vorhandenes Projekt öffnen {#open-a-project-you-already-have}

Wählen Sie **Datei > Öffnen > Projekt/Projektmappe** und dann eine Projektmappe oder eine Projektdatei aus.
Die Projekte müssen [im SDK-Stil](projects.md#sdk-style) sein; konvertieren Sie ältere zuerst.

Ist der Ordner für OpenDevelop neu, fragt es zuerst, ob Sie ihm vertrauen. Beim Erstellen eines Projekts, beim Öffnen eines Designers oder beim Ausführen
eines Analyzers kann Code aus diesem Ordner ausgeführt werden. Wählen Sie **Ordner vertrauen** deshalb nur, wenn Sie wissen, woher er stammt. Wählen Sie andernfalls
**Eingeschränkter Modus**: Sie können die Dateien lesen und bearbeiten, mit einfacher Farbgebung, aber nichts erstellen, ausführen, debuggen oder testen.

**Extras > Arbeitsbereichsvertrauen** zeigt die Ordner, denen Sie vertrauen. Dort können Sie auch dem geöffneten Ordner vertrauen oder das Vertrauen zurücknehmen.

Einer Projektmappe, die Sie in OpenDevelop anlegen, wird vertraut: Ich habe ein Konsolenprojekt angelegt und es sofort erstellt.

## Die Projektmappe erweitern {#add-to-the-solution}

- Eine neue Datei oder ein neuer Ordner: Klicken Sie im Bereich **Projekte** mit der rechten Maustaste auf das Projekt und verwenden Sie das Menü **Hinzufügen**.
- Ein weiteres Projekt: Klicken Sie mit der rechten Maustaste auf die Projektmappe und wählen Sie **Hinzufügen**.
- Ein NuGet-Paket: Wählen Sie **Projekt > Pakete verwalten**.

Enthält die Projektmappe mehrere Projekte, die ausgeführt werden können, wählen Sie das zu startende im Bereich **Projekte** aus und dann
**Projekt > Als Startprojekt festlegen**.
