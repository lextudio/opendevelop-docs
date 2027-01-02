# AWS Lambda

Das AWS Lambda-Add-In zeigt den Zustand des AWS-Befehlszeilentools (`aws`), listet Ihre Lambda-Funktionen und deren Protokolle auf und stellt ein Projekt in Lambda bereit. Es ist eine Oberfläche für `aws` und für `dotnet lambda`: Es enthält keines der beiden und fragt nie nach einem Kennwort, Schlüssel oder Token und speichert keines.

> **Neu und Vorschau.** Das Add-In ist Teil des Releases `v6.0.2` von [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) und funktioniert mit OpenDevelop 6.0.0 und neuer. Installieren Sie es über den **AddIn Manager**, wie in [Zusätzliche Add-Ins](extra-addins.md) beschrieben.

## Was Sie zuerst brauchen {#what-you-need-first}

- Die [AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html), angemeldet (zum Beispiel mit `aws sso login`) und mit einer Standardregion. Das Add-In sucht `aws` in `PATH` und in den üblichen Installationsordnern.
- Zum Bereitstellen das globale Tool **Amazon.Lambda.Tools** (`dotnet tool install -g Amazon.Lambda.Tools`), eine vorhandene IAM-Rolle für die Funktion und ein Projekt, das Sie als vertrauenswürdigen Ordner geöffnet haben. Lambda ist ein kostenpflichtiger Dienst, auch wenn die Nutzung im kostenlosen Kontingent bleibt.

## OpenDevelop sagen, wo aws ist {#tell-opendevelop-where-aws-is}

Wenn `aws` an einem Ort installiert ist, an dem das Add-In nicht sucht, wählen Sie es unter **Extras > Optionen > Tools > AWS Lambda**. Die Seite zeigt, was die automatische Suche findet. Eine von Ihnen gewählte Datei wird ausschließlich verwendet: Existiert sie nicht, sagt das Fenster das.

## Ihre Funktionen ansehen {#look-at-your-functions}

1. Wählen Sie **Extras > AWS Lambda**. Das Fenster zeigt die `aws`-Version, das Konto, die Region und als wer Sie angemeldet sind.
2. Gibt es keine Identität, wählen Sie **Sign In (SSO)**. Das führt `aws sso login` im Bereich **Terminal** aus.
3. Die Liste zeigt die Lambda-Funktionen der Region. Wählen Sie eine aus, um ihre Laufzeit, ihren Status, ihren Arbeitsspeicher und ihre ARN zu sehen, verwenden Sie **Logs**, um die letzte Stunde ihres Protokolls im Fenster **Ausgabe** auszugeben, oder **Copy ARN**.

Wenn `aws` einen Fehler meldet, etwa eine fehlende Berechtigung, zeigt das Fenster seine Meldung unten an.

## Ein Projekt bereitstellen {#deploy-a-project}

Wählen Sie im Bereich **Projekte** ein Projekt aus und dann **Extras > Deploy to Lambda**. Das Add-In fragt nach einem Funktionsnamen, einer Region und dem **Namen** der IAM-Rolle (nicht ihrer ARN), zeigt den genauen Befehl `dotnet lambda deploy-function` und das Konto, das er verwenden wird, und führt ihn nach Ihrer Bestätigung im Bereich **Terminal** aus. Das Add-In legt die Rolle nicht an und sieht das Ergebnis nicht: Wählen Sie danach **Aktualisieren**.

## Was ausprobiert wurde {#what-was-tried}

Das Fenster, die Funktionsliste, die Protokolle und die Fehlerzeile wurden in OpenDevelop 6.0 unter macOS mit einem Ersatz für `aws` ausprobiert, der feste Antworten liefert. Die Ausgabe des echten `aws` und von `dotnet lambda` wurde **nicht** geprüft: Sie waren auf dem Rechner nicht installiert, daher folgt das Parsen der Dokumentation von AWS. **Deploy to Lambda** wurde nicht gegen AWS ausgeführt. Windows und Linux wurden nicht ausprobiert.
