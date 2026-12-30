<!-- Az OpenDevelopból készítette a scripts/generate-walkthroughs.mjs. Ne szerkessze: a szöveget az IDE-ben módosítsa. -->

# Haladó hibakeresés

Feltételek, naplópontok, kivételek, szálak, Hot Reload és más.

Ez az IDE **Haladó hibakeresés** című útmutatója. Az IDE-ben a **Súgó > Útmutatók** ugyanezeket a lépéseket mutatja, és megjelöli, amit már elvégzett. A webes verzióban nem érhető el.

## 1. Készítsen elő egy programot {#prepare}

Hozzon létre egy C# konzolprogramot, és cserélje le a Program.cs szövegét ezekre a sorokra:

```csharp
int total = 0;
for (int i = 1; i <= 100; i++)
    total += Square(i);
Console.WriteLine(total);

static int Square(int n)
{
    return n * n;
}
```

## 2. Csak akkor álljon meg, amikor számít {#condition}

Kattintson a margóra a total += Square(i) sorától balra, hogy töréspontot állítson be, majd kattintson rá a jobb gombbal. Válassza a „Feltételes” parancsot, írja be, hogy i == 50, és nyomja le az F5 billentyűt. A program csak az 50. körben áll meg.

## 3. Vizsgáljon és módosítson értékeket {#inspect}

Vigye a kurzort a total szóra, és nyomja le a Shift+F9 billentyűkombinációt. A „Gyorsfigyelés” megmutatja az értékét, és olyan kifejezéseket is kiértékel, mint a total / i. A „Helyi változók” panelen (Nézet > Nyomkövetés > Helyi változók) más értéket adhat az i változónak; a program azzal folytatja.

## 4. Lépjen oda, ahova szeretne {#step}

Az F11 belép a Square metódusba, a Shift+F11 kilép belőle, az F10 átlép egy hívást. Kattintson a jobb gombbal egy sorra, és válassza a „Futtatás a kurzorig” parancsot, hogy egyből odajusson, vagy a „Jelenlegi kifejezés beállítása” parancsot, hogy onnan folytassa a köztes sorok futtatása nélkül.

## 5. Megállás helyett írjon a kimenetre {#log}

Kattintson a jobb gombbal a töréspontra, törölje a feltételt, válassza a „Napló” parancsot, és írja be ezt a szöveget:

```text
{i}: {total}
```

Nyomja le az F5 billentyűt. A program nem áll meg, a „Kimenet” panel pedig mutatja az egyes körök értékeit.

## 6. Álljon meg a kivételeknél {#exceptions}

A hibakereső megáll a kezeletlen kivételnél, és egy kártyán mutatja a típusát és üzenetét. Ha a kezelteknél is meg szeretne állni, kapcsolja be a „Szüneteltetés kezelt kivételeknél” lehetőséget az Eszközök > Beállítások > Nyomkövetés helyen. A „Kivételek kiválasztása” határozza meg, melyeknél.

## 7. Nézze meg a szálakat és feladatokat {#threads}

Amíg a program szünetel, a Nézet > Nyomkövetés menüben panelek vannak ehhez: a „Párhuzamos vermek” egy képen rajzolja ki az összes szál hívásait, a „Feladatok” a be nem fejezett aszinkron munkákat sorolja fel, a „Szálak” panelen pedig átválthat egy szálra, vagy befagyaszthatja.

## 8. Módosítsa a kódot futás közben {#hot-reload}

Állítsa le a programot, és cserélje le a Square fölötti sorokat ezekre:

```csharp
while (true)
{
    Console.WriteLine(Square(3));
    Thread.Sleep(1000);
}
```

Nyomja le az F5 billentyűt. Ezután írja át az n \* n kifejezést n + n-re, és válassza a Nyomkövetés > Hot Reload-módosítások alkalmazása parancsot. A futó program kiírja az új eredményt.

## 9. Hibakeresés egy már futó programban {#attach}

A Nyomkövetés > Csatlakozás folyamathoz egy futó .NET-programhoz kapcsolódik, a „Leválasztás” pedig hagyja tovább futni. A Nyomkövetés > Memóriakép mentése másként egy fájlban őrzi meg a szüneteltetett program állapotát, amelyet később a „Memóriakép hibakeresése” nyit meg.

## 10. Hogyan tovább {#more}

A kézikönyv leírja a hibakereső összes ablakát és parancsát.

[Kézikönyv megnyitása](../debugging.md)
