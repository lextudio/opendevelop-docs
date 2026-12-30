---
title: 'OpenDevelop v prohlížeči, na tabletech s Androidem a na iPadu'
description: Vyzkoušejte bezplatné IDE OpenDevelop v prohlížeči Chrome nebo Edge, aniž byste cokoli instalovali. Verze pro tablety s Androidem a pro iPad už brzy. Co která verze umí a co v ní chybí.
---

# V prohlížeči, na tabletech s Androidem a na iPadu {#on-android-tablets-and-in-the-browser}

<a id="android-平板版和网页版"></a><a id="android-平板版與網頁版"></a>

OpenDevelop běží také **na webové stránce**: na adrese [ide.opendevelop.net](https://ide.opendevelop.net/) najdete verzi Preview příštího vydání. Verze pro **tablety s Androidem** a pro **iPad** budou k dispozici už brzy. Ve všech případech jde o skutečné IDE, ne o jeho zmenšenou kopii: má stejné pracovní prostředí, editor a službu jazyka C# jako na počítači a vykresluje ho [OpenAvalon](/openavalon/).

::: info Verze pro Android a iPad ještě nejsou k dispozici
Dnes je nelze stáhnout a termín zatím není stanoven. Tato stránka popisuje, co dělají vývojová sestavení. Do prvního vydání se to může změnit.
:::

## Stručný přehled {#at-a-glance}

| | Počítač | Prohlížeč | Tablet s Androidem | iPad |
|---|---|---|---|---|
| Stav | Vydáno: [nainstalujte si ho](../manual/installation.md) | Preview: [otevřete ho](https://ide.opendevelop.net/) | Už brzy | Už brzy |
| Požadavky | Windows, macOS s čipem Apple nebo Ubuntu, s .NET 11 | Chrome nebo Edge na počítači | Tablet ARM64 s Androidem 11 nebo novějším | iPadOS 17 nebo novější |
| Úpravy kódu C# s doplňováním a označováním chyb | Ano, i Visual Basic | Ano, i Visual Basic | Ano | Ano |
| Sestavení a obnovení balíčků NuGet | Ano | Ano | Ano | Ano |
| Návrhář WPF | Ano | Ano | Ano | Ne |
| Návrhář Windows Forms | Ano | Ano | Ne | Ne |
| Spouštění a ladění konzolových programů a programů WPF a Windows Forms | Ano | Ano | Ano | Ano |
| Spouštění a ladění programů ASP.NET Core | [Ano](../../manual/web-projects.md) | Ne | Ano | Ano |
| Hot Reload | [Ano](../manual/debugging.md#change-code-while-it-runs) | Ne | Ne | Ne |
| Testy jednotek | [Ano](../../manual/unit-testing.md) | Ne | xUnit.net v3 a MSTest | Ne |
| Publikování programu | [Ano](../../manual/publishing.md) | Ne | Nevyzkoušeno | Nevyzkoušeno |
| Git | Ano, s Gitem ve vašem počítači a s libovolným serverem | Ano, přímo Git, s repozitáři na GitHubu | Ano, přímo Git | Ano, Git, který je součástí aplikace |
| Chat s programovacími agenty | [Ano](../../manual/chat.md) | Ne | Ne | Ne |
| Terminál | Ano, s příkazovým prostředím vašeho systému | Ano, s malou sadou příkazů | Ano, s příkazovým prostředím Androidu | Ano, s malou sadou příkazů |

## V prohlížeči {#in-the-browser}

Otevřete [ide.opendevelop.net](https://ide.opendevelop.net/) a IDE je připravené. Není třeba nic instalovat, ani .NET: sada .NET SDK je součástí stránky.

- **Kdykoli si vyzkoušejte nápad** v novém projektu: konzolový program, okno WPF, formulář Windows Forms nebo knihovnu v jazyce C#, Visual Basic nebo F#. Nepotřebujete [žádné přihlášení ani přípravu](../../manual/web.md#make-a-project).
- **Učte se C# bez přípravy počítače.** Začátečníci mohou [napsat, spustit a ladit první program](../../manual/web.md#learn-csharp) bez Visual Studia, bez Visual Studio Code a bez sady .NET SDK.
- **Je to open source,** stejně jako celý OpenDevelop, pod licencí MIT. Kdokoli si může stáhnout [kód](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Launchers/Browser), změnit ho a provozovat vlastní kopii.
- **Pracuje na stránce, ne na serveru.** IDE, kompilátory i váš program jsou WebAssembly v izolovaném prostoru (sandboxu) prohlížeče Chrome nebo Edge. Server odesílá soubory, a když používáte Git, předává jeho požadavky GitHubu. [Nic neukládá](../../manual/web.md#open-source). Balíčky NuGet přicházejí přímo z nuget.org.
- **Slouží k celé práci na programu:** k vytváření, úpravám, návrhu, sestavení, spouštění a ladění.
- **Otevřete repozitář na GitHubu podle jeho adresy:** `https://ide.opendevelop.net/open/<owner>/<repository>` ho naklonuje a otevře jeho řešení. Změny můžete uložit jako commit a odeslat příkazem push v Gitu. Git vyžaduje [přihlášení ke GitHubu](../../manual/web.md#github-sign-in); vše ostatní funguje i bez něj.
- **Sestavujte, spouštějte a laďte konzolové programy** v jazycích C#, Visual Basic a F#. Fungují zarážky s podmínkami, krokování, zásobník volání, proměnné a výjimky.
- **Otevřete složku ve svém počítači.** Změny se přenášejí oběma směry. Soubory, které v takové složce nemáte, zůstávají v prohlížeči i po zavření stránky, dokud nevymažete data webu.
- **Navrhujte okna WPF a formuláře Windows Forms** v projektech, které používají [OpenAvalon](/openavalon/), a spouštějte a laďte program na vlastní kartě nebo ve vlastním okně.

Co ve verzi pro prohlížeč chybí: Chat, Hot Reload, `dotnet publish` a spouštění programů ASP.NET Core. Soubory F# mají barvy, ale ne doplňování kódu. Prohlížeče Firefox a Safari nejsou podporovány. Při první návštěvě se stahuje velké množství dat a sada SDK se stáhne, když otevřete projekt; prohlížeč si obojí uchová pro příští návštěvu.

Stránka [OpenDevelop v prohlížeči](../../manual/web.md) v příručce popisuje, jak začít, které projekty lze spouštět a kde jsou vaše soubory. Chcete-li sami rozhodovat, kdy se webová verze změní, [umístěte ji na vlastní server](../../manual/web-server.md).

## Na tabletu s Androidem {#on-an-android-tablet}

- **Upravujte a sestavujte** projekty C# přímo na tabletu, včetně balíčků NuGet. Sestavení nepotřebuje počítač ani server.
- **Navrhujte okna WPF** dotykem: přetáhněte ovládací prvek z panelu nástrojů, přesuňte ho a změňte jeho vlastnosti.
- **Spouštějte a laďte** konzolové programy, programy WPF, Windows Forms a ASP.NET Core i testy jednotek xUnit.net v3 a MSTest. Program s okny za běhu překrývá IDE.
- **Používejte přímo Git**, v IDE i v terminálu.
- **Používejte terminál** s řadou kláves, které na klávesnici na obrazovce chybí, například Esc, Tab a Ctrl.

Chybí zde návrhář Windows Forms, projekty F#, Hot Reload, Chat a C# Interactive i F# Interactive.

Tato část se týká IDE na tabletu. Chcete-li vytvářet aplikace **pro** Android v IDE na počítači, přečtěte si stránku [Aplikace pro Android a iOS](../../features/mobile.md).

## Na iPadu {#on-the-ipad}

- **Upravujte, sestavujte a spouštějte** konzolové programy a programy WPF, Windows Forms a ASP.NET Core přímo na iPadu. Balíčky NuGet fungují a sestavení nepotřebuje počítač ani server.
- **Laďte je** pomocí zarážek, krokování, zásobníku volání a proměnných. Program s okny se otevře ve vlastním okně vedle IDE.
- **Používejte Git** v IDE i v terminálu. Je součástí aplikace.
- **Otevírejte složky z aplikace Soubory** a měňte soubory v nich.
- **Upravujte XAML** s doplňováním kódu.

Na iPadu musí vše běžet v jedné aplikaci. Proto chybí návrháři, projekty F#, testy jednotek, Hot Reload i Chat a nelze instalovat doplňky.

## Co bylo vyzkoušeno {#what-was-tried}

Vývojová sestavení pro Android běžela v emulátoru, zatím ne na skutečném tabletu, a sestavení pro iPad na jednom iPadu s iPadOS 17. To jsou výsledky vývojářů; autor této stránky tyto dvě verze nepoužil. Veřejný web s webovou verzí byl pro tuto stránku vyzkoušen na Macu s čipem Apple, v prohlížeči založeném na Chromiu: sestavení, spuštění a ladění konzolových programů a programů WPF v jazyce C# a návrh jednoho formuláře v jazyce C# a jednoho v jazyce Visual Basic.
