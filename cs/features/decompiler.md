---
title: 'Bezplatný dekompilátor a ladicí program .NET pro Windows, macOS a Linux'
description: Otevřete knihovnu DLL nebo balíček NuGet jako projekt C# jen pro čtení, orientujte se v jeho typech a laďte dekompilovaný kód se zarážkami. Bezplatné a open source.
---

# Dekompilace a ladění knihovny .NET

Otevřete v OpenDevelopu zkompilovanou knihovnu a stane se z ní projekt C# jen pro čtení vedle vašeho vlastního. Čtete ho ve stejném editoru, prohledáváte stejnými příkazy a zastavujete se v něm stejným ladicím programem. Dekompilátorem je engine nástroje [ILSpy](https://github.com/icsharpcode/ILSpy).

![Program je zastavený na zarážce v dekompilovaném kódu knihovny Newtonsoft.Json, vlevo jsou její typy a dole proměnné](../../features/images/decompiled-debugging.jpg)

Tato stránka se týká verze 6.0.0 a novější.

## Otevření knihovny DLL jako projektu {#open}

Zvolte **Soubor > Otevřít > Sestavení...** a vyberte soubor `.dll`, `.exe` nebo balíček NuGet. Nepotřebujete řešení a není co exportovat ani nastavovat. Sestavení se objeví v panelu **Projekty**.

Uvidíte tam jeho obory názvů, typy a členy spolu se základními a odvozenými typy každého typu. Dvojím kliknutím na některý z nich otevřete jeho kód.

Postup popisuje stránka [Čtení sestavení bez zdrojového kódu](../manual/assemblies.md).

## Ladění kódu, ke kterému nemáte zdrojové soubory {#debug}

Když se váš program zastaví, otevřete v okně **Zásobník volání** rámec knihovny. OpenDevelop knihovnu dekompiluje a zobrazí příkaz, který se provádí. Dál to funguje jako ve vašem vlastním kódu:

- Nastavte zarážky v dekompilovaném souboru. Při dalším spuštění programu budou zasaženy znovu.
- Krokujte po příkazech.
- Prohlížejte místní proměnné.

Pokud ladicí program najde původní symboly a zdrojový kód knihovny, zobrazí místo toho je. Jak na to a co dělat, když se žádný kód neotevře, popisuje stránka [Ladění kódu bez zdrojových souborů](../manual/debugging.md#decompiled-code).

## Použití zbytku IDE {#in-the-ide}

- **Přejít k definici** na typu z knihovny otevře jeho kód.
- **Najít odkazy** vede z vašeho kódu do otevřeného sestavení a zpět.
- **Analyzovat** ukáže, kde se typ nebo člen používá.
- **Zobrazit IL** otevře IL, i s příkazy C# mezi instrukcemi.
- **Uložit jako projekt C#...** zapíše kód do složky.

Je tu také hledání z dekompilátoru, tabulky metadat, prostředky a porovnání dvou sestavení. Pokud ILSpy znáte, viz [OpenDevelop jako náhrada za ILSpy](../manual/ilspy.md).

## Dobré vědět {#good-to-know}

- Kód vzniká ze zkompilovaného souboru. Může vypadat jinak než původní zdrojový kód a uložený projekt se bez úprav nemusí sestavit.
- U velké knihovny trvá první ladění nějaký čas. Základní knihovna .NET na mém počítači potřebovala 20 až 25 sekund.
- Programy pro .NET Framework lze číst, ale ne ladit.

Vyzkoušel jsem to v macOS a Linuxu, většinou prostřednictvím automatizace IDE, a vývojáři vyzkoušeli ladění ve Windows. Stránky příručky uvádějí, co vyzkoušeno nebylo.

Další krok: [nainstalujte OpenDevelop](../manual/installation.md).
