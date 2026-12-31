# Die .NET-Laufzeit und das .NET SDK

OpenDevelop verwendet .NET in zwei getrennten Rollen. Diese Seite erklärt sie, damit Sie wissen, aus welcher Installation ein Problem stammt. Wie Sie ein SDK wählen, steht unter [OpenDevelop installieren](installation.md#choose-the-net-sdk).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Um den Schritten in der IDE zu folgen, verwenden Sie eine Einführung: [Ein vorhandenes Projekt öffnen](walkthroughs/open-existing-project.md).
<!-- /walkthroughs -->

## Die Laufzeit führt die IDE aus {#the-runtime-runs-the-ide}

OpenDevelop ist selbst ein .NET-Programm. Es benötigt die .NET 11-Laufzeit und wählt sie beim Start. Diese Wahl entscheidet nur, wie die IDE läuft. Sie entscheidet nicht, wie Ihre Projekte erstellt werden.

## Das SDK erstellt Ihre Projekte {#the-sdk-builds-your-projects}

Wiederherstellen, Erstellen, Ausführen, Debuggen und Testen verwenden das unter **Extras > Optionen > Allgemein > .NET SDK** ausgewählte SDK. Haben Sie keines ausgewählt, verwendet OpenDevelop das SDK der .NET-Installation, mit der es gestartet wurde.

OpenDevelop sucht nicht nach einem anderen SDK, wenn ein Build fehlschlägt. Braucht ein Projekt ein neueres SDK, wählen Sie eines in den Optionen; das ist die einzige Stelle, an der die Wahl getroffen wird. Auch Umgebungsvariablen wie `DOTNET_ROOT` überschreiben sie nicht.

## Warum die beiden getrennt gehalten werden {#why-the-two-are-kept-apart}

Ein Build verwendet von Anfang bis Ende ein SDK. Werden in einem Build Teile zweier Installationen gemischt, kann MSBuild mit Fehlern fehlschlagen, die nirgends in die Nähe der Ursache zeigen, etwa `MSB4018` oder `MSB4216`. Den Build beim ausgewählten SDK zu halten vermeidet das und sorgt dafür, dass sich ein Build in OpenDevelop wie `dotnet build` mit demselben SDK verhält.
