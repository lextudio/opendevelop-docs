<!-- Von scripts/generate-walkthroughs.mjs aus OpenDevelop erzeugt. Nicht bearbeiten: Ändern Sie den Text in der IDE. -->

# Eine OpenAvalon-App veröffentlichen

Erstellen Sie ein Paket Ihres Programms, das andere installieren können.

Dies ist die Einführung **Eine OpenAvalon-App veröffentlichen** der IDE. Dort zeigt **Hilfe > Einführungen** dieselben Schritte und hakt ab, was Sie erledigt haben. In der Webversion gibt es sie nicht.

## 1. Programm öffnen oder erstellen {#create}

Öffnen Sie Ihr OpenAvalon-Projekt, oder wählen Sie Datei > Neu > Projektmappe und dann „OpenAvalon WPF Application“.

## 2. Prüfen, ob es funktioniert {#run}

Drücken Sie F5 und probieren Sie das Programm aus. Schließen Sie es dann.

## 3. Den Assistenten starten {#wizard}

Wählen Sie das Projekt im Bereich „Projekte“ aus und drücken Sie diese Schaltfläche, oder klicken Sie mit der rechten Maustaste auf das Projekt und wählen Sie „Veröffentlichen“. Wählen Sie, was andere erhalten: Ein .msix-Paket wird unter Windows erstellt, eine .app oder .dmg unter macOS, ein .deb-Paket unter Linux und macOS.

Schaltfläche in der IDE: **Veröffentlichen**

## 4. Die Anwendung beschreiben {#about}

Geben Sie den Namen, die Anwendungs-ID und die Version ein. Die ID bleibt für alle Versionen gleich, zum Beispiel com.example.myapp. Diese Werte werden in der Projektdatei gespeichert. Geben Sie für ein Linux-Paket auch den Betreuer ein.

## 5. Über die Signatur entscheiden {#sign}

Ein signiertes Paket wird ohne Warnung installiert. Dafür brauchen Sie ein Zertifikat für Windows oder eine Developer ID von Apple für macOS. Solange Sie den Assistenten ausprobieren, können Sie die Signatur weglassen.

## 6. Das Paket erhalten {#result}

Die letzte Seite erstellt das Paket. „Im Ordner anzeigen“ führt zur Datei. Die Seite zeigt auch den Befehl, den Sie in eigenen Skripts verwenden können.

## 7. Auf einem anderen Computer testen {#try}

Installieren Sie das Paket auf einem Computer ohne .NET SDK. Erhöhen Sie die Version, bevor Sie erneut veröffentlichen.

## Mehr dazu {#read-more}

- [Publish a program](../../../manual/publishing.md)
