<!-- Generat din OpenDevelop de scripts/generate-walkthroughs.mjs. Nu editați: modificați textul în IDE. -->

# Traduceți un program

Păstrați textele unui program într-un fișier separat și traduceți-le în Traducător.

Acesta este ghidul pas cu pas **Traduceți un program** din IDE. Acolo, **Asistență > Ghiduri pas cu pas** afișează aceiași pași și îi bifează pe cei făcuți. Nu există în versiunea web.

## 1. Creează un program {#create}

Alegeți „Fișier > Nou > Soluție”. În fereastră, alegeți „Console App”, introduceți un nume și creați soluția.

## 2. Puneți textele într-un fișier {#texts}

Faceți clic dreapta pe proiect, alegeți „Adăugare > Element nou” și creați un fișier de resurse gol cu numele Text.resx. Deschideți-l ca text și adăugați aceste linii deasupra lui \</root>:

```xml
<data name="Greeting" xml:space="preserve">
  <value>Hello, {0}!</value>
</data>
```

Apoi marcați acest pas ca terminat.

## 3. Adăugați o limbă {#language}

Creați un al doilea fișier de resurse gol, cu numele Text.fr.resx. Literele dinaintea lui .resx indică limba; fr înseamnă franceză.

Apoi marcați acest pas ca terminat.

## 4. Traduceți {#translate}

Deschideți Text.fr.resx și alegeți fila „Traducător”. Greeting apare în listă ca „Netradus”. Selectați-l, scrieți traducerea și salvați fișierul:

```text
Bonjour, {0} !
```

Dacă omiteți partea dintre acolade, Traducătorul semnalează o problemă.

Apoi marcați acest pas ca terminat.

## 5. Folosiți traducerea {#run}

Înlocuiți textul din Program.cs (Program.vb) cu aceste linii și apăsați F5. Programul salută în franceză:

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

Fără linia cu CurrentUICulture, un program folosește limba sistemului.

## 6. Învățați mai departe {#more}

Un proiect de traducere arată textele din multe fișiere într-o singură listă, păstrează termenii la fel și notează cine a verificat un text.

[Deschide manualul](../../../manual/translation-projects.md)

## Mai multe informații {#read-more}

- [Translate .resx files](../../../manual/translator.md)
