---
title: 'OpenDevelop eszközök: az IDE-re épülő önálló alkalmazások'
description: Az OpenWharf, az OpenDecompile és az OpenProbe egycélú alkalmazás, amely egyetlen OpenDevelop-bővítményt futtat az IDE nélkül. Ez a lap elmondja, mi mindegyik, és milyen állapotban van.
---

# Önálló eszközök {#standalone-tools}

Az OpenWharf, az OpenDecompile és az OpenProbe kis alkalmazások, mindegyik egy feladatra. Mindegyik egy OpenDevelop-kiegészítő, amely az IDE-be is betölthető, önállóan indítva, saját névvel és ikonnal, csak a szükséges ablakokkal. Nincs szükség az IDE-re, és az alkalmazások nem osztják meg vele a beállításokat.

| Alkalmazás | Mit tesz |
|---|---|
| [OpenWharf](openwharf.md) | Tárolók, lemezképek, kötetek és hálózatok kezelése, valamint Dockerfile- és Compose-fájlok szerkesztése |
| [OpenDecompile](opendecompile.md) | .NET-szerelvények megnyitása és olvasása C#-ként, mint az ILSpyban |
| [OpenProbe](openprobe.md) | .NET-program profilozása, heap-pillanatképek és memóriaképek készítése, felvételek megnyitása |

## Az alkalmazások állapota {#state-of-these-apps}

Ezek az alkalmazások újak, és csak helyben futtattam őket:

- Csak Apple-chipes macOS-en készültek és próbáltuk ki őket. A Windowst és a Linuxot nem próbáltuk ki.
- Még egyetlen kiadás sem készíti el őket, és semmi sem tölthető le. Ez a lap jelzi, ha ez megváltozik.
- Egy összeállítás kicsomagolva körülbelül 180–200 MB, mert minden alkalmazás viszi a saját .NET futtatókörnyezetét. Tömörítve körülbelül 50 MB.

Ugyanezek a funkciók kiegészítőként megvannak az OpenDevelop 6.0-ban. Ott a [Dockerfile-kiemelés és kódkiegészítés](../manual/dockerfile.md), [Az OpenDevelop használata az ILSpy helyett](../manual/ilspy.md) és az [Extra kiegészítők](../manual/extra-addins.md) lap írja le őket.

## Hogyan készülnek {#how-they-are-made}

Az ilyen alkalmazás az OpenDevelop ablaka és kiegészítőbetöltője egy termékfájllal, amely megnevezi az alkalmazást, az ikonját és az IDE általa mutatott részeit. A funkciók a bővítményből származnak, ugyanabból, amelyet az IDE betölt. A terv a [keystone-shell.md](https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/keystone-shell.md) fájlban van, és kísérleti. Az egyes alkalmazások Névjegy ablaka az OpenDevelopot nevezi meg gazdaként.
