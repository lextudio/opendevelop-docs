<!-- Az OpenDevelopból készítette a scripts/generate-walkthroughs.mjs. Ne szerkessze: a szöveget az IDE-ben módosítsa. -->

# Az első konzolprogram

Írjon egy számkitalálós játékot, játsszon vele, és nézzen bele.

Ez az IDE **Az első konzolprogram** című útmutatója. Az IDE-ben a **Súgó > Útmutatók** ugyanezeket a lépéseket mutatja, és megjelöli, amit már elvégzett.

## 1. Konzolprogram létrehozása {#create}

Válassza a „Console App” sablont, adjon meg egy nevet, és hozza létre a megoldást.

Gomb az IDE-ben: **Új megoldás**

## 2. A játék megírása {#write}

Nyissa meg a Program.cs fájlt a „Projektek” panelről, és cserélje le a szövegét ezekre a sorokra:

```csharp
int secret = Random.Shared.Next(1, 11);
int guess = 0;
while (guess != secret)
{
    Console.Write("Egy szám 1 és 10 között: ");
    int.TryParse(Console.ReadLine(), out guess);
    Console.WriteLine(guess < secret ? "Túl kicsi" : guess > secret ? "Túl nagy" : "Helyes!");
}
```

## 3. A program futtatása {#run}

Nyomja le az F5 billentyűt. A program a „Terminál” panelen egy számot kér. Kattintson oda, írjon be egy számot, és nyomja le az Entert, amíg el nem találja.

Gomb az IDE-ben: **Hibakeresés indítása**

## 4. Álljon meg egy töréspontnál {#breakpoint}

Kattintson a margóra az int.TryParse sorától balra, hogy töréspontot állítson be, és nyomja le az F5 billentyűt. A program ennél a sornál megáll. Mutasson a secret változóra, és még a tippelés előtt megtudja a számot. Az F5 folytatja, az F10 a következő sorra lép.

## További információ {#read-more}

- [Az első projekt](../first-project.md)
- [Hibakeresés](../debugging.md)
