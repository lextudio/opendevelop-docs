<!-- Az OpenDevelopból készítette a scripts/generate-walkthroughs.mjs. Ne szerkessze: a szöveget az IDE-ben módosítsa. -->

# Az első Windows Forms-program

Tervezzen egy ablakot, rendeljen műveletet egy gombhoz, és keressen benne hibákat.

Ez az IDE **Az első Windows Forms-program** című útmutatója. Az IDE-ben a **Súgó > Útmutatók** ugyanezeket a lépéseket mutatja, és megjelöli, amit már elvégzett.

## 1. Windows Forms-projekt létrehozása {#create}

Válasszon egy Windows Forms-alkalmazást, adjon meg egy nevet, és hozza létre a megoldást. Az „OpenAvalon Windows Forms App” Windows, macOS és Linux rendszeren is fut.

Gomb az IDE-ben: **Új megoldás**

## 2. Az ablak megtervezése {#design}

Nyissa meg a Form1.cs fájlt. Húzzon egy Button elemet az „Eszközkészlet” panelről az űrlapra, és módosítsa a Text értékét a „Tulajdonságok” panelen.

## 3. Művelet a gombhoz {#code}

Kattintson duplán a gombra a tervezőben. A szerkesztő megnyitja a Click eseménykezelőjét. Írja bele ezt a sort:

C#:

```csharp
MessageBox.Show("Hello!");
```

Visual Basic:

```vb
MessageBox.Show("Hello!")
```

Indítsa el a programot (F5), és kattintson a gombra a megnyíló ablakban.

Gomb az IDE-ben: **Hibakeresés indítása**

## 4. Álljon meg egy töréspontnál {#breakpoint}

Kattintson a margóra a MessageBox.Show sorától balra, hogy töréspontot állítson be. Indítsa el a programot (F5), és kattintson újra a gombra: a program ennél a sornál megáll. Folytatás: F5, lépés a következő sorra: F10.

## További információ {#read-more}

- [Vizuális tervezők](../designers.md)
- [Visual Basic és F# WPF-fel és Windows Forms-szal](../vb-fsharp-desktop.md)
