# OpenWharf {#openwharf}

Az OpenWharf tárolókat (konténereket) kezel. Ez az OpenDevelop tárolókezelő (Container Manager) kiegészítője önmagában, IDE nélkül. Előbb olvassa el az [Önálló eszközök](README.md) lapot, hogy lássa, milyen állapotban van: csak Apple-chipes macOS-en készült és próbálták ki, és még semmi sem tölthető le.

## Mit tehet vele {#what-you-can-do}

- Megtekintheti és kezelheti a tárolókat, lemezképeket, köteteket és hálózatokat.
- Megnézheti, mennyi helyet használnak, és törölheti, amire már nincs szüksége.
- Megnyithat egy Dockerfile- és Compose-fájlokat tartalmazó mappát, és a kódszerkesztőben szerkesztheti őket. A szerkesztő ugyanazokat a fájlneveket fogadja, mint [az IDE](../manual/dockerfile.md#which-files).
- Követheti egy Dockerfile vagy Compose-fájl sorait a bennük megnevezett lemezképekhez és tárolókhoz. Ez a sorok fölötti CodeLens segítségével történik.

## Ami nincs benne {#what-it-does-not-have}

Az OpenWharf csak azokat az ablakokat mutatja, amelyek ezekhez a feladatokhoz kellenek: a szerkesztőt, a mappanézetet, egy terminált, a beállításokat és a témákat. Nincsenek projektek, összeállítás és hibakereső.

## Nincs kipróbálva {#not-tried}

- Windows és Linux.
- Hogyan viselkedik az általam használttól eltérő tárolómotorral. Ez a lap még nem nevez meg követelményt.

## Lásd még {#see-also}

- [Dockerfile-kiemelés és kódkiegészítés](../manual/dockerfile.md): ugyanez a szerkesztőtámogatás az IDE-n belül.
