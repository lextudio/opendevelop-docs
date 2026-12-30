<!-- Az OpenDevelopból készítette a scripts/generate-walkthroughs.mjs. Ne szerkessze: a szöveget az IDE-ben módosítsa. -->

# Ismerkedés a Visual Basickel

Írjon egy kis programot, figyelje meg működés közben, és adjon ablakot a következőnek.

Ez az IDE **Ismerkedés a Visual Basickel** című útmutatója. Az IDE-ben a **Súgó > Útmutatók** ugyanezeket a lépéseket mutatja, és megjelöli, amit már elvégzett.

## 1. Konzolprogram létrehozása {#create}

Válassza a „Console App” sablont, állítsa a nyelvet VB-re, adjon meg egy nevet, és hozza létre a megoldást.

Gomb az IDE-ben: **Új megoldás**

## 2. Az első sorok megírása {#write}

Nyissa meg a Program.vb fájlt a „Projektek” panelről, és cserélje le a szövegét ezekre a sorokra:

```vb
Module Program
    Sub Main()
        Console.Write("Your name: ")
        Dim name = Console.ReadLine()
        Console.WriteLine($"Hello, {name}!")
    End Sub
End Module
```

## 3. A program futtatása {#run}

Nyomja le az F5 billentyűt. A program a „Terminál” panelen megkérdezi a nevét. Kattintson oda, írja be a nevét, és nyomja le az Entert.

Gomb az IDE-ben: **Hibakeresés indítása**

## 4. Ismétlés {#loop}

Írjon egy ciklust az End Sub fölé, és nyomja le újra az F5 billentyűt:

```vb
        For i = 1 To 3
            Console.WriteLine($"{i}: {name}")
        Next
```

Írja át a 3-at más számra, és nézze meg, mi történik. Ezután jelölje késznek ezt a lépést.

## 5. A program működésének követése {#breakpoint}

Kattintson a margóra a ciklus sorától balra, hogy töréspontot állítson be, és nyomja le az F5 billentyűt. A program ott megáll. Mutasson az i vagy a name változóra az értékéhez, és folytassa az F5 billentyűvel.

## 6. Ablakos program létrehozása {#window}

Állítsa le a programot a Shift+F5 billentyűkkel. Ezután hozzon létre egy másik megoldást: válassza az „OpenAvalon Windows Forms App” sablont és a VB nyelvet. Windowson, macOS-en és Linuxon is fut.

Gomb az IDE-ben: **Új megoldás**

## 7. Művelet egy gombhoz {#button}

Nyissa meg a Form1.vb fájlt, és húzzon egy Button elemet az „Eszközkészlet” panelről az űrlapra. Kattintson rá duplán: a szerkesztő megnyitja a kattintásához tartozó metódust. Írja ezt a sort az End Sub fölé, nyomja le az F5 billentyűt, és kattintson a gombjára:

```vb
        MessageBox.Show("Hello!")
```

## 8. További tanulás {#more}

A kézikönyv többet mond a Visual Basicről a WPF és a Windows Forms használatával.

[Kézikönyv megnyitása](../../../manual/vb-fsharp-desktop.md)

## További információ {#read-more}

- [Az első projekt](../first-project.md)
