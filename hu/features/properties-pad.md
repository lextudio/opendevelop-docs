---
title: 'Tulajdonságszerkesztők WPF-hez és Windows Formshoz Windowson, macOS-en és Linuxon'
description: Állítson be betűtípusokat, színeket, színátmeneteket, méreteket és margókat az ingyenes OpenDevelop IDE-ben, értékek kézi beírása nélkül, WPF-ablakokhoz és Windows Forms-űrlapokhoz.
---

# Tulajdonságszerkesztők WPF-hez és Windows Formshoz

Az OpenDevelop **Tulajdonságok** panelje megmutatja, mit módosíthat a tervben kijelölt elemen. A 6.0.0-tól a betűtípusoknak, a színeknek és az elrendezésnek saját szerkesztőjük van ott. Ugyanúgy néznek ki WPF-ablaknál és Windows Forms-űrlapnál.

## Mit tehet {#what-you-can-do}

- **Betűtípus:** válassza ki a családot, a méretet és a stílusokat [egy helyen](../manual/designers.md#font-area).
- **Szín:** válasszon színt, vagy írja be a számértékeit [a tulajdonság alatt](../manual/designers.md#brush-area). A terv azonnal megjeleníti.
- **Színátmenet:** adjon egy WPF-elemnek több színből álló ecsetet, és mozgassa a színeket egy sávon.
- **Méret és pozíció:** írja be mindkét számot [egy sorban](../manual/designers.md#layout-area). A WPF-ben a pozíció helyett igazítógombok vannak.
- **Margó és belső margó:** használjon oldalanként egy mezőt, vagy írja be egy mezőbe a `8,4` értéket mind a négy beállításához.
- **Események:** írja be egy kezelő nevét egy esemény mellé, és a tervező [megírja a metódust](../manual/designers.md#event-names).

Egyetlen **Visszavonás** egy módosítást von vissza.

## Mi történik a kóddal {#what-becomes-of-your-code}

A panelnek nincs saját formátuma. Egy WPF-ablakban a módosítás egy attribútum vagy elem az XAML-ben. Egy űrlapon a módosítás egy sor az `InitializeComponent` metódusban, például ez egy névvel rendelkező színhez:

```csharp
ok.BackColor = System.Drawing.SystemColors.Highlight;
```

## Jó tudni {#good-to-know}

- Ebben a szerkesztőben a Windows Formsnál nincsenek színátmenetek és képek, mert a színei egyszerű színek.
- A Microsoft WPF-nél és Windows Formsnál a tervezőnézet csak Windowson működik. macOS-en és Linuxon a projektnek [OpenAvalonra](../ui-framework/migrating.md) van szüksége.
- Ezeket a szerkesztőket Apple-chipes macOS-en próbáltam ki a 6.0.0 egyik tesztverziójával. A kézikönyv megmondja, [mit próbáltunk ki és mit nem](../manual/designers.md#brush-area).

Lásd még a [WPF-tervezőt](wpf-designer.md) és a [Windows Forms-tervezőt](windows-forms-designer.md). Következő lépés: [telepítse az OpenDevelopot](../manual/installation.md).
