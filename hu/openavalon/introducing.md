---
title: Az OpenAvalon bemutatása
description: Ismerje meg az OpenAvalont, a WPF és a Windows Forms nyílt forráskódú disztribúcióját, amely egy ismerős programozási modellt visz több platformra.
---

# Az OpenAvalon bemutatása

**Ismerős WPF. Több lehetőség.**

Az OpenAvalon a WPF és a Windows Forms nyílt forráskódú disztribúciója, amelyet a LeXtudio tart karban. Egyesíti a LibreWPF, a LibreWinForms és a ProGPU nyílt forráskódú projekteket, és hozzáadja saját tervezési munkánkat és javításainkat. Segítségével a fejlesztők XAML- és .NET-tapasztalatukra építhetnek asztali gépen, mobileszközön és a weben.

## Ismerős kiindulópont {#a-familiar-place-to-start}

Alkalmazás készítéséhez használjon XAML-t, vezérlőket, elrendezéseket, stílusokat és adatkötést. Fedezze fel asztali gépen a Windowst, a macOS-t és a Linuxot, mobilon az iOS-t és az Androidot, a böngészőben pedig a WebAssemblyt. Ugyanaz a nézet megosztható a célplatformok között, miközben minden alkalmazás a platformjához és a képernyőjéhez igazodik.

Az OpenDevelop az OpenAvalont használja WPF-alapú IDE-jéhez Windowson, macOS-en és Linuxon. Ez egy OpenAvalonnal épült alkalmazás; az Öné az OpenDevelop nélkül is használhatja.

## Út az új lehetőségekhez {#a-path-to-new-possibilities}

Az XAML-forrásgenerátor az XAML-t összeállításkor kóddá alakítja, és támogatja a típusos kötési útvonalakat. Az F#-projektek is használhatnak generált XAML-t. A NativeAOT utat nyit az előre lefordított natív közzétételhez a támogatott alkalmazásoknál, a böngészős gazda pedig WebGPU-t használ.

Az OpenAvalon-csomagok előzetes kiadások. Az API-kompatibilitás, a renderelés, a kisegítő lehetőségek, a nyomtatás és a telepítés támogatása platformonként és alkalmazásonként eltér; tesztelje azokat az utakat, amelyekre a projektjének szüksége van. A mobil- és böngészőfejlesztés a platform számításifeladatait és eszközeit igényli.

## Nyíltan fejlesztve {#built-in-the-open}

Az OpenAvalon a Microsoft nyílt forráskódú WPF-jére és Windows Formsára, valamint a LibreWPF-re, a LibreWinFormsra és a ProGPU-ra épül. Átvesszük az új munkát ezekből a projektekből, a javításainkat és fejlesztéseinket pedig felajánljuk nekik. Köszönjük a karbantartóiknak és közreműködőiknek: nélkülük nem lenne OpenAvalon.

Az OpenAvalon saját kódja az [MIT-licencet](https://github.com/lextudio/openavalon/blob/main/LICENSE) használja. A [harmadik felek közleményei](https://github.com/lextudio/openavalon/blob/main/THIRD-PARTY-NOTICES.md) felsorolják a benne lévő projekteket és licenceiket.

[Csomagok beszerzése](/hu/ui-framework/use-openavalon) · [A forráskód böngészése](https://github.com/lextudio/openavalon) · [Minták felfedezése](https://github.com/lextudio/openavalon/tree/main/samples)
