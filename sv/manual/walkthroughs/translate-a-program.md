<!-- Skapad från OpenDevelop av scripts/generate-walkthroughs.mjs. Redigera inte: ändra texten i IDE:n. -->

# Översätt ett program

Ha programmets texter i en egen fil och översätt dem i Översättare.

Det här är genomgången **Översätt ett program** i IDE:n. Där visar **Hjälp > Genomgångar** samma steg och bockar av det du har gjort. Den finns inte i webbversionen.

## 1. Skapa ett program {#create}

Välj "Arkiv > Nytt > Lösning". Välj "Console App" i fönstret, ange ett namn och skapa lösningen.

## 2. Lägg texterna i en fil {#texts}

Högerklicka på projektet, välj "Lägg till > Nytt objekt" och skapa en tom resursfil med namnet Text.resx. Öppna den som text och lägg till de här raderna ovanför \</root>:

```xml
<data name="Greeting" xml:space="preserve">
  <value>Hello, {0}!</value>
</data>
```

Markera sedan steget som klart.

## 3. Lägg till ett språk {#language}

Skapa ytterligare en tom resursfil med namnet Text.fr.resx. Bokstäverna före .resx anger språket; fr är franska.

Markera sedan steget som klart.

## 4. Översätt {#translate}

Öppna Text.fr.resx och välj dess flik "Översättare". Greeting visas i listan som "Inte översatt". Markera den, skriv översättningen och spara filen:

```text
Bonjour, {0} !
```

Om du utelämnar delen inom klamrar rapporterar Översättare ett problem.

Markera sedan steget som klart.

## 5. Använd översättningen {#run}

Ersätt texten i Program.cs (Program.vb) med de här raderna och tryck på F5. Programmet hälsar på franska:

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

Utan raden med CurrentUICulture följer ett program systemets språk.

## 6. Lär dig mer {#more}

Ett översättningsprojekt visar texterna från många filer i en lista, håller termerna enhetliga och registrerar vem som har granskat en text.

[Öppna handboken](../../../manual/translation-projects.md)

## Läs mer {#read-more}

- [Translate .resx files](../../../manual/translator.md)
