<!-- Az OpenDevelopból készítette a scripts/generate-walkthroughs.mjs. Ne szerkessze: a szöveget az IDE-ben módosítsa. -->

# C# tanulása

Írjon egy kis programot, futtassa, és kövesse lépésről lépésre.

Ez az IDE **C# tanulása** című útmutatója. Az IDE-ben a **Súgó > Útmutatók** ugyanezeket a lépéseket mutatja, és megjelöli, amit már elvégzett.

## 1. Konzolprogram létrehozása {#create}

Válassza a „Console App” sablont, adjon meg egy nevet, és hozza létre a megoldást.

Gomb az IDE-ben: **Új megoldás**

## 2. Az első sorok megírása {#write}

Nyissa meg a Program.cs fájlt a „Projektek” panelről, és cserélje le a szövegét ezekre a sorokra:

```csharp
Console.Write("Your name: ");
string? name = Console.ReadLine();
Console.WriteLine($"Hello, {name}!");
```

## 3. A program futtatása {#run}

Nyomja le az F5 billentyűt. A program a „Terminál” panelen megkérdezi a nevét. Kattintson oda, írja be a nevét, és nyomja le az Entert.

Gomb az IDE-ben: **Hibakeresés indítása**

## 4. Ismétlés {#loop}

Adjon a végére egy ciklust, és nyomja le újra az F5 billentyűt:

```csharp
for (int i = 1; i <= 3; i++)
    Console.WriteLine($"{i}: {name}");
```

Írja át a 3-at más számra, és nézze meg, mi történik. Ezután jelölje késznek ezt a lépést.

## 5. A program működésének követése {#breakpoint}

Kattintson a margóra a ciklus sorától balra, hogy töréspontot állítson be, és nyomja le az F5 billentyűt. A program ott megáll. Mutasson az i vagy a name változóra az értékéhez, és folytassa az F5 billentyűvel.

## 6. További tanulás {#more}

A Microsoft C#-bemutatója lépésről lépésre magyarázza el a nyelvet. A példákat ebben a projektben is kipróbálhatja.

[A C#-bemutató megnyitása](https://learn.microsoft.com/dotnet/csharp/tour-of-csharp/)

## További információ {#read-more}

- [Az első projekt](../first-project.md)
- [Hibakeresés](../debugging.md)
- [OpenDevelop in the browser](../../../manual/web.md#learn-csharp)
