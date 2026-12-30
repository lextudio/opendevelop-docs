<!-- Laget fra OpenDevelop av scripts/generate-walkthroughs.mjs. Ikke rediger: endre teksten i IDE-en. -->

# Oversett et program

Ha tekstene til et program i en egen fil og oversett dem i Oversetter.

Dette er gjennomgangen **Oversett et program** i IDE-en. Der viser **Hjelp > Gjennomganger** de samme trinnene og krysser av det du har gjort. Den finnes ikke i nettversjonen.

## 1. Opprett et program {#create}

Velg "Fil > Ny > Løsning". I vinduet velger du "Console App", skriver inn et navn og oppretter løsningen.

## 2. Legg tekstene i en fil {#texts}

Høyreklikk på prosjektet, velg "Legg til > Nytt element" og opprett en tom ressursfil med navnet Text.resx. Åpne den som tekst og legg til disse linjene over \</root>:

```xml
<data name="Greeting" xml:space="preserve">
  <value>Hello, {0}!</value>
</data>
```

Merk deretter trinnet som fullført.

## 3. Legg til et språk {#language}

Opprett en ny tom ressursfil med navnet Text.fr.resx. Bokstavene foran .resx angir språket; fr er fransk.

Merk deretter trinnet som fullført.

## 4. Oversett {#translate}

Åpne Text.fr.resx og velg fanen "Oversetter" i den. Greeting står i listen som "Ikke oversatt". Velg den, skriv oversettelsen og lagre filen:

```text
Bonjour, {0} !
```

Hvis du utelater delen i klammeparenteser, melder Oversetter om et problem.

Merk deretter trinnet som fullført.

## 5. Bruk oversettelsen {#run}

Erstatt teksten i Program.cs (Program.vb) med disse linjene og trykk på F5. Programmet hilser på fransk:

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

Uten linjen med CurrentUICulture følger et program språket i systemet.

## 6. Lær mer {#more}

Et oversettelsesprosjekt viser tekstene fra mange filer i én liste, holder termene like og registrerer hvem som har kontrollert en tekst.

[Åpne håndboken](../../../manual/translation-projects.md)

## Les mer {#read-more}

- [Translate .resx files](../../../manual/translator.md)
