---
title: 'WPF-tervező Windowsra, macOS-re és Linuxra'
description: Ingyenes, nyílt forráskódú vizuális WPF-tervező, amely macOS-en és Linuxon is fut. Húzzon vezérlőket, állítson be tulajdonságokat és eseményeket, és tartsa tisztán az XAML-t.
---

# WPF-tervező Windowsra, macOS-re és Linuxra

Az OpenDevelopban vizuális tervező van a WPF-ablakokhoz. A kép és az XAML egymás mellett látható, és a tervezőben végzett módosítás az XAML-fájl módosítása.

![Egy WPF-ablak a tervezőben, mellette az Eszközkészlet panel](../../manual/images/designer-tools.png)

## Mit tehet {#what-you-can-do}

- Húzzon vezérlőket az **Eszközkészlet** panelről az ablakra.
- Írjon XAML-t, és nézze, hogyan [követi a terv gépelés közben](../manual/designers.md#live-design).
- Jelöljön ki egy elemet a képen vagy a **Vázlat** panelen, és módosítsa a **Tulajdonságok** panelen.
- Adjon hozzá eseménykezelőt: a tervező beírja az attribútumot az XAML-be, az üres metódust pedig a kódba. Ez C#, Visual Basic és F# nyelven működik.
- Nézzen meg egy módosítást egy futó programban az XAML Hot Reload segítségével.

A lépéseket a kézikönyv [Vizuális tervezők](../manual/designers.md) lapja ismerteti.

## Mely projektek hol működnek {#which-projects-work-where}

| A projektje ezt használja | Windows | macOS és Linux |
|---|---|---|
| Microsoft WPF | Maga a Microsoft WPF rajzolja meg | Nem rajzolódik meg: a Microsoft WPF csak Windowson fut |
| [OpenAvalon](../ui-framework/README.md) | Igen | Igen |

Az OpenAvalon nyílt forráskódú keretrendszer, amely mindhárom rendszeren futtatja a WPF-programokat. Sok programnál a változtatás a projektfájl első sora, az XAML- és C#-fájlok pedig változatlanok maradnak. A [WPF-program áttelepítése](../ui-framework/migrating.md) egy mintán mutatja be, és felsorolja, mihez kell több munka.

![Ugyanaz az ablak a tervezőnézetben macOS-en a módosítás után](../../ui-framework/images/wpf-after.png)

## Kérdések {#questions}

### Ingyenes a tervező? {#is-the-designer-free}

Igen. Az OpenDevelop MIT-licenc alatt áll, kereskedelmi munkához is.

### Tervezhetek WPF-ablakot Macen? {#can-i-design-a-wpf-window-on-a-mac}

Igen, ha a projekt az OpenAvalont használja. [Az első OpenAvalon-program](../ui-framework/first-program.md) a nulláról indul.

Következő lépés: [telepítse az OpenDevelopot](../manual/installation.md).
