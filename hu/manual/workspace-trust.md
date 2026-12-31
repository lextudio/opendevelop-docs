# Miért kérdezi meg az OpenDevelop, megbízik-e egy mappában

Amikor egy számára új mappából nyit meg megoldást, az OpenDevelop megkérdezi, megbízik-e abban a mappában. Ez a lap elmagyarázza, miért. A válaszadás módja [Az első projekt](first-project.md#open-a-project-you-already-have) lapon található.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Ha az IDE-ben szeretné követni a lépéseket, használjon útmutatót: [Meglévő projekt megnyitása](walkthroughs/open-existing-project.md).
<!-- /walkthroughs -->

## Egy projekt megnyitása futtathatja a kódját {#opening-a-project-can-run-its-code}

Egy megoldás több, mint szöveg. Több olyan dolog, amit egy IDE végez vele, a megoldással érkezett kódot hajt végre:

| Feladat | Kódot futtat a mappából, mert |
|---|---|
| Visszaállítás és összeállítás | Az MSBuild a projektfájlokban megnevezett célokat és feladatokat futtatja |
| Kódelemzés | A Roslyn-elemzők és forrásgenerátorok betöltődnek az IDE-be |
| Futtatás, hibakeresés és tesztelés | Elindul a program és a tesztjei |
| Tervezők | A tervező nézet betölti a projekt szerelvényeit, és futtatja a vezérlői konstruktorait |
| Nyelvi szolgáltatások | A kódkiegészítéshez és a hibákhoz a hivatkozások szükségesek, ami elindítja a nyelvi gazdafolyamatokat |
| Terminál | Egy parancsértelmező indul a mappában |

Ezért egy ismeretlen forrásból származó mappa bármit megtehet a számítógépén, amint ezek közül valamelyik elindul.

## Korlátozott mód {#restricted-mode}

Ha nem bízik meg a mappában, az OpenDevelop a megoldást Korlátozott módban nyitja meg. A fenti feladatok egyike sem fut: olvashatja és szerkesztheti a fájlokat, csak a nyelvtan színeivel, és semmi sem lesz összeállítva vagy elindítva. A Terminál ezt az állapotsorban jelzi. A **Csomagok visszaállítása** és a **Futtatás hibakereső nélkül** is ellenőrzi a megbízhatóságot.

A megbízhatósági döntés a mappára és minden alatta lévőre vonatkozik. Az OpenDevelop nem engedi, hogy egy teljes meghajtóban vagy a felhasználói mappájában bízzon meg, mert az túl sok mindent fedne le.
