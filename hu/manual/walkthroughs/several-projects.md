<!-- Az OpenDevelopból készítette a scripts/generate-walkthroughs.mjs. Ne szerkessze: a szöveget az IDE-ben módosítsa. -->

# Munka több projekttel

Tegyen kódot egy külön könyvtárba, és használja a programjából.

Ez az IDE **Munka több projekttel** című útmutatója. Az IDE-ben a **Súgó > Útmutatók** ugyanezeket a lépéseket mutatja, és megjelöli, amit már elvégzett. A webes verzióban nem érhető el.

## 1. Program létrehozása {#create}

Válassza a „Console App” sablont, adjon meg egy nevet, és hozza létre a megoldást.

Gomb az IDE-ben: **Új megoldás**

## 2. Osztálykönyvtár hozzáadása {#library}

A „Projektek” panelen kattintson a jobb gombbal a megoldásra, és válassza a Hozzáadás > Új projekt parancsot. Válassza a „Class Library” sablont, és adja neki a Greetings nevet. A .NET-verziója nem lehet újabb a programénál.

Ezután jelölje késznek ezt a lépést.

## 3. Osztály írása a könyvtárba {#class}

Nyissa meg a Greetings projekt Class1.cs (Class1.vb) fájlját, és cserélje le a szövegét ezekre a sorokra:

C#:

```csharp
public static class Greeter
{
    public static string Hello(string name) => $"Hello, {name}!";
}
```

Visual Basic:

```vb
Public Module Greeter
    Public Function Hello(name As String) As String
        Return $"Hello, {name}!"
    End Function
End Module
```

A public teszi láthatóvá más projektek számára.

Ezután jelölje késznek ezt a lépést.

## 4. Hivatkozás hozzáadása {#reference}

Kattintson a jobb gombbal a programja projektjére, és válassza a „Hivatkozás hozzáadása” parancsot. A „Projektek” lapon jelölje be a Greetings jelölőnégyzetét, és válassza a „Hozzáadás” gombot.

Ezután jelölje késznek ezt a lépést.

## 5. A könyvtár használata {#use}

Cserélje le a Program.cs (Program.vb) szövegét ezekre a sorokra:

C#:

```csharp
Console.WriteLine(Greeter.Hello("OpenDevelop"));
```

Visual Basic:

```vb
Module Program
    Sub Main()
        Console.WriteLine(Greetings.Greeter.Hello("OpenDevelop"))
    End Sub
End Module
```

Ezután jelölje késznek ezt a lépést.

## 6. A program futtatása {#run}

Nyomja le az F5 billentyűt. Az OpenDevelop előbb a Greetings projektet állítja össze, mert a program hivatkozik rá, majd elindítja a programot. Másik projekt indításához kattintson arra a jobb gombbal, és válassza a „Beállítás indítási projektként” parancsot.

Gomb az IDE-ben: **Hibakeresés indítása**

## További információ {#read-more}

- [Several projects in one solution](../../../manual/several-projects.md)
- [Projektek és megoldások](../projects.md)
