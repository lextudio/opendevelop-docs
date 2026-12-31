# Unit-Tests

Der Bereich **Unit-Tests** findet die Tests in Ihrer Projektmappe, führt sie aus und zeigt, welche erfolgreich waren. Er ist links, neben dem Bereich **Projekte**. Ist er nicht sichtbar, öffnen Sie ihn über das Menü **Ansicht**.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Um den Schritten in der IDE zu folgen, verwenden Sie eine Einführung: [Ihren Code testen](walkthroughs/unit-tests.md).
<!-- /walkthroughs -->

## Microsoft.Testing.Platform verwenden {#microsoft-testing-platform}

Der Bereich führt Tests über die [Microsoft.Testing.Platform](https://learn.microsoft.com/dotnet/core/testing/microsoft-testing-platform-intro) aus, den Testrunner, der in das Testprojekt selbst eingebaut ist. Der ältere VSTest-Runner wird nicht unterstützt. Das hat eine Folge für die Projektvorlagen: Die Vorlagen **xUnit Test Project**, **MSTest Test Project** und **NUnit Test Project** des .NET 10 SDK erzeugen VSTest-Projekte. Der Bereich listet deren Tests aus dem Quellcode auf, kann sie aber nicht ausführen und sagt das, mit einem Link zu diesem Abschnitt.

### Ein neues Projekt {#a-new-project}

Vorlagen neuerer .NET SDKs bieten möglicherweise den richtigen Runner als Option im Fenster „Neues Projekt“ an, etwa eine Auswahl xUnit v3 oder eine Testrunner-Option für MSTest und NUnit. Wählen Sie ihn dort. Die Vorlagen von .NET 10 haben für xUnit und NUnit keine solche Option, ändern Sie also nach dem Anlegen des Projekts die Projektdatei.

### Ein vorhandenes VSTest-Projekt {#an-existing-vstest-project}

Ändern Sie die Projektdatei wie folgt und setzen Sie in allen drei Fällen `OutputType` auf `Exe`:

- **xUnit:** Verweisen Sie auf `xunit.v3` anstelle von `xunit` und setzen Sie `UseMicrosoftTestingPlatformRunner` auf `true`. Entfernen Sie die Verweise auf `Microsoft.NET.Test.Sdk` und `xunit.runner.visualstudio`.
- **MSTest:** Setzen Sie `EnableMSTestRunner` auf `true`.
- **NUnit:** Setzen Sie `EnableNUnitRunner` auf `true`.

Erstellen Sie dann die Projektmappe. Der Bereich übernimmt das Projekt nach dem Build.

In OpenDevelop 6.0.0 und früher sieht der Bereich die Änderung erst, wenn Sie die Projektmappe schließen und erneut öffnen.

## Tests ausführen {#run-tests}

![Der Bereich „Unit-Tests“ nach einem erfolgreichen Lauf](../../manual/images/unit-tests.png)

Erstellen Sie zuerst die Projektmappe, denn der Bereich listet die Tests des letzten Builds auf. Verwenden Sie dann das Menü **Analyse > Test**:

| Dazu | Befehl |
|---|---|
| Alle Tests der Projektmappe ausführen | **Analyse > Test > Alle Tests ausführen** |
| Die Tests eines Projekts ausführen | **Analyse > Test > Tests in aktuellem Projekt ausführen** |
| Einen Lauf anhalten | **Analyse > Test > Tests abbrechen** |

Dieselben Befehle stehen in der Symbolleiste des Bereichs. Um nur einige Tests auszuführen, klicken Sie im Bereich mit der rechten Maustaste auf ein Projekt, eine Klasse oder einen Test und wählen **Tests starten**.

Ein grüner Kreis ist ein erfolgreicher Test, ein roter ein fehlgeschlagener. Die Zeile am unteren Rand des Bereichs zählt sie. Der Bereich **Ausgabe** enthält in seiner Kategorie **Unit-Tests** den Text des Laufs, mit einer Zeile für jeden Test.

## Einen Test debuggen {#debug-a-test}

Klicken Sie im Bereich mit der rechten Maustaste auf einen Test und wählen Sie **Mit Debugger starten**. Der Debugger hält an den gesetzten Haltepunkten an, wie bei einem Programm, und in der Zeile des Tests, in der eine Assertion fehlschlägt. Siehe [Debuggen](debugging.md).

## Zu einem Test gehen {#go-to-a-test}

Klicken Sie im Bereich mit der rechten Maustaste auf einen Test und wählen Sie **Gehe zu Definition**, um seinen Quellcode zu öffnen.

## Optionen {#options}

**Extras > Optionen > Tools > Unit-Tests** enthält die Optionen des Bereichs.
