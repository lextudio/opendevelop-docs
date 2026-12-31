# OpenProbe {#openprobe}

Az OpenProbe .NET-programokat profiloz. Ez az OpenDevelop Profilozó kiegészítője önmagában, IDE nélkül. Előbb olvassa el az [Önálló eszközök](README.md) lapot, hogy lássa, milyen állapotban van: csak Apple-chipes macOS-en készült és próbálták ki, és még semmi sem tölthető le.

## Mit tehet vele {#what-you-can-do}

- **Program profilozása:** indítson el egy programot az argumentumaival és munkakönyvtárával, és rögzítse az első utasításától. A program lehet végrehajtható fájl, app host vagy .NET `.dll`. Válasszon **CPU-** vagy **allokációs** profilozást. Az IDE-ben is megvan már ez a parancs, az **Elemzés > Profilozó** alatt.
- **Csatlakozás futó folyamathoz** CPU- vagy allokációs profilozáshoz.
- Használjon **diagnosztikai portot**, hogy megvárja a saját maga által indított programot.
- Készítsen egy folyamatról **heap-pillanatképet** vagy **memóriaképet**.
- Nyisson meg `.nettrace`, `.gcdump` és memóriakép-fájlokat, és olvassa őket az Insights segítségével.

## Ami nincs benne {#what-it-does-not-have}

A projektet vagy hibakeresőt igénylő parancsok az OpenProbe-ban rejtve vannak. Az IDE-ben ilyen például a **Profile Selected Tests**.

## Nincs kipróbálva {#not-tried}

- Windows és Linux.
- Ez a lap nem mondja meg, mely programokat és futtatókörnyezeteket tudja profilozni. Ezt ehhez a laphoz nem teszteltem.

## Lásd még {#see-also}

- [Extra kiegészítők](../manual/extra-addins.md): a Profilozó az IDE-ben, és hogy mi működik ott.
