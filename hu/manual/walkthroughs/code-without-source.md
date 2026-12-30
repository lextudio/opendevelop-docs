<!-- Az OpenDevelopból készítette a scripts/generate-walkthroughs.mjs. Ne szerkessze: a szöveget az IDE-ben módosítsa. -->

# Betekintés kódba a forrása nélkül

Olvassa el, hogyan működik egy könyvtár, és lépjen bele a hibakeresővel.

Ez az IDE **Betekintés kódba a forrása nélkül** című útmutatója. Az IDE-ben a **Súgó > Útmutatók** ugyanezeket a lépéseket mutatja, és megjelöli, amit már elvégzett. A webes verzióban nem érhető el.

## 1. Program létrehozása {#create}

Hozzon létre egy konzolprogramot, és cserélje le a Program.cs (Program.vb) szövegét ezekre a sorokra:

C#:

```csharp
string[] names = ["Ada", "Grace"];
string text = string.Join(", ", names);
Console.WriteLine(text);
```

Visual Basic:

```vb
Module Program
    Sub Main()
        Dim names = {"Ada", "Grace"}
        Dim text = String.Join(", ", names)
        Console.WriteLine(text)
    End Sub
End Module
```

## 2. Egy könyvtár kódjának megnyitása {#open}

Tartsa lenyomva a Ctrl billentyűt, és kattintson a Join szóra. Az OpenDevelop visszaalakítja C#-ra a .NET lefordított könyvtárát, és megnyitja a metódust. A lapon lakat látható: ezt a kódot olvashatja, de nem módosíthatja. A könyvtár nagy, ezért az első alkalom eltart egy ideig.

Ezután jelölje késznek ezt a lépést.

## 3. Nézzen körül benne {#browse}

A „Projektek” panel írásvédett projektként mutatja a könyvtárat a névtereivel és típusaival. Az „Ugrás a definícióhoz” és a „Hivatkozások keresése” úgy működik benne, mint a saját kódjában. Kattintson a jobb gombbal egy metódusra, és válassza az „IL megjelenítése” parancsot, hogy lássa, mit futtat a számítógép.

Ezután jelölje késznek ezt a lépést.

## 4. Belépés engedélyezése a könyvtárakba {#justmycode}

Nyissa meg az Eszközök > Beállítások > Nyomkövetés lapot, és kapcsolja ki ezt: „A „Csak a saját kód” funkció használata a lépésenkénti végrehajtáskor”. Ez a saját kódjában tartja a hibakeresőt, ezért utána kapcsolja be újra.

Ezután jelölje késznek ezt a lépést.

## 5. Belépés a könyvtárba {#step}

Kattintson a margóra a Join sorától balra, hogy töréspontot állítson be, és nyomja le az F5 billentyűt. Amikor a program megáll, az F11 belép a könyvtárba, a Shift+F11 pedig kilép belőle. Az első belépés egy könyvtárba egy percig vagy tovább is tarthat.

## 6. Tetszőleges .NET-fájl megnyitása {#assembly}

Válasszon egy .dll vagy .exe fájlt vagy egy NuGet-csomagot. Megoldásra nincs szükség. A helyi menü „Mentés C#-projektként” parancsa a teljes kódot egy mappába írja.

Gomb az IDE-ben: **Szerelvény megnyitása**

## További információ {#read-more}

- [Read an assembly without its source](../../../manual/assemblies.md)
- [Hibakeresés](../debugging.md#decompiled-code)
- [Use OpenDevelop as an ILSpy replacement](../../../manual/ilspy.md)
