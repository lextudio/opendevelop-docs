# Användarhandbok för OpenDevelop

Den här handboken är till för dig som använder OpenDevelop för att skriva program. Den beskriver version 6.0.0 på Windows, macOS och Ubuntu, de [system som stöds](installation.md#supported-systems). Andra Linux-distributioner stöds i mån av möjlighet.

## Börja här {#start-here}

1. [Installera OpenDevelop](installation.md): ladda ned det, starta det och välj en .NET SDK.
2. [Ditt första projekt](first-project.md): skapa, bygg och kör en konsolapp.
3. [Projekt och lösningar](projects.md): öppna en lösning, lägg till filer och referenser och välj startprojektet.

Sidorna nedan är grupperade efter vad du behöver: självstudier lär ut genom att du gör något, instruktionsguider hjälper dig med en uppgift och referenssidor listar fakta att slå upp.

## Självstudier {#tutorials}

- [Ditt första projekt](first-project.md): skapa, bygg och kör en konsolapp.
- [Flera projekt i en lösning](../../manual/several-projects.md): lägg till ett klassbibliotek, referera till det och kör.
- [Genomgångar](walkthroughs.md): korta guider för C#, skrivbords-, webb- och mobilprogram, felsökning, Git, Chatt och tillägg.

## Instruktionsguider {#everyday-work}

### Förbered {#setting-up-the-ide}

- [Installera OpenDevelop](installation.md): ladda ned det, starta det och välj en .NET SDK.
- [OpenDevelop i webbläsaren](../../manual/web.md): använd utvecklingsmiljön i Chrome eller Edge utan att installera den (förhandsversion), och var dina filer finns.
- [Lägg webbversionen på din egen server](../../manual/web-server.md): tillhandahåll den från en egen adress.
- [Teckensnitt, färger och teman](../../manual/appearance.md): utvecklingsmiljöns tema, redigerarens teckensnitt och kodens färger.
- [Fönster, paneler och layouter](../../manual/windows.md): visa och dölj paneler, spara och tillämpa layouter, och var layouter lagras.
- [Tillägg](../../manual/addins.md): installera, uppdatera och ta bort tillägg med Tilläggshanteraren.
- [Extra tillägg (förhandsversion)](../../manual/extra-addins.md): tilläggen i lagringsplatsen opendevelop-addins.
- [IntelliSense för HTML](../../manual/html-intellisense.md): installera språkservern för HTML-filer.
- [Markering och komplettering för Dockerfile](../../manual/dockerfile.md): färglägg Dockerfile-filer och installera deras språkserver.

### Skriv kod {#write-code}

- [Projekt och lösningar](projects.md): öppna en lösning, lägg till filer och referenser och välj startprojektet.
- [Redigera kod](../../manual/editor.md): komplettering, navigering, sökning, omstrukturering och formatering.
- [Bokmärken](../../manual/bookmarks.md): markera rader och hoppa mellan dem.
- [Chatt och AI-kodkomplettering](../../manual/chat.md): arbeta med en kodningsagent som du själv installerar.
- [Översätt .resx-filer](../../manual/translator.md): redigera översättningar och kontrollera dem.
- [Översätt många filer tillsammans](../../manual/translation-projects.md): en lista, med samma termer, för alla filer i en app.
- [Sök](../../manual/search.md): hitta text i filer och läs panelen Sökresultat.
- [NuGet-paket](../../manual/packages.md): lägg till, ta bort och återställ paketen i ett projekt.
- [Textmallar (T4)](../../manual/text-templates.md): kör `.tt`-mallar som skriver kod eller text.
- [Visuella designers](../../manual/designers.md): designvyn för XAML-filer och formulär.
- [F#-projekt](../../manual/fsharp.md): vad som fungerar i F#, filernas ordning, skript, tester och felsökning.
- [Visual Basic och F# med WPF och Windows Forms](../../manual/vb-fsharp-desktop.md): mallar, designern och en begränsning för byggen.
- [C++-projekt](../../manual/cpp-projects.md): vad du ska installera på Windows och vad felmeddelandena betyder.

### Bygg, kör och testa {#build-run-and-test}

- [Bygga](../../manual/building.md): byggkommandon, konfigurationer, fel och paket.
- [Fel och uppgifter](../../manual/problems.md): panelerna Fellista och Uppgiftslista.
- [Felsökning](debugging.md): brytpunkter, stegning, variabler och startprofiler.
- [Enhetstestning](../../manual/unit-testing.md): hitta, kör och felsök tester med panelen Enhetstester.
- [Webbprojekt](../../manual/web-projects.md): skapa och kör ASP.NET Core-projekt: webb-API, Razor Pages, MVC, Blazor, gRPC.
- [Android SDK och emulatorer](../../manual/android.md): Android SDK-hanteraren och Enhetshanteraren.
- [Android-appar](../../manual/android-apps.md): bygg en Android-app och kör den i emulatorn, från kommandoraden och med felsökning.
- [iOS-appar](../../manual/ios-apps.md): bygg en iOS-app och kör den i simulatorn, från kommandoraden och med felsökning.
- [Publicera ett program](../../manual/publishing.md): skapa en diskavbildning, ett paket, en Android-app eller en mapp för en webbserver.
- [Läs en sammansättning utan dess källkod](../../manual/assemblies.md): öppna en .dll eller .exe som ett skrivskyddat projekt med C#-filer.
- [Använd OpenDevelop som ersättning för ILSpy](../../manual/ilspy.md): sökning, Analysera, metadata, IL, jämförelse och PDB-filer.

### Andra verktyg {#other-tools}

- [Git](../../manual/git.md): se ändrade filer och rader, committa, jämför och läs historiken.
- [GitHub](../../manual/github.md): logga in samt klona och öppna en lagringsplats.
- [Terminalen](../../manual/terminal.md): en kommandorad i utvecklingsmiljön.
- [C# Interactive och F# Interactive](../../manual/interactive.md): kör kod allteftersom du matar in den, utan ett projekt.
- [Google Cloud](../../manual/google-cloud.md): se Cloud Run-tjänster och loggar, och distribuera till Cloud Run med `gcloud` (tillägg i förhandsversion).
- [AWS Lambda](../../manual/aws-lambda.md): se Lambda-funktioner och loggar, och distribuera till Lambda med `dotnet lambda` (tillägg i förhandsversion).
- [Azure Functions](../../manual/azure-functions.md): skapa och kör Azure Functions-projekt lokalt med Core Tools (tillägg i förhandsversion).

### Lös problem {#fix-problems}

- [Problemlösning](troubleshooting.md): vad du gör när ett bygge, designern, testerna eller redigeraren inte fungerar.

## Referens {#reference}

- [Projekttyper och språk](../../manual/templates.md): fönstret Nytt projekt och vilken mall som passar för vad.
- [Kortkommandon](../../manual/shortcuts.md): menyernas kortkommandon på ett ställe.
- [Fönstret Inställningar](../../manual/options.md): vad varje sida i Verktyg > Inställningar är till för, med länkar till sidorna som förklarar dem.
- [Startsidan och menyn Hjälp](start-page.md): öppna nyligen använda lösningar igen, webblänkarna och fönstret Om.

## Förklaringar {#explanation}

- [.NET-körmiljön och .NET SDK](../../manual/dotnet-sdks.md): vilken .NET som kör utvecklingsmiljön och vilken som bygger dina projekt.
- [Varför OpenDevelop frågar om du litar på en mapp](../../manual/workspace-trust.md): vad begränsat läge stoppar, och varför.
- [Hur kod får sina färger](../../manual/coloring.md): grammatiken, språktjänsten och inställningarna för var och en.

## Skriv en sida {#write-a-page}

Om en sida saknas eller är felaktig, se [CONTRIBUTING.md](../../CONTRIBUTING.md).

## Få hjälp {#getting-help}

Frågor, idéer och felrapporter är alla välkomna som [GitHub-ärenden](https://github.com/lextudio/OpenDevelop/issues). Ange vilken version du använder, från **Hjälp > Om**, och vilket operativsystem.

## Skrivsätt {#conventions}

**Bygg > Bygg lösning** betyder: öppna menyn **Bygg** och välj **Bygg lösning**. **Verktyg > Inställningar** öppnar inställningsfönstret; namnen efter det är kategorin och sidan i det fönstret.

Kortkommandon skrivs för Windows och Linux. På macOS fungerar Kommando i stället för Ctrl, så Ctrl+S är också Kommando+S. macOS reserverar vissa kortkommandon för sig själv. Du kan ändra alla kortkommandon i **Verktyg > Inställningar > Allmänt > Tangentbord**.
