<!-- Az OpenDevelopból készítette a scripts/generate-walkthroughs.mjs. Ne szerkessze: a szöveget az IDE-ben módosítsa. -->

# TypeScript-program írása

Hozzon létre és futtasson egy Node.js-programot, és keressen benne hibát. A Node.js legyen telepítve.

Ez az IDE **TypeScript-program írása** című útmutatója. Az IDE-ben a **Súgó > Útmutatók** ugyanezeket a lépéseket mutatja, és megjelöli, amit már elvégzett. A webes verzióban nem érhető el.

## 1. Program létrehozása {#create}

Válassza a Fájl > Új > Megoldás parancsot. Az ablakban válassza a „Node Project” sablont, állítsa a nyelvet TypeScriptre, adjon meg egy nevet, és hozza létre a megoldást.

## 2. Írja meg a programot {#write}

Nyissa meg az index.ts fájlt az src mappában, és cserélje le a szövegét ezekre a sorokra:

```typescript
const words = ["pear", "apple", "fig"];

function longest(list: string[]): string {
    return list.reduce((a, b) => (b.length > a.length ? b : a));
}

console.log(longest(words));
```

A nevek kiegészítését és a hibák jelölését a TypeScript nyelvi kiszolgálója adja, amelyet egyszer kell telepíteni. Mentse a fájlt, nyissa meg a „Terminál” panelt, futtassa ezt a sort, majd indítsa újra az OpenDevelopot:

```bash
npm install -g typescript
```

A kiszolgáló nélkül a szerkesztő csak színezi a szöveget. Ilyenkor hagyja ki a következő lépést.

## 3. Hiba megtalálása a fordítóval {#type}

Adja a 7 számot a words listához. A szerkesztő hibát jelöl ott, ahol a longest megkapja a words listát, mert a függvény csak szövegeket fogad el. Törölje a számot.

Ezután jelölje késznek ezt a lépést.

## 4. A program futtatása {#run}

Indítsa el a programot (F5). Az első összeállítás az npm segítségével letölti a TypeScript-fordítót, ezért tovább tart. A program ezt írja ki a „Kimenet” panelen: apple.

## 5. Álljon meg egy töréspontnál {#breakpoint}

Kattintson a margóra a return sorától balra, hogy töréspontot állítson be, és indítsa el a programot (F5). A program ott megáll, és a „Helyi változók” panel (Nézet > Hibakeresés > Helyi változók) mutatja a list értékét. Folytatás: F5.

## További információ {#read-more}

- [Projektek és megoldások](../projects.md#node-projects)
- [Hibakeresés](../debugging.md)
