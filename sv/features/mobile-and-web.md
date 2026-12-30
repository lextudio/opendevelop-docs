---
title: 'OpenDevelop i webbläsaren, på Android-surfplattor och iPad'
description: Prova den kostnadsfria utvecklingsmiljön OpenDevelop i Chrome eller Edge, utan att installera något. Versioner för Android-surfplattor och iPad kommer snart. Vad var och en kan göra och vad som saknas.
---

# I webbläsaren, på Android-surfplattor och iPad {#on-android-tablets-and-in-the-browser}

<a id="android-平板版和网页版"></a><a id="android-平板版與網頁版"></a>

OpenDevelop körs också **på en webbsida**: på [ide.opendevelop.net](https://ide.opendevelop.net/) finns en förhandsversion av nästa version. Versioner för **Android-surfplattor** och för **iPad** kommer snart. Alla är den riktiga utvecklingsmiljön och inte en mindre kopia: samma arbetsmiljö, redigerare och C#-tjänst som på datorn, ritade av [OpenAvalon](/openavalon/).

::: info Versionerna för Android och iPad är inte tillgängliga än
De kan inte laddas ned i dag, och det finns inget datum än. Den här sidan beskriver vad utvecklingsversionerna gör. Det kan ändras före den första utgåvan.
:::

## Översikt {#at-a-glance}

| | Dator | Webbläsare | Android-surfplatta | iPad |
|---|---|---|---|---|
| Status | Utgiven: [installera den](../manual/installation.md) | Förhandsversion: [öppna den](https://ide.opendevelop.net/) | Kommer snart | Kommer snart |
| Kräver | Windows, macOS på Apple Silicon eller Ubuntu, med .NET 11 | Chrome eller Edge på en dator | En ARM64-surfplatta med Android 11 eller senare | iPadOS 17 eller senare |
| Redigera C# med komplettering och felmarkeringar | Ja, även Visual Basic | Ja, även Visual Basic | Ja | Ja |
| Bygga och återställa NuGet-paket | Ja | Ja | Ja | Ja |
| WPF-designer | Ja | Ja | Ja | Nej |
| Windows Forms-designer | Ja | Ja | Nej | Nej |
| Köra och felsöka konsolprogram, WPF-program och Windows Forms-program | Ja | Ja | Ja | Ja |
| Köra och felsöka ASP.NET Core-program | [Ja](../../manual/web-projects.md) | Nej | Ja | Ja |
| Hot Reload | [Ja](../manual/debugging.md#change-code-while-it-runs) | Nej | Nej | Nej |
| Enhetstester | [Ja](../../manual/unit-testing.md) | Nej | xUnit.net v3 och MSTest | Nej |
| Publicera ett program | [Ja](../../manual/publishing.md) | Nej | Inte provat | Inte provat |
| Git | Ja, med Git på din dator och valfri server | Ja, Git självt, med lagringsplatser på GitHub | Ja, Git självt | Ja, ett Git som ingår i appen |
| Chatta med kodningsagenter | [Ja](../../manual/chat.md) | Nej | Nej | Nej |
| Terminal | Ja, med systemets kommandoskal | Ja, med ett litet urval kommandon | Ja, med kommandoskalet i Android | Ja, med ett litet urval kommandon |

## I webbläsaren {#in-the-browser}

Öppna [ide.opendevelop.net](https://ide.opendevelop.net/), så finns utvecklingsmiljön där. Du behöver inte installera något, inte ens .NET: en .NET SDK följer med sidan.

- **Prova en idé när som helst** i ett nytt projekt: ett konsolprogram, ett WPF-fönster, ett Windows Forms-formulär eller ett bibliotek, i C#, Visual Basic eller F#. Det kräver [ingen inloggning och inga förberedelser](../../manual/web.md#make-a-project).
- **Lär dig C# utan att förbereda en dator.** Nybörjare kan [skriva, köra och felsöka ett första program](../../manual/web.md#learn-csharp) utan Visual Studio, utan Visual Studio Code och utan .NET SDK.
- **Det är öppen källkod,** precis som resten av OpenDevelop, under MIT-licensen. Vem som helst kan hämta [koden](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Launchers/Browser), ändra den och köra en egen kopia.
- **Den arbetar på sidan, inte på en server.** Utvecklingsmiljön, kompilatorerna och ditt program är WebAssembly i sandlådan i Chrome eller Edge. Servern skickar filer, och den vidarebefordrar förfrågningar från Git till GitHub när du använder Git. Den [lagrar ingenting](../../manual/web.md#open-source). NuGet-paket hämtas direkt från nuget.org.
- **Den är gjord för hela arbetet med ett program:** skapa, redigera, designa, bygga, köra och felsöka.
- **Öppna en lagringsplats på GitHub med dess adress:** `https://ide.opendevelop.net/open/<owner>/<repository>` klonar den och öppnar dess lösning. Committa och pusha dina ändringar med Git. Git kräver [en inloggning på GitHub](../../manual/web.md#github-sign-in); allt annat fungerar utan inloggning.
- **Bygg, kör och felsök konsolprogram** i C#, Visual Basic och F#. Brytpunkter med villkor, stegning, anropsstacken, variabler och undantag fungerar.
- **Öppna en mapp på din dator.** Ändringar går åt båda hållen. Filer som du inte har i en sådan mapp stannar i webbläsaren, även när du har stängt sidan, tills du rensar webbplatsens data.
- **Designa WPF-fönster och Windows Forms-formulär** i projekt som använder [OpenAvalon](/openavalon/), och kör och felsök programmet i en egen flik eller ett eget fönster.

Det här saknas: Chatt, Hot Reload, `dotnet publish` och körning av ASP.NET Core-program. F#-filer har färger men ingen komplettering. Firefox och Safari stöds inte. Det första besöket innebär en stor nedladdning, och SDK:n hämtas när du öppnar ett projekt; webbläsaren behåller båda till nästa besök.

[OpenDevelop i webbläsaren](../../manual/web.md) i handboken beskriver hur du börjar, vilka projekt som kan köras och var dina filer finns. Om du själv vill bestämma när den ändras kan du [lägga webbversionen på din egen server](../../manual/web-server.md).

## På en Android-surfplatta {#on-an-android-tablet}

- **Redigera och bygg** C#-projekt på själva surfplattan, med NuGet-paket. Bygget kräver varken dator eller server.
- **Designa WPF-fönster** med fingrarna: dra en kontroll från verktygslådan, flytta den och ändra dess egenskaper.
- **Kör och felsök** konsolprogram, WPF-program, Windows Forms-program och ASP.NET Core-program samt enhetstester med xUnit.net v3 och MSTest. Ett program med fönster täcker utvecklingsmiljön medan det körs.
- **Använd Git självt**, i utvecklingsmiljön och i terminalen.
- **Använd terminalen**, med en rad tangenter som Esc, Tab och Ctrl som saknas på skärmtangentbordet.

Windows Forms-designern, F#-projekt, Hot Reload, Chatt samt C# Interactive och F# Interactive saknas.

Detta handlar om utvecklingsmiljön på en surfplatta. Information om hur du gör appar **för** Android med utvecklingsmiljön på datorn finns i [Android- och iOS-appar](../../features/mobile.md).

## På iPad {#on-the-ipad}

- **Redigera, bygg och kör** konsolprogram, WPF-program, Windows Forms-program och ASP.NET Core-program på själva iPaden. NuGet-paket fungerar, och bygget kräver varken dator eller server.
- **Felsök dem** med brytpunkter, stegning, anropsstacken och variabler. Ett program med fönster öppnas i ett eget fönster bredvid utvecklingsmiljön.
- **Använd Git** i utvecklingsmiljön och i terminalen. Det ingår i appen.
- **Öppna mappar i appen Filer** och ändra filerna där.
- **Redigera XAML** med komplettering.

På en iPad måste allt köras i en enda app. Därför finns det inga designers, inga F#-projekt, inga enhetstester, ingen Hot Reload och ingen Chatt, och du kan inte installera tillägg.

## Vad som har provats {#what-was-tried}

Utvecklingsversionerna för Android har körts i en emulator, ännu inte på en riktig surfplatta, och de för iPad på en iPad med iPadOS 17. Detta är utvecklarnas resultat; jag har inte använt de två versionerna för den här sidan. Jag provade webbversionens offentliga webbplats på en Mac med Apple Silicon, i en webbläsare som bygger på Chromium: jag byggde, körde och felsökte konsolprogram och WPF-program i C#, och designade ett formulär i C# och ett i Visual Basic.
