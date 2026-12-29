<!-- Von scripts/generate-walkthroughs.mjs aus OpenDevelop erzeugt. Nicht bearbeiten: Ändern Sie den Text in der IDE. -->

# Versionen mit Git verwalten

Sehen Sie, was Sie geändert haben, committen Sie es und finden Sie es im Verlauf wieder.

Dies ist die Einführung **Versionen mit Git verwalten** der IDE. Dort zeigt **Hilfe > Einführungen** dieselben Schritte und hakt ab, was Sie erledigt haben.

## 1. Ein Repository öffnen {#open}

Öffnen Sie eine Projektmappe, deren Ordner ein Git-Repository ist. Führen Sie für eine neue Projektmappe zuerst diese Befehle im Bereich „Terminal“ aus:

```bash
git init
dotnet new gitignore
```

## 2. Eine Datei ändern {#change}

Ändern Sie einige Zeilen im Editor und speichern Sie die Datei. Der Rand zeigt, welche Zeilen neu oder geändert sind.

## 3. Die Änderungen ansehen {#changes}

Der Bereich „Git-Änderungen“ listet die geänderten Dateien auf. Doppelklicken Sie auf eine, um sie mit dem letzten Commit zu vergleichen.

Schaltfläche in der IDE: **Git-Änderungen anzeigen**

## 4. Committen {#commit}

Stagen Sie im Bereich „Git-Änderungen“ mit der Plus-Schaltfläche die Dateien, die zusammengehören. Beschreiben Sie kurz, was Sie getan haben, und wählen Sie „Commit“. Markieren Sie diesen Schritt dann als erledigt.

## 5. Den Verlauf ansehen {#history}

Die Git Workbench zeigt alle Commits und Branches. Wählen Sie einen Commit aus, um zu sehen, was er geändert hat.

Schaltfläche in der IDE: **Git Workbench öffnen**

## 6. In einem Branch arbeiten {#branch}

In einem Branch können Sie etwas ausprobieren, ohne die Hauptversion zu berühren. Klicken Sie in der Git Workbench mit der rechten Maustaste auf den neuesten Commit und erstellen Sie einen Branch. Um zu einem anderen Branch zurückzukehren, doppelklicken Sie auf seinen Namen. Markieren Sie diesen Schritt dann als erledigt.

## Mehr dazu {#read-more}

- [Git](../../../manual/git.md)
