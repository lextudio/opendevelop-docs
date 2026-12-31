# GitHub

OpenDevelop kann Ihre Repositorys bei GitHub anzeigen und eines davon klonen und öffnen. Diese Seite behandelt die Desktopversion. Die [Webversion](web.md#git) meldet sich anders an.

Sie brauchen kein Konto bei GitHub, um OpenDevelop zu verwenden, und es fordert Sie nie von selbst zur Anmeldung auf.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Um den Schritten in der IDE zu folgen, verwenden Sie eine Einführung: [Mit GitHub arbeiten](walkthroughs/use-github.md).
<!-- /walkthroughs -->

## Was eine Anmeldung bringt {#what-a-sign-in-adds}

| Dazu | Ohne Anmeldung | Angemeldet |
|---|---|---|
| Projekte anlegen, bearbeiten, erstellen und debuggen | Ja | Ja |
| Öffentliche Repositorys klonen | Ja | Ja |
| Ihre Repositorys sehen und durchsuchen | Nein | Ja |
| Private Repositorys klonen | Wenn Git sich anmelden kann | Ja |
| Änderungen zu GitHub pushen | Wenn Git sich anmelden kann | Wenn Git sich anmelden kann |

Die Anmeldung ist für die Liste und das Klonen. Wenn Sie später pullen oder pushen, verwendet `git` seine eigene Anmeldung, wie in einem Terminal.

## Ein Repository klonen und öffnen {#clone-and-open-a-repository}

Sie brauchen `git` auf Ihrem Computer.

1. Wählen Sie **Datei > GitHub-Repository öffnen** oder die Schaltfläche auf der Startseite.
2. Wählen Sie eines Ihrer Repositorys aus. **Repositorys durchsuchen** und die Liste der Besitzer verkürzen die Liste. Für jedes andere Repository geben Sie `owner/name` oder seine Adresse auf github.com in **Repository** ein.
3. Wählen Sie bei Bedarf einen anderen **Branch** oder **Ordner**.
4. Wählen Sie **Klonen**.

**Abbrechen** beendet einen laufenden Klonvorgang und entfernt seinen neuen Ordner.

OpenDevelop holt auch die Submodule. Dann öffnet es die Projektmappe, sonst ein Projekt oder die `README.md`. Ist das Repository bereits im Ordner, heißt die Schaltfläche **Öffnen**.

Ein für OpenDevelop neuer Ordner fragt möglicherweise zuerst nach Ihrem [Vertrauen](workspace-trust.md).

## Anmelden {#sign-in}

1. Wählen Sie **Anmelden** am rechten Ende der Menüzeile. Eine Tabelle zeigt, was die Anmeldung bringt.
2. Wählen Sie dort **Anmelden**. OpenDevelop zeigt einen Code.
3. Wählen Sie **Code kopieren und GitHub öffnen**. Ihr Browser öffnet sich.
4. Geben Sie den Code bei GitHub ein und erlauben Sie die App **OpenDevelop Desktop**. Sie darf Ihre Repositorys nur lesen. Die Webversion verwendet eine andere App.

Ihr Bild und Name ersetzen dann **Anmelden**. Geben Sie nur einen Code ein, den OpenDevelop Ihnen zeigt, nie einen, den Ihnen jemand schickt.

OpenDevelop erhält nie Ihr Kennwort. Es bewahrt die Anmeldung im Geheimnisspeicher Ihres Systems auf, sodass Sie nach einem Neustart angemeldet bleiben:

| System | Speicher |
|---|---|
| Windows | Anmeldeinformationsverwaltung |
| macOS | Schlüsselbund |
| Linux | Der Schlüsselbund Ihres Desktops, über das Programm `secret-tool`. Ohne dieses Programm endet die Anmeldung mit OpenDevelop |

## Wenn ein privates Repository fehlt {#if-a-private-repository-is-missing}

OpenDevelop sieht nur die privaten Repositorys, auf die Sie der App Zugriff gewährt haben:

1. Klicken Sie auf Ihren Namen in der Menüzeile und wählen Sie **Zugriff auf Repositorys verwalten**.
2. Wählen Sie bei GitHub das Konto oder die Organisation und dann die Repositorys. Eine Organisation muss dies möglicherweise genehmigen.
3. Kehren Sie zu **GitHub-Repository öffnen** zurück und wählen Sie **Aktualisieren**.

## Abmelden {#sign-out}

Klicken Sie auf Ihren Namen und wählen Sie **Abmelden**. Das löscht die Anmeldung von Ihrem Computer. Um auch die Berechtigung zurückzunehmen, entfernen Sie **OpenDevelop Desktop** in [Ihren Einstellungen bei GitHub](https://github.com/settings/apps/authorizations).

Diese Seite wurde anhand des Quellcodes geschrieben. Noch hat sich niemand in der Desktopversion mit einem echten Konto angemeldet, und ich habe auch die anderen Schritte nicht ausprobiert.
