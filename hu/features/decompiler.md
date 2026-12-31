---
title: 'Ingyenes .NET-visszafejtő és hibakereső Windowsra, macOS-re és Linuxra'
description: Nyisson meg egy DLL-t vagy NuGet-csomagot csak olvasható C#-projektként, igazodjon el a típusai között, és végezzen hibakeresést a visszafejtett kódban töréspontokkal. Ingyenes és nyílt forráskódú.
---

# .NET-kódtár visszafejtése és hibakeresése

Nyisson meg egy lefordított kódtárat az OpenDevelopban, és csak olvasható C#-projekt lesz belőle a sajátja mellett. Ugyanazzal a szerkesztővel olvassa, ugyanazokkal a parancsokkal keres benne, és ugyanazzal a hibakeresővel áll meg benne. A visszafejtő az [ILSpy](https://github.com/icsharpcode/ILSpy) motorja.

![A program egy töréspontnál áll a Newtonsoft.Json visszafejtett kódjában, bal oldalt a típusaival, alul a változókkal](../../features/images/decompiled-debugging.jpg)

Ez a lap a 6.0.0-s és újabb verziókról szól.

## DLL megnyitása projektként {#open}

Válassza a **Fájl > Megnyitás > Szerelvény** parancsot, és jelöljön ki egy `.dll`, `.exe` vagy NuGet-csomagfájlt. Nem kell megoldás, és nincs mit exportálni vagy beállítani. A szerelvény a **Projektek** panelen jelenik meg.

Ott látja a névtereit, típusait és tagjait, minden típusnál az ős- és a származtatott típusokkal. Kattintson duplán egyre a kódja megnyitásához.

A lépéseket a [Szerelvény olvasása a forráskódja nélkül](../manual/assemblies.md) című lap ismerteti.

## Hibakeresés olyan kódban, amelynek nincs meg a forrása {#debug}

Amikor a program megáll, nyissa meg egy kódtár keretét a **Hívási verem** ablakban. Az OpenDevelop visszafejti a kódtárat, és megmutatja az éppen futó utasítást. Innentől úgy működik, mint a saját kódjában:

- Állítson be töréspontokat a visszafejtett fájlban. A program következő indításakor is működnek.
- Lépkedjen végig az utasításokon.
- Nézze meg a helyi változókat.

Ha a hibakereső megtalálja a kódtár eredeti szimbólumait és forráskódját, azokat jeleníti meg. A [Hibakeresés forráskód nélküli kódban](../manual/debugging.md#decompiled-code) elmondja, hogyan, és mit tegyen, ha nem nyílik meg kód.

## Az IDE többi részének használata {#in-the-ide}

- Az **Ugrás a definícióra** parancs egy kódtár típusán megnyitja annak kódját.
- A **Hivatkozások keresése** a saját kódjából egy megnyitott szerelvénybe is eljut, és vissza.
- Az **Elemzés** megmutatja, hol használnak egy típust vagy tagot.
- Az **IL megjelenítése** megnyitja az IL-kódot, akár az utasítások közötti C#-utasításokkal együtt.
- A **Mentés C#-projektként** parancs mappába írja a kódot.

Megvan a visszafejtő keresése, metaadattáblái, erőforrásai és két szerelvény összehasonlítása is. Ha ismeri az ILSpyt, lásd: [Az OpenDevelop használata az ILSpy helyett](../manual/ilspy.md).

## Jó tudni {#good-to-know}

- A kód a lefordított fájlból készül. Eltérhet az eredeti forráskódtól, és a mentett projekt módosítás nélkül lehet, hogy nem állítható össze.
- Egy nagy kódtár az első hibakereséskor időbe telik. A .NET alapkódtára a számítógépemen 20–25 másodpercig tartott.
- A .NET Frameworkre készült programok olvashatók, de hibakeresés nem végezhető bennük.

Ezt macOS-en és Linuxon próbáltam ki, többnyire az IDE automatizálásán keresztül, a fejlesztők pedig Windowson próbálták ki a hibakeresést. A kézikönyv lapjai megmondják, mit nem próbáltunk ki.

Következő lépés: [telepítse az OpenDevelopot](../manual/installation.md).
