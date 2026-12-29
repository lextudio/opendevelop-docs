<!-- Von scripts/generate-walkthroughs.mjs aus OpenDevelop erzeugt. Nicht bearbeiten: Ändern Sie den Text in der IDE. -->

# Code mit einer Vorlage generieren

Lassen Sie eine T4-Vorlage Code schreiben, der von Hand mühsam zu schreiben wäre.

Dies ist die Einführung **Code mit einer Vorlage generieren** der IDE. Dort zeigt **Hilfe > Einführungen** dieselben Schritte und hakt ab, was Sie erledigt haben. In der Webversion gibt es sie nicht.

## 1. Ein Programm erstellen {#create}

Wählen Sie Datei > Neu > Projektmappe. Wählen Sie im Fenster „Konsolen-App“ (Console App), geben Sie einen Namen ein und erstellen Sie die Projektmappe.

## 2. Die Vorlage schreiben {#template}

Klicken Sie im Bereich „Projekte“ mit der rechten Maustaste auf das Projekt und wählen Sie Hinzufügen > Neues Element. Wählen Sie „Text Template (.tt)“, geben Sie den Namen Planets.tt ein und ersetzen Sie den Text der Datei durch diese Zeilen:

```text
<#@ template language="C#" #>
<#@ output extension=".cs" #>
static class Planets
{
<# foreach (var name in new[] { "Mercury", "Venus", "Earth" }) { #>
    public const string <#= name #> = "<#= name #>";
<# } #>
}
```

Text zwischen \<# und #> ist C#-Code, der ausgeführt wird. Alles andere kommt in das Ergebnis.

Speichern Sie die Datei, und markieren Sie diesen Schritt dann als erledigt.

## 3. Die Vorlage ausführen {#process}

Der Befehl führt alle Vorlagen der Projektmappe aus und schreibt Planets.cs neben Planets.tt. Das Speichern der Vorlage bewirkt dasselbe.

Schaltfläche in der IDE: **T4-Vorlagen verarbeiten**

## 4. Den generierten Code verwenden {#use}

Ersetzen Sie den Text von Program.cs durch diese Zeile und drücken Sie F5. Das Programm gibt Earth aus:

```csharp
Console.WriteLine(Planets.Earth);
```

Fügen Sie der Vorlage einen Planeten hinzu und speichern Sie sie, dann hat ihn auch die Klasse. Ändern Sie Planets.cs nie von Hand.

## Mehr dazu {#read-more}

- [Text templates (T4)](../../../manual/text-templates.md)
