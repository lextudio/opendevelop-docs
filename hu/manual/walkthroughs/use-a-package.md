<!-- Az OpenDevelopból készítette a scripts/generate-walkthroughs.mjs. Ne szerkessze: a szöveget az IDE-ben módosítsa. -->

# Használjon NuGet-csomagot

Keressen egy mások által írt könyvtárat, adja a programjához, és használja.

Ez az IDE **Használjon NuGet-csomagot** című útmutatója. Az IDE-ben a **Súgó > Útmutatók** ugyanezeket a lépéseket mutatja, és megjelöli, amit már elvégzett.

## 1. Program létrehozása {#create}

Válassza a Fájl > Új > Megoldás parancsot. Az ablakban válassza a „Console App” sablont, adjon meg egy nevet, és hozza létre a megoldást.

## 2. Csomag hozzáadása {#add}

Az „Elérhető” lapon keressen rá a Humanizer.Core kifejezésre, és jelölje ki a „Humanizer Locale (en)” sort. Jobb oldalon látható a Humanizer.Core azonosító, a csomag szerzője és licence. A sorban válassza a „Hozzáadás” gombot.

Gomb az IDE-ben: **Csomagok kezelése**

## 3. Mi változott? {#look}

Kattintson a jobb gombbal a projektre, és válassza a „Projektfájl szerkesztése” parancsot. A PackageReference sora megnevezi a csomagot és a verzióját. Mindenki, aki összeállítja a projektet, ugyanazt a csomagot kapja.

Ezután jelölje késznek ezt a lépést.

## 4. A csomag használata {#use}

Cserélje le a Program.cs (Program.vb) szövegét ezekre a sorokra:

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

Ezután jelölje késznek ezt a lépést.

## 5. A program futtatása {#run}

Nyomja le az F5 billentyűt. A program ezt írja ki: "3 hours ago" és "5 cases".

## 6. A csomag naprakészen tartása {#update}

A „Csomagok kezelése” ablak „Telepített” lapja felsorolja a projekt csomagjait, és itt el is távolíthat egyet. A „Frissítések” lap az újabb verziókat mutatja.

Ezután jelölje késznek ezt a lépést.

## További információ {#read-more}

- [NuGet packages](../../../manual/packages.md)
