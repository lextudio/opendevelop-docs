# Git

OpenDevelop zeigt den Git-Status Ihrer Dateien. Außerdem hat es zwei Ansichten für ein Repository:

- **[Git-Änderungen](#stage-and-commit)** stagt und committet Ihre Änderungen.
- **[Git Workbench](#git-workbench)** zeigt den Graphen aller Commits und arbeitet mit Branches, Tags und Stash-Einträgen.

Beide verwenden das `git` Ihres Computers, mit Ihren Einstellungen, Ihrer Anmeldung und Ihren Hooks. Findet OpenDevelop es nicht, [geben Sie seinen Pfad an](#options).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Um den Schritten in der IDE zu folgen, verwenden Sie eine Einführung: [Versionen mit Git verwalten](walkthroughs/use-git.md), [Branches in Git mergen](walkthroughs/git-branches.md), [Mit GitHub arbeiten](walkthroughs/use-github.md).
<!-- /walkthroughs -->

## Was der Bereich „Projekte“ zeigt {#what-the-projects-pad-shows}

Wenn der Ordner einer Projektmappe ein Git-Repository ist, hat eine geänderte Datei im Bereich **Projekte** eine kleine Markierung an ihrem Symbol.

![Eine im Bereich „Projekte“ markierte geänderte Datei](../../manual/images/git.png)

## Geänderte Zeilen im Editor {#changed-lines-in-the-editor}

In einer von Git verfolgten Datei markiert ein Balken im Rand links neben dem Code die Zeilen, die vom letzten Commit abweichen:

| Farbe | Bedeutung |
|---|---|
| Grün | Hinzugefügte Zeilen |
| Blau | Geänderte Zeilen und die Zeile über entfernten Zeilen |
| Gelb | Seit dem letzten Speichern der Datei geänderte Zeilen |

Eine hinzugefügte Zeile neben einer geänderten wird als Teil der Änderung blau markiert. Die Balken erscheinen auch bei einer Datei, die nicht in der geöffneten Projektmappe ist.

Zeigt man auf einen Balken, soll ein Popup die committete Version dieser Zeilen zeigen; das wurde nicht ausprobiert.

## Befehle {#commands}

Klicken Sie im Bereich **Projekte** mit der rechten Maustaste auf eine Projektmappe, ein Projekt, einen Ordner oder eine Datei. Diese Befehle stehen am Ende des Menüs:

| Dazu | Befehl | Was sich öffnet |
|---|---|---|
| Änderungen committen | **Git Commit** | **Git-Änderungen** |
| Sehen, was sich geändert hat | **Git Diff** | Der [Vergleich](#compare-a-file) einer Datei, oder bei einem Ordner **Git-Änderungen** |
| Den Verlauf lesen | **Git Show Log** | Das Protokoll im Bereich **Ausgabe** |
| Den Graphen des Repositorys sehen | **In Git Workbench anzeigen** | **Git Workbench** |

## Stagen und committen {#stage-and-commit}

Öffnen Sie **Ansicht > Git-Änderungen**. Der Bereich ist rechts.

Ab 6.0.1 wählen Sie, wenn die Projektmappe oder der geöffnete Ordner in keinem Git-Repository liegt, im Bereich **Git-Repository erstellen**. Es legt das Repository in diesem Ordner an, fügt eine `.gitignore` für .NET hinzu, falls keine vorhanden ist, und committet nichts. Der erste Branch heißt so, wie es Ihre Git-Einstellung `init.defaultBranch` vorgibt. Der Arbeitsbereich muss [vertrauenswürdig](first-project.md#open-a-project-you-already-have) sein.

1. Zeigen Sie unter **Not staged** auf eine Datei und wählen Sie **Stagen**, oder **Alle stagen** über der Liste.
2. Schreiben Sie die Commit-Nachricht.
3. Wählen Sie **Commit**, oder drücken Sie Strg+Enter in der Nachricht.

Um den letzten Commit zu korrigieren, wählen Sie zuerst **Amend**. Ist die Nachricht leer, trägt OpenDevelop die des letzten Commits ein.

**Änderungen verwerfen** verwirft, was nicht gestagt ist. OpenDevelop fragt Sie zweimal. Neue Dateien werden gelöscht. Das lässt sich nicht rückgängig machen.

Die Schaltflächen oben führen Fetch, Pull, Push und Stash aus. Eine Zahl an **Pull** oder **Push** sagt, wie viele Commits warten.

Ab 6.0.1 zeigt der Bereich nach einem Commit dessen Hash und Betreff. In einem Repository ohne Remote sind **Fetch**, **Pull** und **Push** ausgegraut.

Eine Datei erscheint in der Liste, sobald Sie sie in OpenDevelop speichern, anlegen, löschen oder umbenennen.

## Eine Datei vergleichen {#compare-a-file}

Doppelklicken Sie in **Git-Änderungen** oder in den Details eines Commits auf eine Datei. Eine Registerkarte zeigt die ganze Datei davor und danach nebeneinander. Alt+Pfeil nach unten und Alt+Pfeil nach oben gehen zur nächsten und zur vorherigen Änderung.

![Rechts die Git-Änderungen und der Vergleich von Program.cs](../../manual/images/git-changes.png)

Bei nicht committeten Änderungen müssen Sie nicht die ganze Datei nehmen:

- **Eine Änderung:** Verwenden Sie die Schaltflächen zwischen den beiden Seiten, um sie zu stagen, zu unstagen oder zu verwerfen.
- **Einige Zeilen:** Markieren Sie sie, klicken Sie mit der rechten Maustaste und wählen Sie **Ausgewählte Zeilen stagen**, **Ausgewählte Zeilen unstagen** oder **Ausgewählte Zeilen verwerfen**.

Eine Datei, die kein UTF-8-Text ist, kann nur als Ganzes gestagt werden.

## Git Workbench {#git-workbench}

Öffnen Sie **Ansicht > Git Workbench**. Eine Registerkarte zeigt die neuesten 300 Commits mit ihren Branches, Tags und Stash-Einträgen. **Mehr laden** holt ältere.

![Der Graph eines kleinen Repositorys in Git Workbench](../../manual/images/git-workbench.png)

| Dazu | So geht es |
|---|---|
| Einen Commit und seine Dateien sehen | Ihn auswählen |
| Zwei Commits vergleichen | Beide auswählen |
| Einen Commit suchen | Nachricht, Autor, Branch, Tag oder Hash in **Commits suchen** eingeben und Enter drücken. Es wird nur in den geladenen Commits gesucht |
| Einen Branch anzeigen oder die Remote-Branches ausblenden | Die Liste der Branches und **Remote-Branches anzeigen** in der Symbolleiste verwenden |
| Einen Branch oder ein Tag erstellen, cherry-picken, reverten, auschecken oder zurücksetzen | Mit der rechten Maustaste auf einen Commit klicken |
| Einen Branch auschecken, mergen, rebasen, pushen, umbenennen oder löschen | Mit der rechten Maustaste auf seinen Namen im Graphen klicken. Ein Doppelklick checkt ihn aus |
| Einen Stash-Eintrag anwenden oder verwerfen | Mit der rechten Maustaste darauf klicken |

Bevor ein Befehl Arbeit verliert, Commits umschreibt oder ein Remote ändert, fragt OpenDevelop Sie.

Hat eine geöffnete Datei Text, den Sie nicht gespeichert haben, fragen ein Checkout und ein Hard Reset zuerst. **Abbrechen** behält den Text.

Hat das Repository Submodule, wählen Sie eines davon in der Liste der Repositorys.

### Sehen, welche Tags gepusht sind {#see-which-tags-are-pushed}

| Der Graph zeigt | Das Tag |
|---|---|
| `v1.0 \| origin` | Ist auf dem Remote `origin` |
| `v1.0 \| ↑` | Ist auf keinem Remote |
| `v1.0 \| origin ≠` | Liegt auf `origin` auf einem anderen Commit |
| `v1.0` | Unbekannt. Wählen Sie **Aktualisieren**, um das Remote zu fragen |

Wenn Sie einen Branch pushen, bietet OpenDevelop die Tags an, die das Remote nicht hat, wählt sie aber nicht aus: Ein Tag kann ein Release starten. Um ein einzelnes Tag zu pushen oder zu löschen, klicken Sie mit der rechten Maustaste darauf.

## Konflikte auflösen {#resolve-conflicts}

Wenn ein Merge, Rebase, Cherry-Pick oder Revert an einem Konflikt anhält, öffnet sich **Git-Änderungen** und zeigt **Fortsetzen** und **Vorgang abbrechen**.

1. Doppelklicken Sie auf eine Datei mit Konflikt. Die beiden Seiten sind oben, das Ergebnis darunter.
2. Wählen Sie für jeden Konflikt links neben dem Ergebnis **Links**, **Rechts** oder **Beide**, oder bearbeiten Sie das Ergebnis. Alt+Pfeil nach unten geht zum nächsten Konflikt, Alt+Pfeil nach oben zum vorherigen.
3. Wenn **Conflicts left** 0 ist, wählen Sie **Als gelöst markieren**. Das speichert die Datei, stagt sie und schließt die Registerkarte.
4. Wenn alle Dateien aufgelöst sind, wählen Sie **Fortsetzen** in **Git-Änderungen**. Nach einem Merge erzeugt das den Merge-Commit.

![Drei Konflikte in Plant.cs, mit Links, Rechts und Beide neben jedem](../../manual/images/git-merge.png)

Um bei einer ganzen Datei eine Seite zu übernehmen, klicken Sie in **Git-Änderungen** mit der rechten Maustaste darauf und wählen **Eine Seite verwenden**. Das ist auch der Weg für Bilder und für eine Datei, die eine Seite gelöscht hat.

**Vorgang abbrechen** kehrt zum vorherigen Zustand zurück. Die aufgelösten Konflikte gehen verloren.

## Optionen {#options}

Unter **Extras > Optionen > Git AddIn**:

| Option | Standard |
|---|---|
| **Neue Dateien automatisch zu Git hinzufügen** | Ein |
| **Gelöschte Dateien automatisch aus Git entfernen** | Ein |
| **Pfad zu git (leer: suchen)** | Leer |
| **Git Workbench: Anzahl der Commits, die auf einmal geladen werden** | 300 |
| **Git Workbench: beim Öffnen eines Repositorys die Tags der Remotes abfragen, um anzuzeigen, welche gepusht sind** | Ein |

## Einschränkungen {#limits}

- In einem Ordner, dem Sie nicht [vertrauen](workspace-trust.md), können Sie das Repository ansehen, aber nicht ändern: `git` kann Programme starten, die das Repository nennt.
- Es gibt keinen interaktiven Rebase, und Sie können keine Remotes hinzufügen oder bearbeiten.
- Die [Webversion](web.md) hat diese Ansichten auch, für Repositorys von GitHub. Sie hat [keine Hooks, kein SSH und kein Git LFS](web.md#git).

Die Entwickler haben diese Ansichten unter Windows und macOS ausprobiert und die Registerkarte, die [Konflikte auflöst](#resolve-conflicts), nur unter Windows. Ich habe sie nicht ausprobiert.

## Andere Git-Arbeiten {#other-git-work}

Für alles andere öffnen Sie den Bereich **Terminal** und verwenden dort `git`. **Git Workbench** zeigt das Ergebnis von selbst. Mit **Im Terminal öffnen** startet das Terminal im Ordner des Projekts, auf das Sie mit der rechten Maustaste klicken.

Um ein Repository von GitHub zu klonen, siehe [GitHub](github.md).
