<!-- Von scripts/generate-walkthroughs.mjs aus OpenDevelop erzeugt. Nicht bearbeiten: Ändern Sie den Text in der IDE. -->

# Ein Programm übersetzen

Bewahren Sie die Texte eines Programms in einer eigenen Datei auf und übersetzen Sie sie im Übersetzer.

Dies ist die Einführung **Ein Programm übersetzen** der IDE. Dort zeigt **Hilfe > Einführungen** dieselben Schritte und hakt ab, was Sie erledigt haben. In der Webversion gibt es sie nicht.

## 1. Ein Programm erstellen {#create}

Wählen Sie Datei > Neu > Projektmappe. Wählen Sie im Fenster „Konsolen-App“ (Console App), geben Sie einen Namen ein und erstellen Sie die Projektmappe.

## 2. Die Texte in eine Datei legen {#texts}

Klicken Sie mit der rechten Maustaste auf das Projekt, wählen Sie Hinzufügen > Neues Element und erstellen Sie eine leere Ressourcendatei namens Text.resx. Öffnen Sie sie als Text und fügen Sie diese Zeilen über \</root> ein:

```xml
<data name="Greeting" xml:space="preserve">
  <value>Hello, {0}!</value>
</data>
```

Markieren Sie diesen Schritt dann als erledigt.

## 3. Eine Sprache hinzufügen {#language}

Erstellen Sie eine zweite leere Ressourcendatei namens Text.fr.resx. Die Buchstaben vor .resx geben die Sprache an; fr ist Französisch.

Markieren Sie diesen Schritt dann als erledigt.

## 4. Übersetzen {#translate}

Öffnen Sie Text.fr.resx und wählen Sie die Registerkarte „Übersetzer“. Greeting wird als „Nicht übersetzt“ aufgeführt. Wählen Sie den Eintrag aus, schreiben Sie die Übersetzung und speichern Sie die Datei:

```text
Bonjour, {0} !
```

Wenn Sie den Teil in geschweiften Klammern weglassen, meldet der Übersetzer ein Problem.

Markieren Sie diesen Schritt dann als erledigt.

## 5. Die Übersetzung verwenden {#run}

Ersetzen Sie den Text von Program.cs (Program.vb) durch diese Zeilen und drücken Sie F5. Das Programm grüßt auf Französisch:

C#:

```csharp
using System.Globalization;
using System.Resources;

var assembly = typeof(Program).Assembly;
var texts = new ResourceManager(assembly.GetName().Name + ".Text", assembly);
CultureInfo.CurrentUICulture = new CultureInfo("fr");
Console.WriteLine(texts.GetString("Greeting")!, "Ada");
```

Visual Basic:

```vb
Imports System.Globalization
Imports System.Resources

Module Program
    Sub Main()
        Dim assembly = GetType(Program).Assembly
        Dim texts As New ResourceManager(assembly.GetName().Name & ".Text", assembly)
        CultureInfo.CurrentUICulture = New CultureInfo("fr")
        Console.WriteLine(texts.GetString("Greeting"), "Ada")
    End Sub
End Module
```

Ohne die Zeile mit CurrentUICulture richtet sich ein Programm nach der Sprache des Systems.

## 6. Weiterlernen {#more}

Ein Übersetzungsprojekt zeigt die Texte vieler Dateien in einer Liste, hält Begriffe einheitlich und vermerkt, wer einen Text geprüft hat.

[Handbuch öffnen](../../../manual/translation-projects.md)

## Mehr dazu {#read-more}

- [Translate .resx files](../../../manual/translator.md)
