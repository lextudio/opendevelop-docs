<!-- Az OpenDevelopból készítette a scripts/generate-walkthroughs.mjs. Ne szerkessze: a szöveget az IDE-ben módosítsa. -->

# Meglévő projekt megnyitása

Hozzon át egy megoldást vagy mappát egy másik szerkesztőből, majd állítsa össze és futtassa.

Ez az IDE **Meglévő projekt megnyitása** című útmutatója. Az IDE-ben a **Súgó > Útmutatók** ugyanezeket a lépéseket mutatja, és megjelöli, amit már elvégzett. A webes verzióban nem érhető el.

## 1. Megnyitás {#open}

Válasszon egy megoldást (.sln vagy .slnx) vagy egy projektfájlt. Az OpenDevelop SDK-stílusú projektekkel dolgozik: az első soruk megnevez egy Sdk-t. A régebbi projekteket előbb át kell alakítani.

Gomb az IDE-ben: **Projekt/megoldás megnyitása**

## 2. Döntse el, hogy megbízik-e benne {#trust}

Egy projekt összeállítása kódot futtathat a mappájából, ezért az OpenDevelop előbb kérdez. Ha tudja, honnan származik a kód, válassza a „Megbízás a mappában” gombot. Korlátozott módban olvashat és szerkeszthet, de nem állíthat össze és nem futtathat. A döntését az Eszközök > Munkaterület-megbízhatóság paranccsal módosíthatja. Ezután jelölje késznek ezt a lépést.

## 3. Összeállítás {#build}

Állítsa össze a megoldást (Ctrl+Shift+B). Ha valami nincs rendben, a „Hibalista” panel felsorolja; egy bejegyzésre duplán kattintva a megfelelő helyre jut. Ha a .NET SDK hiányzik vagy nem a megfelelő, válasszon másikat itt: Eszközök > Beállítások > .NET SDK. Ezután jelölje késznek ezt a lépést.

## 4. Futtassa {#run}

Ha a megoldásban több program van, kattintson a „Projektek” panelen a jobb gombbal az indítandóra, és válassza a „Beállítás indítási projektként” parancsot. Ezután indítsa el a programot (F5).

Gomb az IDE-ben: **Hibakeresés indítása**

## 5. Vagy mappa megnyitása {#folder}

A Fájl > Megnyitás > Mappa megnyitása parancs megoldás nélkül nyit meg egy mappát, mint más szerkesztők. A „Projektek” panel mutatja a fájljait, és a .vscode/launch.json fájlban lévő Node.js-program vagy weblap elindítható. Ezután jelölje késznek ezt a lépést.

## 6. Hogyan tovább {#more}

A kézikönyv többet mond a megoldásokról, a mappákról és a régebbi projektekről.

[Kézikönyv megnyitása](../projects.md)

## További információ {#read-more}

- [Az első projekt](../first-project.md)
- [Miért kérdezi meg az OpenDevelop, megbízik-e egy mappában](../workspace-trust.md)
- [A .NET-futtatókörnyezet és a .NET SDK](../dotnet-sdks.md)
