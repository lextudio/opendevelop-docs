# Packen und veröffentlichen

Erweiterungen werden als `.odaddin`-Dateien in GitHub Releases veröffentlicht. Es gibt keine Registrierung und keine zentrale Freigabe.

Erweiterungen benötigen OpenDevelop 6.0.0 oder neuer, nennen Sie das also in Ihrer README und in den Versionshinweisen.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Um den Schritten in der IDE zu folgen, verwenden Sie eine Einführung: [Ein Add-In veröffentlichen](../manual/walkthroughs/publish-extension.md).
<!-- /walkthroughs -->

## Das Paket erstellen {#create-the-package}

```bash
dotnet build -c Release -t:PackOdAddin \
  -p:OpenDevelopDistributionBuild=true \
  -p:OpenDevelopAddinReleaseVersion=1.2.3
```

Das Ergebnis ist `bin/odaddin/<project name>.odaddin`. Die Version wird für Sie in das Manifest geschrieben. Sie muss eine [Semantic Version](https://semver.org/) wie `1.2.3` oder `1.2.3-rc.1` sein.

Um das Paket zu testen, wählen Sie im AddIn Manager **Aus Archiv installieren**.

## Veröffentlichen {#publish-it}

Legen Sie ein Release in einem **öffentlichen** GitHub-Repository an. Sein Tag ist `v`, gefolgt von der Version des Pakets:

```bash
gh release create v1.2.3 bin/odaddin/MyExtension.odaddin
```

- Das Tag und die Version im Paket müssen übereinstimmen. Andernfalls installiert OpenDevelop es nicht.
- Behalten Sie den Dateinamen in jedem Release bei. OpenDevelop erkennt die Erweiterung daran.
- Ein Release kann mehrere Erweiterungen enthalten. Sie teilen sich dann seine Version.
- Kennzeichnen Sie Testversionen als Prereleases. Ein endgültiges Release von OpenDevelop zeigt sie nur, wenn im AddIn Manager **Prereleases anzeigen** aktiviert ist.

## So installieren die Benutzer sie {#how-users-install-it}

Die Benutzer fügen Ihr Repository als `owner/repo` unter **Extras > Optionen > Add-Ins > Vertrauenswürdige Repositorys** hinzu. Danach bietet der AddIn Manager Ihre Erweiterungen und deren Updates an. Sagen Sie den Benutzern, warum sie Ihnen vertrauen können, denn eine Erweiterung läuft mit allen ihren Rechten, selbst in einem eigenen Prozess.

## Andere Wege der Veröffentlichung {#other-ways-to-publish}

Nützliche Erweiterungen unter der MIT-Lizenz können für [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) vorgeschlagen werden, das standardmäßig als vertrauenswürdig gilt. Schlagen Sie eine mit einem Issue „New add-in proposal“ in [lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose) vor. Die Aufnahme ist nicht garantiert. Der [Leitfaden für Beiträge zu OpenDevelop](https://github.com/lextudio/OpenDevelop/blob/master/CONTRIBUTING.md) vergleicht die Möglichkeiten.
