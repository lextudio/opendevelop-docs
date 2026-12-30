<!-- Skapad från OpenDevelop av scripts/generate-walkthroughs.mjs. Redigera inte: ändra texten i IDE:n. -->

# Använd ett NuGet-paket

Hitta ett bibliotek som andra har skrivit, lägg till det i ditt program och använd det.

Det här är genomgången **Använd ett NuGet-paket** i IDE:n. Där visar **Hjälp > Genomgångar** samma steg och bockar av det du har gjort.

## 1. Skapa ett program {#create}

Välj "Arkiv > Nytt > Samling". Välj "Console App" i fönstret, ange ett namn och skapa lösningen.

## 2. Lägg till ett paket {#add}

Sök efter Humanizer.Core på fliken "Tillgängliga" och markera raden "Humanizer Locale (en)". Till höger ser du ID:t Humanizer.Core, vem som har skrivit paketet och vilken licens det har. Välj "Lägg till" på raden.

Knapp i IDE:n: **Hantera paket**

## 3. Se vad som har ändrats {#look}

Högerklicka på projektet och välj "Redigera projektfil". En rad med PackageReference anger paketet och dess version. Alla som bygger projektet får samma paket.

Markera sedan steget som klart.

## 4. Använd paketet {#use}

Ersätt texten i Program.cs (Program.vb) med de här raderna:

C#:

```csharp
using Humanizer;

Console.WriteLine(DateTime.UtcNow.AddHours(-3).Humanize());
Console.WriteLine("case".ToQuantity(5));
```

Visual Basic:

```vb
Imports Humanizer

Module Program
    Sub Main()
        Console.WriteLine(Date.UtcNow.AddHours(-3).Humanize())
        Console.WriteLine("case".ToQuantity(5))
    End Sub
End Module
```

Markera sedan steget som klart.

## 5. Kör programmet {#run}

Tryck på F5. Programmet skriver ut "3 hours ago" och "5 cases".

## 6. Håll paketet uppdaterat {#update}

"Hantera paket" visar projektets paket på fliken "Installerade". Där kan du också ta bort ett paket. Fliken "Uppdateringar" visar nyare versioner.

Markera sedan steget som klart.

## Läs mer {#read-more}

- [NuGet packages](../../../manual/packages.md)
