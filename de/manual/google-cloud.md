# Google Cloud

Das Google Cloud-Add-In zeigt den Zustand des Google Cloud-Befehlszeilentools (`gcloud`), listet Ihre Cloud Run-Dienste und deren Protokolle auf und stellt ein Projekt in Cloud Run bereit. Es ist eine Oberfläche für `gcloud`: Es enthält es nicht und fragt nie nach einem Kennwort oder Token und speichert keines.

> **Neu und Vorschau.** Das Add-In ist Teil des Releases `v6.0.2` von [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) und funktioniert mit OpenDevelop 6.0.0 und neuer. Installieren Sie es über den **AddIn Manager**, wie in [Zusätzliche Add-Ins](extra-addins.md) beschrieben.

## Was Sie zuerst brauchen {#what-you-need-first}

- Die [Google Cloud CLI](https://cloud.google.com/sdk/docs/install). Das Add-In sucht `gcloud` in `PATH` und in den üblichen Installationsordnern.
- Ein Google Cloud-Projekt mit aktivierter Abrechnung, um Dienste aufzulisten oder bereitzustellen. Cloud Run ist ein kostenpflichtiger Dienst, auch wenn die Nutzung im kostenlosen Kontingent bleibt.
- Zum Bereitstellen die in diesem Projekt aktivierte **Cloud Run Admin API** und ein Projekt, das Sie als vertrauenswürdigen Ordner geöffnet haben.

## OpenDevelop sagen, wo gcloud ist {#tell-opendevelop-where-gcloud-is}

Wenn `gcloud` an einem Ort installiert ist, an dem das Add-In nicht sucht, wählen Sie es unter **Extras > Optionen > Tools > Google Cloud**. Die Seite zeigt, was die automatische Suche findet. Lassen Sie das Feld leer, um das zu verwenden. Eine von Ihnen gewählte Datei wird ausschließlich verwendet: Existiert sie nicht, sagt das Google Cloud-Fenster das, anstatt ein anderes `gcloud` zu verwenden.

## Ihre Dienste ansehen {#look-at-your-services}

Mit OpenDevelop 6.0.2 und früher kann das Fenster beim ersten Öffnen einen veralteten Hinweis anzeigen. OpenDevelop 6.0.3 behebt das.

1. Wählen Sie **Extras > Google Cloud**. Das Fenster zeigt die `gcloud`-Version, das Konto, das Projekt, die Region und ob Application Default Credentials vorhanden sind.
2. Gibt es kein Konto, wählen Sie **Sign In (gcloud)**. Das führt `gcloud auth login` im Bereich **Terminal** aus, und Sie melden sich im Browser an, wie `gcloud` es verlangt.
3. Die Liste zeigt die Cloud Run-Dienste des Projekts. Wählen Sie einen aus, um seine URL, Bereitschaft und neueste Revision zu sehen, und verwenden Sie **Logs**, um seine neuesten Protokollzeilen im Fenster **Ausgabe** auszugeben, oder **Copy URL**.

Wenn `gcloud` einen Fehler meldet, etwa eine fehlende Berechtigung oder eine nicht aktivierte API, zeigt das Fenster seine Meldung unten an.

## Ein Projekt bereitstellen {#deploy-a-project}

Wählen Sie im Bereich **Projekte** ein Projekt aus und dann **Extras > Deploy to Cloud Run**. Das Add-In fragt nach einem Dienstnamen und einer Region, zeigt den genauen Befehl `gcloud run deploy` und führt ihn nach Ihrer Bestätigung im Bereich **Terminal** aus. Beantworten Sie dort die eigenen Fragen von `gcloud`, etwa ob nicht authentifizierte Anfragen zugelassen werden sollen. Das Add-In sieht das Ergebnis nicht: Wählen Sie danach im Google Cloud-Fenster **Aktualisieren**.

Außerdem gibt es eine Projektvorlage **Cloud Run Web** für eine minimale ASP.NET Core-API, die auf dem von Cloud Run vorgegebenen Port lauscht.

## Was ausprobiert wurde {#what-was-tried}

Das Fenster, die Dienstliste, die Protokolle und die Fehlerzeile wurden in OpenDevelop 6.0 unter macOS mit einem Ersatz für `gcloud` ausprobiert, der feste Antworten liefert. Das Parsen der echten Ausgabe von `gcloud` 596.0.0 wurde gegen ein echtes, in einem Projekt angemeldetes `gcloud` geprüft, und ein echter Cloud Run-Dienst wurde mit denselben Befehlen aufgelistet und seine Protokolle gelesen. **Deploy to Cloud Run** wurde nicht aus der IDE gegen Google Cloud ausgeführt. Windows und Linux wurden nicht ausprobiert.
