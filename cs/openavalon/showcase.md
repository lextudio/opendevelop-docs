---
title: Ukázkové aplikace OpenAvalon
description: Skutečné aplikace vytvořené s OpenAvalon, open-source distribucí WPF a Windows Forms, například IDE a návrhář pracovních postupů.
---

# Ukázkové aplikace OpenAvalon

Tyto aplikace používají OpenAvalon. Obě začaly jako programy WPF pro Windows a obě jsou open source, takže si můžete přečíst, jak to udělaly.

| Aplikace | Co to je | Dříve | S OpenAvalon |
|---|---|---|---|
| [OpenDevelop](#opendevelop) | IDE pro C# a .NET | SharpDevelop, pro Windows | Windows, macOS a Linux |
| [Rehosted Workflow Designer](#rehosted-workflow-designer) | Návrhář pracovních postupů | .NET Framework 4.5.2, pro Windows | .NET 10, pro Linux, macOS a Windows |

## OpenDevelop {#opendevelop}

[OpenDevelop](/cs/) je IDE, které pokračuje v SharpDevelopu a vyvíjí ho LeXtudio. SharpDevelop běžel jen ve Windows. S OpenAvalon stejný druh rozhraní WPF běží ve Windows, macOS a Linuxu: dokování, editor kódu, návrháři, ladicí program, terminál a mnoho oken nástrojů.

![OpenDevelop se svým návrhářem WPF](../../manual/images/designer.png)

Je to také největší test OpenAvalon: [jeho vlastní testy spouštějí skutečné IDE a ovládají ho](../ui-framework/openavalon.md#used-every-day-by-a-large-program).

[Funkce](../features/README.md) · [Zdrojový kód](https://github.com/lextudio/OpenDevelop)

## Rehosted Workflow Designer {#rehosted-workflow-designer}

[Rehosted Workflow Designer](https://github.com/orosandrei/Rehosted-Workflow-Designer), jehož autorem je Andrei Oros, ukazuje, jak do vlastní aplikace vložit návrhář pro Windows Workflow Foundation. Původní verze z roku 2014 potřebuje .NET Framework a Windows. V prosinci 2026 ji autor přenesl na .NET 10 a OpenAvalon s [CoreWF](https://github.com/UiPath/CoreWF) jako modulem runtime pracovních postupů.

![Rehosted Workflow Designer zastavený na zarážce v diagramu toku](/openavalon/showcase/rehosted-workflow-designer.png)

*Obrázek: Andrei Oros, z repozitáře projektu, [licence MIT](https://github.com/orosandrei/Rehosted-Workflow-Designer/blob/master-crossplatform/License.txt).*

- **Víc než dřív:** nová verze umí pracovní postup ladit, se zarážkami, krokováním a zásobníkem volání. Původní to neuměla.
- **Open source pomáhá:** vlastní návrhář pracovních postupů od Microsoftu nebyl nikdy přenesen. Tento vychází z návrháře v [doplňcích OpenDevelopu](https://github.com/lextudio/opendevelop-addins).
- **Kde běží:** v Linuxu, macOS a Windows, jak uvádí jeho autor v popisu projektu.

[Zdrojový kód](https://github.com/orosandrei/Rehosted-Workflow-Designer) · [Co se změnilo oproti verzi pro Windows](https://github.com/orosandrei/Rehosted-Workflow-Designer#differences-from-master-windows)

## Ukažte svou aplikaci {#show-your-application}

Používáte OpenAvalon, nebo na něj program přenášíte? Uvítáme pull requesty, které na tuto stránku přidají další aplikace, i pro práci, která ještě není dokončená.

Upravte [tuto stránku](https://github.com/lextudio/opendevelop-docs/blob/master/openavalon/showcase.md) v [repozitáři dokumentace](https://github.com/lextudio/opendevelop-docs) a uveďte:

- co je to za aplikaci, s odkazem na ni
- na čem běžela dříve a na kterých systémech jste ji s OpenAvalon vyzkoušeli
- co zatím nefunguje, pokud o něčem víte

Můžete přidat obrázek, který smíme zobrazit, do `public/openavalon/showcase/`. Stačí angličtina; text přeložíme do čínštiny.

Pokud nechcete vytvářet pull request, [otevřete issue](https://github.com/lextudio/openavalon/issues) se stejnými údaji.

Chcete-li přenést vlastní program WPF, začněte stránkou [Migrace programu WPF nebo Windows Forms](../ui-framework/migrating.md).
