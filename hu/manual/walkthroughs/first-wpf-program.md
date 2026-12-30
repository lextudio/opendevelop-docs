<!-- Az OpenDevelopból készítette a scripts/generate-walkthroughs.mjs. Ne szerkessze: a szöveget az IDE-ben módosítsa. -->

# Az első WPF-program

Tervezzen egy ablakot, rendeljen műveletet egy gombhoz, és keressen benne hibákat.

Ez az IDE **Az első WPF-program** című útmutatója. Az IDE-ben a **Súgó > Útmutatók** ugyanezeket a lépéseket mutatja, és megjelöli, amit már elvégzett.

## 1. WPF-projekt létrehozása {#create}

Válasszon egy WPF-alkalmazást, adjon meg egy nevet, és hozza létre a megoldást. Az „OpenAvalon WPF Application” Windows, macOS és Linux rendszeren is fut.

Gomb az IDE-ben: **Új megoldás**

## 2. Az ablak megtervezése {#design}

Nyissa meg a MainWindow.xaml fájlt. Húzzon egy Button elemet az „Eszközkészlet” panelről az ablakra, és módosítsa a Content értékét a „Tulajdonságok” panelen.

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

## 4. A program futtatása {#run}

Nyomja le az F5 billentyűt, és kattintson a gombra a megnyíló ablakban.

Gomb az IDE-ben: **Hibakeresés indítása**

## 5. Álljon meg egy töréspontnál {#breakpoint}

Kattintson a margóra a MessageBox.Show sorától balra, hogy töréspontot állítson be. Nyomja le az F5 billentyűt, és kattintson újra a gombra: a program ennél a sornál megáll. Az F5 folytatja, az F10 a következő sorra lép.

## További információ {#read-more}

- [Visual designers](../../../manual/designers.md)
- [Visual Basic and F# with WPF and Windows Forms](../../../manual/vb-fsharp-desktop.md)
- [Your first OpenAvalon program](../../../ui-framework/first-program.md)
