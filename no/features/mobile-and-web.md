---
title: 'OpenDevelop i nettleseren, på Android-nettbrett og på iPad'
description: Prøv det gratis utviklingsmiljøet OpenDevelop i Chrome eller Edge, uten å installere noe. Versjoner for Android-nettbrett og iPad kommer snart. Her ser du hva hver versjon kan, og hva den mangler.
---

# I nettleseren, på Android-nettbrett og på iPad {#on-android-tablets-and-in-the-browser}

<a id="android-平板版和网页版"></a><a id="android-平板版與網頁版"></a>

OpenDevelop kjører også **på en nettside**: På [ide.opendevelop.net](https://ide.opendevelop.net/) finner du en forhåndsversjon av neste versjon. Versjoner for **Android-nettbrett** og for **iPad** kommer snart. Alle er det virkelige utviklingsmiljøet og ikke en mindre kopi: den samme arbeidsbenken, det samme redigeringsprogrammet og den samme C#-tjenesten som på skrivebordet, tegnet av [OpenAvalon](/openavalon/).

::: info Versjonene for Android og iPad er ikke tilgjengelige ennå
De kan ikke lastes ned i dag, og det er ikke satt noen dato ennå. Denne siden beskriver hva utviklingsversjonene gjør. Det kan endre seg før den første utgivelsen.
:::

## Oversikt {#at-a-glance}

| | Skrivebord | Nettleser | Android-nettbrett | iPad |
|---|---|---|---|---|
| Status | Utgitt: [installer](../manual/installation.md) | Forhåndsversjon: [åpne](https://ide.opendevelop.net/) | Kommer snart | Kommer snart |
| Krever | Windows, macOS på Apple silicon eller Ubuntu, med .NET 11 | Chrome eller Edge på en datamaskin | Et ARM64-nettbrett med Android 11 eller nyere | iPadOS 17 eller nyere |
| Redigere C# med fullføring og feilmarkering | Ja, også Visual Basic | Ja, også Visual Basic | Ja | Ja |
| Bygge og gjenopprette NuGet-pakker | Ja | Ja | Ja | Ja |
| WPF-designer | Ja | Ja | Ja | Nei |
| Windows Forms-designer | Ja | Ja | Nei | Nei |
| Kjøre og feilsøke konsoll-, WPF- og Windows Forms-programmer | Ja | Ja | Ja | Ja |
| Kjøre og feilsøke ASP.NET Core-programmer | [Ja](../../manual/web-projects.md) | Nei | Ja | Ja |
| Hot Reload | [Ja](../manual/debugging.md#change-code-while-it-runs) | Nei | Nei | Nei |
| Enhetstester | [Ja](../../manual/unit-testing.md) | Nei | xUnit.net v3 og MSTest | Nei |
| Publisere et program | [Ja](../../manual/publishing.md) | Nei | Ikke prøvd | Ikke prøvd |
| Git | Ja, med Git på datamaskinen din og en hvilken som helst server | Ja, selve Git, med repositorier på GitHub | Ja, selve Git | Ja, en Git som er en del av appen |
| Chat med kodeagenter | [Ja](../../manual/chat.md) | Nei | Nei | Nei |
| Terminal | Ja, med skallet i systemet ditt | Ja, med et lite sett kommandoer | Ja, med skallet i Android | Ja, med et lite sett kommandoer |

## I nettleseren {#in-the-browser}

Åpne [ide.opendevelop.net](https://ide.opendevelop.net/), så er utviklingsmiljøet der. Du trenger ikke å installere noe, ikke engang .NET: En .NET SDK følger med siden.

- **Prøv en idé når som helst** i et nytt prosjekt: et konsollprogram, et WPF-vindu, et Windows Forms-skjema eller et bibliotek, i C#, Visual Basic eller F#. Det krever [ingen pålogging og ingen forberedelser](../../manual/web.md#make-a-project).
- **Lær C# uten å klargjøre en datamaskin.** Nybegynnere kan [skrive, kjøre og feilsøke sitt første program](../../manual/web.md#learn-csharp) uten Visual Studio, Visual Studio Code eller .NET SDK.
- **Det er åpen kildekode,** som alt i OpenDevelop, under MIT-lisensen. Alle kan hente [koden](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Launchers/Browser), endre den og kjøre en kopi.
- **Det arbeider på siden, ikke på en server.** Utviklingsmiljøet, kompilatorene og programmet ditt er WebAssembly i sandkassen til Chrome eller Edge. Serveren sender filer, og den sender forespørslene fra Git videre til GitHub når du bruker Git. Den [lagrer ingenting](../../manual/web.md#open-source). NuGet-pakker kommer direkte fra nuget.org.
- **Det er laget for hele arbeidet med et program:** opprette, redigere, designe, bygge, kjøre og feilsøke.
- **Åpne et GitHub-repositorium med adressen:** `https://ide.opendevelop.net/open/<owner>/<repository>` kloner det og åpner løsningen i det. Commit og push endringene dine med Git. Git krever [pålogging på GitHub](../../manual/web.md#github-sign-in); alt annet virker uten.
- **Bygg, kjør og feilsøk konsollprogrammer** i C#, Visual Basic og F#. Stoppunkter med betingelser, trinnvis kjøring, kallstakken, variabler og unntak virker.
- **Åpne en mappe på datamaskinen din.** Endringer går begge veier. Filer som du ikke har i en slik mappe, blir værende i nettleseren, også etter at du lukker siden, helt til du sletter dataene for nettstedet.
- **Design WPF-vinduer og Windows Forms-skjemaer** i prosjekter som bruker [OpenAvalon](/openavalon/), og kjør og feilsøk programmet i en egen fane eller et eget vindu.

Dette mangler: Chat, Hot Reload, `dotnet publish` og kjøring av ASP.NET Core-programmer. F#-filer har farger, men ingen fullføring. Firefox og Safari støttes ikke. Det første besøket er en stor nedlasting, og SDK-en følger når du åpner et prosjekt. Nettleseren beholder begge til neste besøk.

[OpenDevelop i nettleseren](../../manual/web.md) i håndboken forteller hvordan du begynner, hvilke prosjekter den kan kjøre, og hvor filene dine er. Hvis du selv vil bestemme når den endres, kan du [legge nettversjonen på din egen server](../../manual/web-server.md).

## På et Android-nettbrett {#on-an-android-tablet}

- **Rediger og bygg** C#-prosjekter på selve nettbrettet, med NuGet-pakker. Byggingen krever verken datamaskin eller server.
- **Design WPF-vinduer** med berøring: Dra en kontroll fra verktøykassen, flytt den og endre egenskapene.
- **Kjør og feilsøk** konsoll-, WPF-, Windows Forms- og ASP.NET Core-programmer og enhetstester i xUnit.net v3 og MSTest. Et program med vinduer dekker utviklingsmiljøet mens det kjører.
- **Bruk selve Git**, i utviklingsmiljøet og i terminalen.
- **Bruk terminalen**, med en rad med taster som Esc, Tab og Ctrl, som skjermtastaturet mangler.

Dette mangler: Windows Forms-designeren, F#-prosjekter, Hot Reload, Chat og C# og F# Interactive.

Dette handler om utviklingsmiljøet på et nettbrett. Hvis du vil lage apper **for** Android med utviklingsmiljøet på skrivebordet, kan du se [Android- og iOS-apper](../../features/mobile.md).

## På iPad {#on-the-ipad}

- **Rediger, bygg og kjør** konsoll-, WPF-, Windows Forms- og ASP.NET Core-programmer på selve iPad-en. NuGet-pakker virker, og byggingen krever verken datamaskin eller server.
- **Feilsøk dem** med stoppunkter, trinnvis kjøring, kallstakken og variabler. Et program med vinduer åpnes i et eget vindu ved siden av utviklingsmiljøet.
- **Bruk Git** i utviklingsmiljøet og i terminalen. Git er en del av appen.
- **Åpne mapper i Filer-appen** og endre filene der.
- **Rediger XAML** med fullføring.

På en iPad må alt kjøre i én app. Derfor er det ingen designere, ingen F#-prosjekter, ingen enhetstester, ingen Hot Reload og ingen Chat, og du kan ikke installere tillegg.

## Hva som er prøvd {#what-was-tried}

Utviklingsversjonene for Android har kjørt på en emulator, ennå ikke på et virkelig nettbrett, og de for iPad på én iPad med iPadOS 17. Dette er resultatene til utviklerne; jeg har ikke brukt de to versjonene for denne siden. Jeg prøvde det offentlige nettstedet for nettversjonen på en Mac med Apple silicon, i en nettleser basert på Chromium: Jeg bygde, kjørte og feilsøkte konsoll- og WPF-programmer i C# og designet ett skjema i C# og ett i Visual Basic.
