<!-- Von scripts/generate-walkthroughs.mjs aus OpenDevelop erzeugt. Nicht bearbeiten: Ändern Sie den Text in der IDE. -->

# Branches in Git mergen

Arbeiten Sie an zwei Branches, mergen Sie sie und lösen Sie einen Konflikt.

Dies ist die Einführung **Branches in Git mergen** der IDE. Dort zeigt **Hilfe > Einführungen** dieselben Schritte und hakt ab, was Sie erledigt haben. In der Webversion gibt es sie nicht.

## 1. Ein Repository zum Üben öffnen {#open}

Öffnen Sie eine Projektmappe in einem Git-Repository, in dem Sie etwas ausprobieren können und alles committet ist. Die Einführung „Versionen mit Git verwalten“ zeigt, wie Sie eines anlegen.

## 2. Einen Branch erstellen {#branch}

Klicken Sie mit der rechten Maustaste auf den neuesten Commit, wählen Sie „Branch erstellen“ und nennen Sie den Branch idea. OpenDevelop zeigt im Graphen, auf welchem Branch Sie sind.

Schaltfläche in der IDE: **Git Workbench öffnen**

## 3. Auf dem Branch committen {#first}

Achten Sie darauf, dass idea ausgecheckt ist: Falls nicht, doppelklicken Sie im Graphen auf den Namen. Ändern Sie eine Zeile einer Datei, speichern Sie die Datei und committen Sie sie im Bereich „Git-Änderungen“.

Markieren Sie diesen Schritt dann als erledigt.

## 4. Dieselbe Zeile im Hauptbranch ändern {#second}

Doppelklicken Sie im Graphen auf den Namen des Hauptbranchs. Die Datei hat wieder ihren alten Text. Ändern Sie dieselbe Zeile auf andere Weise, speichern und committen Sie.

Markieren Sie diesen Schritt dann als erledigt.

## 5. Merge {#merge}

Klicken Sie im Graphen mit der rechten Maustaste auf idea und wählen Sie „In aktuellen Branch mergen“. Beide Branches haben dieselbe Zeile geändert, daher kann Git nicht entscheiden, und der Bereich „Git-Änderungen“ zeigt einen Konflikt. „Vorgang abbrechen“ würde zum vorherigen Stand zurückführen.

Markieren Sie diesen Schritt dann als erledigt.

## 6. Den Konflikt lösen {#resolve}

Doppelklicken Sie im Bereich „Git-Änderungen“ auf die Datei. Oben stehen die beiden Versionen, darunter das Ergebnis. Wählen Sie „Links“, „Rechts“ oder „Beide“, oder schreiben Sie die Zeile selbst. Wählen Sie dann „Als gelöst markieren“ und im Bereich „Git-Änderungen“ „Fortsetzen“.

Markieren Sie diesen Schritt dann als erledigt.

## 7. Das Ergebnis ansehen {#look}

Der Graph zeigt, wie die beiden Branches zusammenkommen. Sie brauchen idea nicht mehr: Klicken Sie mit der rechten Maustaste auf den Namen, um den Branch zu löschen. Ihre Commits bleiben erhalten.

Schaltfläche in der IDE: **Git Workbench öffnen**

## Mehr dazu {#read-more}

- [Git](../../../manual/git.md)
