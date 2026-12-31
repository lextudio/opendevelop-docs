# Honnan kapja a kód a színeit

Ez a lap elmagyarázza, honnan származnak a szerkesztő színei. A módosításukról lásd: [Betűtípusok, színek és témák](appearance.md#colors-of-the-code).

## Két réteg {#two-layers}

Egy fájl színei két egymásra épülő rétegből származnak.

**A nyelvtan.** Minden színezett nyelvet, a C#-ot is, egy TextMate-nyelvtan színez: ugyanolyan fajta nyelvtan, mint amilyet a VS Code használ. A nyelvtan elolvassa a szöveget, és a kulcsszavakhoz, karakterláncokhoz, megjegyzésekhez és egyéb részekhez fajtát rendel. A kiválasztott szintaxistéma minden fajtát színné alakít. A szerkesztő a fájlkiterjesztés alapján választ nyelvtant, ezért az ismeretlen kiterjesztésű fájl nem színes.

**A nyelvi szolgáltatás.** C# és néhány más nyelv esetén a nyelvi szolgáltatás többet tud a nyelvtannál: tudja, melyik név osztály, struktúra, metódus vagy mező. Ezeket a neveket a nyelvtan színeire festi rá.

A nyelvi szolgáltatásnak szüksége van a projektre és a hivatkozásaira. Korlátozott módban lévő megoldásban nem fut, ezért csak a nyelvtan színei maradnak; lásd: [Miért kérdezi az OpenDevelop, hogy megbízik-e egy mappában](workspace-trust.md).

## Mit módosítanak az egyes beállítások {#what-each-setting-changes}

| Beállítás | Módosítja |
|---|---|
| **Szövegszerkesztő > Szintaxistéma** | Mindkét réteg színeit |
| **Szövegszerkesztő > Kiemelés** | A kód körüli színeket: háttér, normál szöveg, kijelölés, sorszámok, jelölők |
| **Szövegszerkesztő > Egyéni szintaxistémák** | Saját témák mindkét réteghez, másolatból vagy importálásból |

Mindkét réteg a szintaxistémából veszi a színeit. Egy névnél, például osztálynál vagy paraméternél, a szerkesztő az elsőként talált színt használja: az egyéni témában az adott névfajtához beállított színt, majd a téma megfelelő kódfajtához tartozó színét, végül egy rögzített színt.

## Átállás a SharpDevelopról {#coming-from-sharpdevelop}

A SharpDevelop a saját `.xshd` definícióival színezte a kódot. Az OpenDevelop ezeket már nem használja, és nem olvassa be az `.xshd` fájlokat. A TextMate-nyelvtan nélküli nyelvnek nincsenek színei.
