# Add-Ins

Add-Ins fügen OpenDevelop Funktionen hinzu, etwa einen Designer oder eine Sprache. OpenDevelop bringt viele mit. Der **AddIn Manager** installiert weitere und kann sie auch aktualisieren und entfernen.

Öffnen Sie ihn mit **Extras > AddIn Manager**.

![Der AddIn Manager](../../manual/images/addin-manager.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Um den Schritten in der IDE zu folgen, verwenden Sie eine Einführung: [Ein Add-In veröffentlichen](walkthroughs/publish-extension.md).
<!-- /walkthroughs -->

## Die Listen {#the-lists}

Der Manager hat drei Listen:

- **Installiert** zeigt die Add-Ins, die Sie installiert haben. Wählen Sie **Vorinstallierte AddIns anzeigen**, um auch die mit OpenDevelop ausgelieferten zu sehen.
- **Verfügbar** zeigt Add-Ins, die Sie installieren können.
- **Updates** zeigt neuere Versionen Ihrer Add-Ins.

Geben Sie etwas in das Feld **Suchen** ein, um eine Liste einzugrenzen.

## Ein Add-In installieren {#install-an-addin}

Wählen Sie ein Add-In unter **Verfügbar** aus und wählen Sie **Installieren**. Um ein Add-In aus einer Datei zu installieren, wählen Sie **Aus Archiv installieren** und dann seine Datei `.odaddin` oder `.addin`. Wenn Sie eine `.odaddin`-Datei mit **Datei > Öffnen > Datei** öffnen, fragt OpenDevelop ebenfalls, ob sie installiert werden soll; das habe ich nicht ausprobiert. Eine Änderung wird wirksam, nachdem Sie OpenDevelop neu gestartet haben. Ein Add-In wird mit **Deaktivieren** ausgeschaltet und mit **Deinstallieren** entfernt.

## Woher Add-Ins kommen {#where-addins-come-from}

Der Manager listet die Add-Ins auf, die auf GitHub von Repositorys veröffentlicht werden, denen Sie vertrauen. OpenDevelop 6.0 vertraut von Anfang an `lextudio/opendevelop-addins`. Weitere fügen Sie unter **Extras > Optionen > Add-Ins > Vertrauenswürdige Repositorys** als `owner/repository` hinzu. Unter **Extras > Optionen > Add-Ins > Allgemein** gibt es die Option, automatisch nach Updates zu suchen.

Ein Add-In läuft innerhalb von OpenDevelop mit all Ihren Rechten und kann daher alles tun, was Sie können. Vertrauen Sie nur Repositorys, deren Autoren Sie kennen.

Ein Add-In, das Ihr System nicht unterstützt, wird bei der Installation abgelehnt, mit einer Meldung, die die unterstützten Systeme nennt.

## Add-Ins aus dem Repository opendevelop-addins {#addins-from-the-opendevelop-addins-repository}

Das Repository `lextudio/opendevelop-addins` veröffentlicht die Add-Ins, die nicht im OpenDevelop-Paket enthalten sind, etwa einen HTTP-Client, einen Profiler, Code-Abdeckung, C++-Projekte und den Workflow Designer. Sie sind weniger stabil und werden weniger unterstützt als die mit OpenDevelop ausgelieferten Add-Ins. [Zusätzliche Add-Ins (Vorschau)](extra-addins.md) listet sie auf und beschreibt, was beim Ausprobieren zu sehen war.

## Eigene schreiben {#write-your-own}

Siehe den [Leitfaden zur Erweiterbarkeit](../extensibility/README.md).
