# Kiegészítők

A kiegészítők funkciókat adnak az OpenDevelophoz, például egy tervezőt vagy egy nyelvet. Az OpenDevelop sokat tartalmaz. A **Kiegészítőkezelő** továbbiakat telepít, és frissíteni, illetve eltávolítani is tudja őket.

Nyissa meg az **Eszközök > Kiegészítőkezelő** paranccsal.

![A Kiegészítőkezelő](../../manual/images/addin-manager.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Ha az IDE-ben szeretné követni a lépéseket, használjon útmutatót: [Kiegészítő közzététele](walkthroughs/publish-extension.md).
<!-- /walkthroughs -->

## A listák {#the-lists}

A kezelőnek három listája van:

- A **Telepített** lista az Ön által telepített kiegészítőket mutatja. Jelölje be az **Előre telepített kiegészítők megjelenítése** beállítást, ha az OpenDevelopmal szállítottakat is látni szeretné.
- Az **Elérhető** lista a telepíthető kiegészítőket mutatja.
- A **Frissítések** lista a meglévő kiegészítők újabb verzióit mutatja.

Egy lista szűkítéséhez gépeljen a **Keresés** mezőbe.

## Kiegészítő telepítése {#install-an-addin}

Jelöljön ki egy kiegészítőt az **Elérhető** listában, és válassza a **Telepítés** parancsot. Fájlból való telepítéshez válassza a **Telepítés archívumból** parancsot, és jelölje ki a `.odaddin` vagy `.addin` fájlt. Ha egy `.odaddin` fájlt a **Fájl > Megnyitás > Fájl** paranccsal nyit meg, az OpenDevelop is megkérdezi, telepítse-e; ezt nem próbáltam ki. A változás az OpenDevelop újraindítása után lép életbe. Egy kiegészítő a **Letiltás** paranccsal kapcsolható ki, és az **Eltávolítás** paranccsal távolítható el.

## Honnan származnak a kiegészítők {#where-addins-come-from}

A kezelő azokat a kiegészítőket sorolja fel, amelyeket az Ön által megbízhatónak tartott tárházak adtak ki a GitHubon. Az OpenDevelop 6.0 induláskor a `lextudio/opendevelop-addins` tárházban bízik meg. Továbbiakat az **Eszközök > Beállítások > Kiegészítők > Megbízható tárházak** lapon vehet fel `owner/repository` formában. Az **Eszközök > Beállítások > Kiegészítők > Általános** lapon kapcsolható be a frissítések automatikus keresése.

A kiegészítő az OpenDevelopon belül fut az Ön minden jogosultságával, ezért bármit megtehet, amit Ön. Csak olyan tárházakban bízzon meg, amelyek szerzőit ismeri.

Ha egy kiegészítő nem támogatja az Ön rendszerét, a telepítéskor elutasítja, egy a támogatott rendszereket megnevező üzenettel.

## Kiegészítők az opendevelop-addins tárházból {#addins-from-the-opendevelop-addins-repository}

A `lextudio/opendevelop-addins` tárház azokat a kiegészítőket teszi közzé, amelyek nem részei az OpenDevelop csomagnak, például egy HTTP-ügyfelet, egy teljesítményprofilozót, a kódlefedettséget, a C++-projekteket és a Workflow Designert. Ezek kevésbé stabilak, és kevesebb támogatást kapnak, mint az OpenDevelopmal szállított kiegészítők. Az [Extra kiegészítők (előzetes)](extra-addins.md) felsorolja őket, és leírja, mit tapasztaltunk a kipróbálásukkor.

## Írjon sajátot {#write-your-own}

Lásd a [bővíthetőségi útmutatót](../extensibility/README.md).
