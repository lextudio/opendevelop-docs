---
description: Ladda ned och installera OpenDevelop på Windows, macOS eller Ubuntu, och välj den .NET-körmiljö och .NET SDK som det behöver.
---

# Installera OpenDevelop

Om du vill prova OpenDevelop utan att installera något öppnar du [webbversionen](web.md) i Chrome eller Edge. Den är en förhandsversion och inte lika stabil som versionen som du installerar.

## Vad du behöver {#what-you-need}

- En dator med Windows, macOS eller Ubuntu. Se [System som stöds](#supported-systems). Versioner för [Android-surfplattor](../features/mobile-and-web.md#on-an-android-tablet) och [iPad](../features/mobile-and-web.md#on-the-ipad) kommer snart.
- [Körmiljön för .NET 11](https://dotnet.microsoft.com/download/dotnet/11.0), som kör själva OpenDevelop.
- En .NET SDK, som bygger dina projekt. SDK:ns installationsprogram innehåller den matchande körmiljön, så .NET 11 SDK täcker båda. Nya projekt har .NET 10 som mål om dess körmiljö också är installerad, och annars den senaste versionen som du har.
- För projekt som du redan har: de måste vara i [SDK-stil](projects.md#sdk-style). Äldre projektfiler stöds inte.

## System som stöds {#supported-systems}

| System | Processor | Stöd |
|---|---|---|
| Windows | x64, ARM64 | Officiellt |
| macOS | Apple Silicon | Officiellt |
| Ubuntu 26.04 eller senare | x64, ARM64 | Officiellt |
| Andra Linux-distributioner | x64, ARM64 | I mån av möjlighet |

**Officiellt** betyder att vi bygger och testar OpenDevelop för det här systemet och arbetar med de fel som uppstår där.

**I mån av möjlighet** betyder att OpenDevelop kanske körs där, men att vi inte testar det. Distributionen måste ha glibc 2.43 eller senare. Du kan rapportera ett fel, men vi lovar inte att åtgärda det. Om felet också uppstår på Ubuntu anger du det i rapporten.

Det som den här handboken säger om utvecklingsmiljön på Linux gäller Ubuntu.

## Ladda ned och starta {#download-and-start}

Ladda ned filen för ditt system från [sidan med utgåvor](https://github.com/lextudio/OpenDevelop/releases) och läs om kända problem i versionsinformationen.

**Windows.** Packa upp `OpenDevelop-win.7z`. Windows 11 öppnar `.7z`-filer på egen hand; äldre versioner behöver 7-Zip. Kör `OpenDevelop.exe`, eller `OpenDevelopARM64.exe` på en ARM64-dator.

Utgåvorna innehåller också `OpenDevelop-setup.exe` för Windows 11. Det laddar ned OpenDevelop, frågar efter en mapp och installerar det där. Det tar den senaste utgåvan. En mapp i din användarprofil kräver ingen administratörsbehörighet. Installationsprogrammet installerar inte .NET: det varnar när körmiljön saknas. Se [Starta OpenDevelop på Windows](https://github.com/lextudio/OpenDevelop/blob/master/WINDOWS.md) om utvecklingsmiljön inte startar.

**macOS.** Öppna `OpenDevelop-macos.dmg` och kopiera OpenDevelop till mappen Program. Första gången frågar macOS om ett program från internet ska öppnas: välj **Öppna**. Från och med version 6.0.0 är OpenDevelop signerat och kontrollerat av Apple.

Om macOS vägrar att öppna en äldre version tar du bort karantänmarkeringen och startar den igen:

```bash
xattr -d com.apple.quarantine /Applications/OpenDevelop.app
```

**Ubuntu och andra Linux-distributioner.** Packa upp `OpenDevelop-linux-x64.tar.xz` eller `OpenDevelop-linux-arm64.tar.xz` och kör filen `OpenDevelop` i den. Om det inte startar, se [Starta OpenDevelop på Linux](https://github.com/lextudio/OpenDevelop/blob/master/LINUX.md) för de bibliotek som behövs.

Från 6.0.1 hittar startskriptet `OpenDevelop` även ett .NET SDK som inte finns i din `PATH`, till exempel i `~/.dotnet`. Om det inte hittar någon .NET 11-körmiljö talar det om vad du ska installera.

Dialogrutorna som öppnar eller sparar filer och mappar använder `zenity` eller `kdialog`. Om inget av dem är installerat visas ingen sådan dialogruta. På Ubuntu installerar du ett med `sudo apt install zenity`.

## Välj .NET SDK {#choose-the-net-sdk}

OpenDevelop kompilerar, felsöker och testar dina projekt med den SDK som är vald i **Verktyg > Inställningar > Allmänt > .NET SDK**. Standardvalet är den SDK som är installerad för hela systemet.

Sidan visar de SDK:er som OpenDevelop hittar, upp till .NET SDK 11. Om du vill använda en annan, till exempel en nyare SDK eller en som du har packat upp i en mapp, väljer du **Lägg till anpassad sökväg...**.

### Byggverktyg i Windows {#build-tools}

I Windows har samma sida gruppen **Byggverktyg**. Den anger vilket program som bygger dina .NET-projekt:

- **Bygg .NET-projekt med .NET CLI**, standardvalet.
- **Bygg .NET-projekt med MSBuild i Visual Studio**. Återställning, bygge, ombygge, rensning och publicering körs då med det programmet, med det SDK som du valde ovan. Publicering har inte provats med det här valet.

Under det väljer du vilken Visual Studio eller Build Tools som ska användas: **Automatisk**, som tar den senaste, en i listan eller en mapp som du väljer. [C++-projekt](cpp-projects.md), och projekt som refererar till ett, behöver den alltid, oavsett vad du valde ovan. Om den valda inte längre finns visas ett meddelande. OpenDevelop tar inte en annan i stället. En ändring gäller direkt, utan omstart.

Tänk på följande med MSBuild:

- F#-projekt behöver F#-kompilatorn, som du lägger till med Visual Studio Installer. Använd annars .NET CLI.
- Om Visual Studio är för gammal för det valda SDK:t tar OpenDevelop det senaste äldre SDK i samma mapp som den Visual Studio kan använda och som är tillräckligt nytt för dina projekt. Om inget finns, eller om `global.json` låser SDK:t, visas ett meddelande. Det här fallet har inte provats.
- Ett projekt som använder OpenAvalon behöver den OpenAvalon-version som följer med OpenDevelop 6.0.1, eller en senare. Äldre versioner går inte att bygga med MSBuild.
- Ett projekt med resurser på ett andra språk kan stanna med `MSB3086`. Se [Felsökning](troubleshooting.md#al-exe).

## Uppdateringar {#updates}

**Hjälp > Sök efter uppdateringar** letar efter en nyare utgåva. Uppdatera genom att ladda ned den nya versionen och ersätta den gamla. Dina inställningar sparas i en mapp för ditt användarkonto, inte i programmappen.

::: tip Om du har en versionskandidat av 6.0.0
**Sök efter uppdateringar** erbjuder den senaste versionen i RC9 och senare. I RC8 och äldre visas att du har den senaste versionen: ladda själv ned den senaste från [sidan med utgåvor](https://github.com/lextudio/OpenDevelop/releases).
:::

Om du har installerat OpenDevelop på Windows med `OpenDevelop-setup.exe` kör du det igen för att uppdatera. Du kan ta bort OpenDevelop i **Inställningar > Appar** i Windows.

## Utvecklingsmiljöns språk {#language-of-the-ide}

Välj språk för menyerna och fönstren i **Verktyg > Inställningar > Allmänt > UI-språk**. Förutom engelska finns 21 språk: kinesiska (förenklad och traditionell), tjeckiska, nederländska, finska, franska, tyska, ungerska, italienska, japanska, koreanska, norska, polska, portugisiska (Portugal och Brasilien), rumänska, ryska, spanska (Spanien och Mexiko), svenska och turkiska.

Från och med OpenDevelop 6.0.2 kan du också använda språkknappen längst till höger på menyraden, till vänster om **Logga in** eller ditt GitHub-konto. Den visar språken med deras egna namn, med en bock vid det aktuella, och valet gäller direkt. Knappen är avsedd för musen. Med tangentbordet använder du alternativsidan.

Många texter är AI-översättningar som ingen med språket som modersmål har läst än. Berätta vad som är fel i [ärendet för ditt språk](https://github.com/lextudio/OpenDevelop/issues?q=is%3Aissue+label%3Afeature%3Alocalization+%22Translation+feedback%22).

Nästa: [Ditt första projekt](first-project.md).
