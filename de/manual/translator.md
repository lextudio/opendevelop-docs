# .resx-Dateien übersetzen

Der Übersetzer bearbeitet die Übersetzungen einer App. Er öffnet eine Kulturdatei wie `Text.fr.resx`, die neben der Datei mit den Originaltexten, `Text.resx`, liegt. Wählen Sie die Registerkarte **Übersetzer** der Datei. Er bearbeitet auch `.po`-Dateien von gettext.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Um den Schritten in der IDE zu folgen, verwenden Sie eine Einführung: [Ein Programm übersetzen](walkthroughs/translate-a-program.md).
<!-- /walkthroughs -->

## Was er zeigt {#what-it-shows}

Jede Zeile ist ein Text mit dem Original, Ihrer Übersetzung und einem Status. Ein Text ohne Übersetzung ist **Nicht übersetzt**.

Der Übersetzer prüft außerdem die Übersetzungen: beschädigte Platzhalter wie ein verlorenes `{0}`, die Wörter eines Glossars und Übersetzungen, die voneinander abweichen. Er führt einen Prüfstatus, ersetzt Text nach einer Vorschau, zeigt zum Vergleich eine weitere Sprache neben dem Original und kann die fehlenden Einträge mit dem Agenten übersetzen, den Sie im [Chat](chat.md) gewählt haben. Beim Übersetzen werden die Texte an den Dienst dieses Agenten gesendet. Lesen Sie maschinelle Übersetzungen, bevor Sie sie ausliefern.

## Was ausprobiert wurde {#what-was-tried}

Unter macOS mit Apple Silicon, mit einer Testversion von 6.0.0, über die Automatisierung der IDE: Eine französische Datei mit einem von zwei Texten übersetzt wurde als solche gezählt, das verlorene `{0}` wurde gemeldet, und der Übersetzer plante die Übersetzung des fehlenden Textes. Die Übersetzung habe ich nicht ausgeführt. Die Funktionen Glossar, Prüfung, Ersetzen und Referenz wurden nicht ausprobiert, ebenso wenig Windows und Linux.
