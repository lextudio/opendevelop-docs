---
title: 'Windows Forms-tervező Windowsra, macOS-re és Linuxra'
description: Ingyenes, nyílt forráskódú vizuális Windows Forms-tervező, amely macOS-en és Linuxon is fut. Húzzon vezérlőket egy űrlapra, a kódot pedig tartsa a Designer.cs fájlban.
---

# Windows Forms-tervező Windowsra, macOS-re és Linuxra

Az OpenDevelopban vizuális tervező van a Windows Formshoz. Az űrlap `.Designer.cs` fájlját olvassa és írja, ezért nincs saját formátuma.

![Egy űrlap a tervezőben egy kijelölt új gombbal és annak tulajdonságaival](../../manual/images/designer-properties.png)

## Mit tehet {#what-you-can-do}

- Húzzon vezérlőket az **Eszközkészlet** panelről egy űrlapra.
- Módosítsa őket a **Tulajdonságok** panelen; minden módosításból egy kódsor lesz az `InitializeComponent` metódusban.
- Adjon hozzá eseménykezelőket az események listájából.
- Állítsa be a betűtípust, a méretét és a stílusait egy helyen.
- Válasszon képet a projekt erőforrásai közül. Az űrlap összeállítás nélkül megjeleníti.
- Helyezzen át és illesszen be vezérlőket tárolók és űrlapok között.
- Állítsa be azt a szöveget, amelyet egy `ToolTip` vagy egy `ErrorProvider` ad egy vezérlőnek.

A lépéseket a kézikönyv [Vizuális tervezők](../manual/designers.md#windows-forms) lapja ismerteti, és megmondja, mit melyik rendszeren próbáltunk ki.

## macOS-en és Linuxon {#on-macos-and-linux}

A Microsoft Windows Forms csak Windowson fut. macOS-en és Linuxon a tervezőnek olyan projektre van szüksége, amely az OpenAvalont használja, egy nyílt forráskódú keretrendszert, amely ott futtatja a Windows Formsot. Sok programnál ez egyetlen sor a projektfájlban. Lásd: [Windows Forms-program áttelepítése](../ui-framework/migrating.md#windows-forms), amely azt is felsorolja, mihez kell több munka.

![A mintaprogram űrlapja a tervezőnézetben macOS-en](../../ui-framework/images/winforms-after.png)

## Jó tudni {#good-to-know}

Egy módosítás csak a saját utasításait érinti, abban a sorrendben, ahogyan a Visual Studio írja. Mielőtt egy meglévő űrlapon kipróbálja, véglegesítse (commit) a munkáját.

Következő lépés: [telepítse az OpenDevelopot](../manual/installation.md).
