# Migrera ett WPF- eller Windows Forms-program

För många program är migreringen till [OpenAvalon](openavalon.md) en enda rad i projektfilen. Den här sidan gör det i OpenDevelop med två små exempel. Bilderna kommer från macOS.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Använd en genomgång för att följa stegen i IDE:n: [Kör ett WPF- eller Windows Forms-program på alla system](../manual/walkthroughs/move-to-openavalon.md).
<!-- /walkthroughs -->

## Innan du börjar {#before-you-start}

- Använd OpenDevelop 6.0.0 eller nyare.
- Committa ditt arbete, så att du kan gå tillbaka.
- Projektfilen måste vara i SDK-stil: dess första rad anger ett `Sdk`. [Konvertera ett gammalt projekt](../manual/projects.md#sdk-style) på Windows först.
- Projektet måste ha .NET 10 eller .NET 11 som mål. Om det har .NET Framework eller en äldre .NET som mål uppgraderar du det på Windows först och kontrollerar att det fortfarande fungerar.
- Leta efter delarna i [Vad som kräver mer arbete](#what-needs-more-work).

## WPF {#wpf}

Exemplet är [TipCalculator](../../ui-framework/samples/TipCalculator), ett fönster med en textruta, ett skjutreglage och databindning.

### 1. Öppna projektet {#1-open-the-project}

Välj **Arkiv > Öppna > Projekt/lösning** och markera `TipCalculator.csproj`. På macOS och Linux säger designvyn för `MainWindow.xaml` att den inte kan visa ett projekt för Microsofts WPF:

![Designvyn säger att projektet använder Microsoft WPF, som bara körs på Windows](../../ui-framework/images/wpf-before.png)

**Bygg > Bygg lösning** misslyckas också där. Panelen **Fellista** säger att ett projekt med Windows som mål inte kan byggas på det här operativsystemet. På Windows fungerar båda.

### 2. Byt SDK {#2-change-the-sdk}

Högerklicka på projektet i panelen **Projekt** och välj **Redigera projektfil**. Ändra den första raden och ingenting annat:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

Spara filen. OpenDevelop läser in projektet igen.

![Projektfilen med den nya första raden, och felen från det senaste bygget nedanför](../../ui-framework/images/wpf-project-file.png)

Målramverket förblir `net10.0-windows`, och `UseWPF` står också kvar. Programmet körs ändå på alla system.

### 3. Bygg och titta på fönstret {#3-build-and-look-at-the-window}

Välj **Bygg > Bygg lösning**. Det första bygget laddar ned OpenAvalon. Designvyn för `MainWindow.xaml` visar sedan fönstret, och raden under den anger OpenAvalon:

![Designvyn visar dricksräknarens fönster](../../ui-framework/images/wpf-after.png)

### 4. Kör det {#4-run-it}

Välj **Felsök > Kör utan felsökare**. XAML- och C#-filerna är fortfarande desamma som förut.

## Windows Forms {#windows-forms}

Exemplet är [Notes](../../ui-framework/samples/Notes), ett formulär med en textruta, en knapp och en lista. Stegen är desamma, och det är samma rad:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

`UseWindowsForms` och målramverket förblir som de är.

Efter bygget visar designvyn formuläret:

![Designvyn visar anteckningsprogrammets formulär](../../ui-framework/images/winforms-after.png)

## Lösningar med flera projekt {#solutions-with-several-projects}

Skriv versionen en gång, i en `global.json`-fil i lösningens mapp:

```json
{
  "msbuild-sdks": {
    "OpenAvalon.Sdk": "12.0.0-preview.242"
  }
}
```

Projekten använder sedan `Sdk="OpenAvalon.Sdk"` utan version. Om du redan har en `global.json` lägger du till delen `msbuild-sdks` i den. Ändra varje projekt som använder WPF eller Windows Forms. Projekt som inte använder någotdera förblir som de är.

## Om redigeraren fortfarande visar fel {#if-the-editor-still-shows-errors}

Bygg lösningen. Redigeraren kan markera typerna i det nya SDK:t, och andra namn, som fel tills ett bygge har laddat ned paketen och skapat den saknade koden.

## Vad som kräver mer arbete {#what-needs-more-work}

Ett program som går att bygga är inte färdigt. Dessa delar beror på Windows, så titta på dem en och en:

| Ditt program använder | Vad du kan vänta dig |
|---|---|
| Windows-funktioner via `DllImport`, fönsterhandtag (`HWND`) eller COM | De finns inte på macOS och Linux. Ersätt dem, eller anropa dem bara på Windows. |
| `D3DImage`, Direct3D eller inbyggda kontroller inuti ett fönster | Inte portabelt. Planera en ersättning. |
| Utskrift i ett WPF-program | Använder CUPS på macOS och Linux. Testa det med dina egna dokument. |
| Utskrift i ett Windows Forms-program | Fungerar bara på Windows. Från 12.0.0-preview.225 öppnas förhandsgranskningen även på macOS och Linux, men knappen **Print** fungerar inte där. |
| `NotifyIcon`, en ikon i meddelandefältet | Programmet körs på macOS och Linux, men ingen ikon visas där. Gör den inte till det enda sättet att öppna eller stänga ett fönster. |
| `RenderTargetBitmap`, till exempel för att spara ett fönster som en bild | Fungerade i ett litet program på macOS. Testa det på de andra systemen. |
| Skärmläsare och andra tillgänglighetsverktyg | Delvis på Windows och macOS, och ingenting på Linux ännu. |
| Bibliotek från andra företag | Många fungerar utan ändring. Testa vart och ett, framför allt om det anropar Windows självt. |
| Filsökvägar | Använd `Path.Combine`. Filnamn skiljer mellan versaler och gemener på de flesta Linux-system. |

[Vad OpenAvalon erbjuder](openavalon.md#what-openavalon-provides) visar läget för varje del.

Testa sedan programmet på varje system som du vill stödja.

Om något fungerar med Microsofts version men inte här får du gärna [öppna ett ärende](README.md#getting-help) med ett litet program som visar det.

Jag provade båda exemplen i en testversion av 6.0.0 på macOS med Apple silicon, genom utvecklingsmiljöns automatisering: med .NET 11 gick de att bygga, öppnades i designern och startade. Med .NET 10 gick de att bygga och startade. Det var med 12.0.0-preview.220. Med 12.0.0-preview.242 har jag bara byggt dem. Jag har inte provat Windows och Linux.
