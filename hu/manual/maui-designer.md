# .NET MAUI-tervező

A .NET MAUI-tervező egy MAUI-oldalt módosítható képként jelenít meg macOS-en, Windowson és Linuxon.

> **Új és előzetes.** A kiegészítő az [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) `v6.0.2` kiadásának része, és az OpenDevelop 6.0.0-s és újabb verzióival működik. Telepítse a **Kiegészítőkezelőből**, az [Extra kiegészítők](extra-addins.md) leírása szerint. Az oldalakat megrajzoló programok különálló, GPL 3.0 licencű programok; a csomag megnevezi a forráskódjuk helyét.

## Amire szüksége van {#what-you-need}

- **macOS:** semmi további.
- **Windows:** a [Windows App Runtime](https://learn.microsoft.com/windows/apps/windows-app-sdk/downloads) 1.8-as verziója.
- **Linux:** GTK 4.12-es vagy újabb.

Windows App Runtime vagy GTK nélkül szerkesztheti egy oldal XAML-jét, de az nem rajzolódik ki.

## Oldal tervezése {#design-a-page}

Nyissa meg egy MAUI-oldal `.xaml` fájlját, és válassza a **Tervezés** nézetet.

- Kattintson egy elemre a kijelöléséhez. A **Tulajdonságok** panel és a dokumentumvázlat (**Document Outline**) követi a kijelölést.
- Húzzon egy elemet az **Eszközkészletből** az oldalra.
- Húzza az elemet az áthelyezéséhez. Húzza a fogópontot a mérete módosításához. Verem (stack) elrendezésben az áthelyezés a sorrendet módosítja.
- A törlés, kivágás, másolás, beillesztés és visszavonás a billentyűkkel és a helyi menüből is működik.
- Kattintson duplán egy szövegre, hogy helyben módosítsa.
- A kép fölötti listában telefon, táblagép és asztali gép mérete, valamint világos és sötét téma is választható.

Minden módosítás beíródik az oldal XAML-jébe.

## Ismert problémák {#known-issues}

- Ha a kép és a XAML egymás mellett van, a XAML csak azután mutatja a módosítást, hogy belekattint. A módosítás nem vész el.
- A MAUI XAML-hez nincs kiegészítés.
- Az Android-emulátorban és az iOS Simulatorban történő előnézet nincs benne.
- Két eltérő méretarányú képernyőn a kép az egyiken elmosódottnak tűnhet.

## Amit kipróbáltak {#what-was-tried}

A fejlesztők Ubuntun (ARM64) a Kiegészítőkezelővel telepítették a kiegészítőt az OpenDevelop 6.0.2-be. Az oldal GTK-val rajzolódott ki, kijelöltek egy gombot, módosították a szövegét, és mentették a fájlt. Windowson egérrel jelöltek ki, helyeztek át és méreteztek át egy gombot, illetve vontak vissza műveleteket, közvetlenül a kiadás előtti összeállítással. macOS-en egy korábbi összeállítást próbáltak ki az OpenDevelop 6.0.1-ben. Ezt a kiegészítőt én nem próbáltam ki.
