---
title: OpenAvalon bemutató
description: Az OpenAvalonnal, a WPF és a Windows Forms nyílt forráskódú disztribúciójával készült valódi alkalmazások, például egy IDE és egy munkafolyamat-tervező.
---

# OpenAvalon bemutató

Ezek az alkalmazások az OpenAvalont használják. Mindkettő Windowsos WPF-programként indult, és mindkettő nyílt forráskódú, így elolvashatja, hogyan csinálták.

| Alkalmazás | Mi ez | Korábban | OpenAvalonnal |
|---|---|---|---|
| [OpenDevelop](#opendevelop) | C#- és .NET-IDE | SharpDevelop, Windowsra | Windows, macOS és Linux |
| [Rehosted Workflow Designer](#rehosted-workflow-designer) | Munkafolyamat-tervező | .NET Framework 4.5.2, Windowsra | .NET 10, Linuxra, macOS-re és Windowsra |

## OpenDevelop {#opendevelop}

Az [OpenDevelop](/hu/) a SharpDevelopot folytató IDE, amelyet a LeXtudio fejleszt. A SharpDevelop csak Windowson futott. Az OpenAvalonnal ugyanaz a fajta WPF-felület fut Windowson, macOS-en és Linuxon: dokkolás, kódszerkesztő, tervezők, hibakereső, terminál és sok eszközablak.

![Az OpenDevelop a WPF-tervezőjével](../../manual/images/designer.png)

Ez az OpenAvalon legnagyobb tesztje is: [a saját tesztjei elindítják és vezérlik a valódi IDE-t](../ui-framework/openavalon.md#used-every-day-by-a-large-program).

[Funkciók](../features/README.md) · [Forráskód](https://github.com/lextudio/OpenDevelop)

## Rehosted Workflow Designer {#rehosted-workflow-designer}

Andrei Oros [Rehosted Workflow Designer](https://github.com/orosandrei/Rehosted-Workflow-Designer) projektje megmutatja, hogyan építhető be egy Windows Workflow Foundation-tervező a saját alkalmazásába. A 2014-es eredetihez .NET Framework és Windows kell. 2026 decemberében a szerzője átvitte .NET 10-re és OpenAvalonra, munkafolyamat-futtatókörnyezetként a [CoreWF](https://github.com/UiPath/CoreWF) használatával.

![A Rehosted Workflow Designer egy folyamatábra töréspontján megállva](/openavalon/showcase/rehosted-workflow-designer.png)

*Kép: Andrei Oros, a projekt tárházából, [MIT-licenc](https://github.com/orosandrei/Rehosted-Workflow-Designer/blob/master-crossplatform/License.txt).*

- **Több, mint korábban:** az új verzió hibakeresést is tud végezni egy munkafolyamaton, töréspontokkal, egyes lépésekkel és hívási veremmel. Az eredeti nem tudta.
- **A nyílt forráskód segít:** a Microsoft saját munkafolyamat-tervezőjét sosem portolták. Ez az [OpenDevelop kiegészítőiben](https://github.com/lextudio/opendevelop-addins) lévő tervezőn alapul.
- **Hol fut:** Linuxon, macOS-en és Windowson, ahogy a szerző a projekt leírásában írja.

[Forráskód](https://github.com/orosandrei/Rehosted-Workflow-Designer) · [Mi változott a Windows-verzióhoz képest](https://github.com/orosandrei/Rehosted-Workflow-Designer#differences-from-master-windows)

## Mutassa be alkalmazását {#show-your-application}

Használja az OpenAvalont, vagy éppen átvisz rá egy programot? Szívesen fogadunk olyan pull requesteket, amelyek további alkalmazásokat vesznek fel erre a lapra, még befejezetlen munkáról is.

Szerkessze [ezt a lapot](https://github.com/lextudio/opendevelop-docs/blob/master/openavalon/showcase.md) a [dokumentációs tárházban](https://github.com/lextudio/opendevelop-docs), és írja meg:

- mi az alkalmazás, hivatkozással
- min futott korábban, és mely rendszereken próbálta ki OpenAvalonnal
- mi nem működik még, ha tud ilyenről

Hozzáadhat egy képet, amelyet megmutathatunk, a `public/openavalon/showcase/` mappában. Az angol elég; a szöveget lefordítjuk kínaira.

Ha nem szeretne pull requestet készíteni, [nyisson issue-t](https://github.com/lextudio/openavalon/issues) ugyanezekkel az adatokkal.

Saját WPF-program átviteléhez kezdje a [WPF- vagy Windows Forms-program áttelepítése](../ui-framework/migrating.md) lappal.
