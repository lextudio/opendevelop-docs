<!-- Az OpenDevelopból készítette a scripts/generate-walkthroughs.mjs. Ne szerkessze: a szöveget az IDE-ben módosítsa. -->

# A terminál használata

Futtasson parancssori eszközöket a kódja mellett, a megfelelő mappában.

Ez az IDE **A terminál használata** című útmutatója. Az IDE-ben a **Súgó > Útmutatók** ugyanezeket a lépéseket mutatja, és megjelöli, amit már elvégzett. A webes verzióban nem érhető el.

## 1. Terminál megnyitása {#open}

A „Terminál” panel egy parancssor az OpenDevelopon belül. A megoldása mappájában indul. A Ctrl és a fordított aposztróf (\`) billentyű is megnyitja.

Gomb az IDE-ben: **A terminál megnyitása**

## 2. Parancs futtatása {#run}

Írja be ezt a parancsot. Felsorolja a számítógépén lévő .NET SDK-kat:

```bash
dotnet --list-sdks
```

Ezután jelölje késznek ezt a lépést.

## 3. Munka két terminállal {#second}

Válassza a panel eszköztárán a „Terminál felosztása balra és jobbra” gombot. Az egyik oldalon futhat egy kiszolgáló, amíg Ön a másikon dolgozik. A „Terminál leállítása” az aktuálisat zárja be.

Ezután jelölje késznek ezt a lépést.

## 4. Indítás másik mappában {#folder}

A „Projektek” panelen kattintson a jobb gombbal egy projektre vagy fájlra, és válassza a „Megnyitás a Terminálban” parancsot. Az új terminál annak a mappájában indul.

Ezután jelölje késznek ezt a lépést.

## 5. Szöveg küldése a szerkesztőből {#send}

Jelöljön ki egy parancsot egy fájlban, például egy README fájlban, kattintson rá a jobb gombbal, és válassza a „Küldés a terminálnak” parancsot.

Ezután jelölje késznek ezt a lépést.

## További információ {#read-more}

- [The terminal](../../../manual/terminal.md)
