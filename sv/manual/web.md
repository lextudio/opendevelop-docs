---
description: Använd den kostnadsfria utvecklingsmiljön OpenDevelop i Chrome eller Edge utan att installera den. Vad som fungerar, vad som inte gör det, var webbläsaren förvarar dina filer och hur du undviker att förlora dem.
---

# OpenDevelop i webbläsaren

Webbversionen är utvecklingsmiljön i en webbsida: [ide.opendevelop.net](https://ide.opendevelop.net/). Det finns inget att installera, inte ens .NET. Redigeraren, kompilatorn och dina program körs i webbläsaren, på din dator. [Skapa ett nytt projekt](#make-a-project) när du vill prova en idé. Du kan även [öppna en lagringsplats på GitHub](#open-a-repository) med dess adress.

::: warning Detta är en förhandsversion
Det är ett utvecklingsbygge. Det kan vara nyare än den senaste utgåvan, och det är inte lika stabilt som skrivbordsversionen. Förvara projekt som är viktiga i [en mapp på din dator](#where-your-files-are) eller pusha dem till GitHub. För dagligt arbete, [installera OpenDevelop](installation.md).
:::

## När du ska använda skrivbordsversionen {#desktop-version}

Webbversionen är bra för att när som helst prova en idé i ett nytt projekt, för att titta i en lagringsplats och för små program. [Installera skrivbordsversionen](installation.md) när du vill:

- köra ASP.NET Core-program eller köra enhetstester
- ändra kod medan programmet körs, med Hot Reload
- publicera ett program
- arbeta med kodningsagenter i panelen **Chatt**, eller installera tillägg
- använda en annan Git-server än GitHub

[Den här tabellen](../features/mobile-and-web.md#at-a-glance) jämför alla versioner, och [listan nedan](#what-does-not-work) har detaljerna.

## Öppen källkod, utan dold server {#open-source}

- **Vem som helst kan hämta koden.** OpenDevelop är öppen källkod under MIT-licensen, webbversionen inbegripen: här är [dess källkod](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Launchers/Browser), och här är [den färdiga webbplatsen](https://github.com/lextudio/opendevelop-web). Du kan läsa den, bygga den, ändra den och [lägga den på din egen server](web-server.md). Historiken i webbplatsens lagringsplats anger vilken OpenDevelop-commit varje uppdatering byggdes från.
- **Hela arbetet med ett program, i en enda sida.** Skapa ett projekt eller klona ett, redigera det, designa dess fönster, bygg, kör och felsök det och pusha dina ändringar. [Tabellen nedan](#project-types) anger vad som fungerar för vilket projekt.
- **Allt körs i webbläsarens sandlåda.** Utvecklingsmiljön, kompilatorerna och dina program är WebAssembly i Chrome eller Edge. Vi har inga konton.
- **Servern gör två saker.** Den skickar webbplatsens filer. Och när du använder Git med GitHub skickar den Gits förfrågningar vidare, eftersom GitHub inte svarar sidor från andra webbplatser. Det du klonar eller pushar går då genom den, men den har ingen kod som lagrar det. [Integritetssidan](../privacy.md#opendevelop-in-the-browser) anger vad Cloudflare kan logga. Du kan även läsa [serverns program](https://github.com/lextudio/opendevelop-web/blob/master/server.js).

Du behöver inte ta vårt ord för det. Öppna webbläsarens utvecklarverktyg och titta på fliken **Network**. Förutom själva webbplatsen kontaktar utvecklingsmiljön nuget.org och de paketkällor som du har lagt till, när du söker efter eller återställer paket. Gits förfrågningar går till webbplatsen, på adresser som börjar med `/github/`. Ett program som du kör kan självt kontakta andra servrar. Se [integritetssidan](../privacy.md#opendevelop-in-the-browser).

## Vad du behöver {#what-you-need}

- En aktuell Chrome eller Edge på en dator, med grafikacceleration påslagen. Firefox, Safari och telefoner fungerar inte.
- En skärm på 1440 × 900 eller mer. För designerna är 1920 × 1080 bättre. Dessa är storlekarna efter systemets skalning: en skärm på 2880 × 1800 vid 200 % räknas som 1440 × 900. Sidan startar inte på en skärm vars kortare sida är under 500.
- En bra anslutning för det första besöket: ungefär 90 MB innan fönstret visas, och ungefär 130 MB till när du öppnar det första projektet, för .NET SDK, bygget och C#-tjänsten. Dessa siffror är beräknade utifrån webbplatsens filer. Webbläsaren behåller filerna, så senare besök startar snabbare.

På en mindre skärm kan du göra plats för designern: slå på [dölj automatiskt](windows.md) för paneler som **Utdata** och **Git-ändringar**, eller stäng dem.

Om webbläsaren eller skärmen inte kan köra OpenDevelop säger sidan vad som saknas innan den stora nedladdningen börjar, och länkar till skrivbordsversionen.

## Prova en idé i ett nytt projekt {#make-a-project}

När du vill prova något skapar du ett nytt projekt. Det kräver ingen inloggning, ingen installation och ingen mapp på din dator. Välj den mall som passar:

| För att prova | Mall |
|---|---|
| En bit kod, en algoritm eller ett NuGet-paket | **Console App** |
| Ett fönster med XAML | **OpenAvalon WPF Application** |
| Ett formulär med kontroller | **OpenAvalon Windows Forms App** |
| Kod som flera program delar | **Class Library** |

Var och en finns för C#, Visual Basic och F#. [Den här tabellen](#project-types) anger vad som fungerar för vilken.

För ett konsolprogram är stegen dessa. De skiljer sig från [stegen i skrivbordsversionen](first-project.md).

1. Välj **Arkiv > Nytt > Lösning**, markera **Console App** och välj **Nästa**. Om listan är kort har den bara de mallar som du har använt tidigare: välj **Alla projekttyper**.
2. Ange namnet `HelloWorld`. Behåll platsen `/home/OpenDevelop Projects`, som ligger i webbläsaren, eller ange en mapp på din dator under `/folders`: se [nedan](#open-a-folder-of-your-computer).
3. Låt **Skapa katalog för lösningen** vara markerat och välj **Skapa**. Ett projekt som ligger direkt i `/home` eller `/folders` byggs inte.
4. Med det första projektet laddar sidan ned .NET SDK och säger **Loading the .NET SDK…**. Vänta tills projektet finns i panelen **Projekt**. Då öppnas dess huvudkällfil.
5. Tryck på Ctrl+F5. Programmet byggs och körs i panelen **Terminal**, eftersom det inte finns något konsolfönster.
6. Tryck på F5 för att felsöka det. Felsökaren är en som är gjord för webbläsaren, och den [kan mindre](#what-does-not-work) än den i skrivbordsversionen.

Chrome och Edge behåller vissa kortkommandon för sig själva, till exempel Ctrl+N, Ctrl+T och Ctrl+W. Använd menyerna för de kommandona.

Ett WPF- eller Windows Forms-projekt startar på samma sätt. Dess fönster eller formulär öppnas i designern, utom ett formulär i F#, och [programmet körs i en egen flik](#run-a-wpf-program).

För att prova ett paket väljer du **Projekt > Hantera paket...**. För att behålla projektet [kopierar du det till din disk eller pushar det](#where-your-files-are).

### Om du lär dig C# {#learn-csharp}

Du kan skriva och köra ditt första program utan att förbereda en dator för det. Du behöver inget Visual Studio, inget Visual Studio Code, inget .NET SDK och inget konto: öppna sidan, skapa en **Console App** och tryck på Ctrl+F5. Komplettering, felmarkeringar och en felsökare med brytpunkter finns från början. Detta hjälper även på en dator där du kanske inte får installera program, om den har Chrome eller Edge.

Visual Studio Code har också en webbversion, men den är gjord för att läsa och redigera. Dess [dokumentation](https://code.visualstudio.com/docs/setup/vscode-web) säger att terminalen och felsökaren inte är tillgängliga där, och rekommenderar skrivbordsprogrammet, GitHub Codespaces eller en tunnel till en annan dator för att köra kod. OpenDevelop bygger, kör och felsöker ditt program i själva sidan, utan någon dator bakom.

Innan du börjar bör du veta detta: det första besöket innebär [en stor nedladdning](#what-you-need), och dina program finns bara i den här webbläsaren tills du [sparar dem någon annanstans](#where-your-files-are).

## Prova ett exempel {#try-a-sample}

1. Välj **Arkiv > Öppna > Projekt/lösning**. Fönstret startar i mappen `samples`.
2. Öppna `Menu` och markera `Menu.csproj`. OpenDevelop frågar om du litar på mappen; välj **Lita på mappen**.
3. Tryck på Ctrl+F5. Programmet byggs och körs i panelen **Terminal**, där det frågar efter ditt namn.
4. För att felsöka det anger du en brytpunkt i `Program.cs` och trycker på F5. Se [Felsökning](debugging.md).

De andra exemplen är `FSharp`, `VisualBasic` och `Mouse`.

## Öppna en lagringsplats på GitHub {#open-a-repository}

### Från utvecklingsmiljön {#from-the-ide}

1. Välj **Arkiv > Öppna GitHub-lagringsplats**, eller knappen på startsidan.
2. [Logga in](#github-sign-in). Fönstret listar sedan dina lagringsplatser.
3. Markera en, eller ange `owner/name` eller en adress på github.com i **Lagringsplats**. Du kan välja en annan gren.
4. Välj **Klona**. OpenDevelop klonar lagringsplatsen med dess undermoduler och öppnar den.

### Med en adress {#by-an-address}

Skriv lagringsplatsens ägare och namn efter `https://ide.opendevelop.net/open/`:

```text
https://ide.opendevelop.net/open/<owner>/<repository>
https://ide.opendevelop.net/open/<owner>/<repository>/tree/<branch>
```

1. Öppna adressen i Chrome eller Edge. Medan utvecklingsmiljön läses in ber sidan dig logga in hos GitHub. Välj **Logga in** och tillåt appen **OpenDevelop Web** i fönstret som öppnas. Se [Logga in hos GitHub](#github-sign-in).
2. Lagringsplatsen klonas med dess undermoduler, och sidan visar förloppet. **Avbryt** stoppar det.
3. OpenDevelop frågar om du litar på mappen. Sedan öppnar det lösningen. Om det inte finns någon öppnar det ett projekt eller README-filen.

Klonen finns i `/home/repos/<owner>/<repository>`, i webbläsaren. Om du öppnar samma adress igen öppnar OpenDevelop den klonen med dina ändringar och laddar inte ned den igen. För att hämta nya commits använder du `git pull`.

### Länka till din egen lagringsplats {#link-to-your-repository}

Med en sådan adress i din README kan andra öppna ditt projekt utan att installera något. Kopiera den här raden och sätt in ägaren och namnet på din lagringsplats:

```markdown
[Open in OpenDevelop](https://ide.opendevelop.net/open/<owner>/<repository>)
```

- Besökare behöver Chrome eller Edge på en dator och måste logga in hos GitHub, även för en publik lagringsplats. Säg det bredvid länken.
- Öppna länken själv först och bygg projektet där. [Inte alla projekt fungerar](#project-types).

## Använd Git {#git}

[Git-ändringar och Git Workbench](git.md) fungerar som i skrivbordsversionen: stagea, committa, jämför filer och titta på historiken där. Du kan även skriva `git`-kommandon i panelen **Terminal**. Det är [själva Git](https://github.com/lextudio/web-git), version 2.98, i sidan. Före din första commit talar du om för Git vem du är, och använder det namn och den adress som commit ska visa:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

Sedan, i lagringsplatsens mapp:

```bash
git status
git add .
git commit -m "Describe the change"
git push
```

Grenar, `merge`, `rebase`, `stash`, `tag`, `submodule` och kloningar med `--depth` fungerar också. Det som behöver ett annat program gör inte det: hooks, SSH, Git LFS, en pager och en editor. Ange därför commit-meddelandet med `-m`.

När både du och någon annan har gjort commits frågar `git pull` hur de ska sammanfogas. Använd `git pull --rebase` eller `git pull --no-rebase`.

För att använda Git i ett nytt projekt skriver du `git init` i dess mapp. Nya projekt har ingen `.gitignore`, så skapa en med raderna `bin/`, `obj/` och `.od/` före det första `git add .`.

- Endast lagringsplatser på github.com fungerar, via HTTPS. En SSH-adress till GitHub används som en för HTTPS.
- Det finns inget Git i [en mapp på din dator](#open-a-folder-of-your-computer), eftersom dess `.git` hålls utanför sidan. Använd datorns Git där.
- Hela lagringsplatsen måste rymmas i webbläsarens minne, och en push kan vara högst ungefär 100 MB.
- En lagringsplats som går att öppna går kanske ändå inte att bygga. Med ett Uno Platform-projekt tog minnet slut vid återställningen av paketen.

### Logga in hos GitHub {#github-sign-in}

Allt som går till GitHub kräver inloggning: kloning, även av en publik lagringsplats, `git pull` och `git push`. Sidan ber om den när den behövs, och du loggar in på GitHubs egen sida. Du kan även logga in själv: välj **Logga in** längst till höger på menyraden. En tabell visar vad som fungerar utan inloggning och med en. Efteråt finns din bild och ditt namn där, med en meny för att hantera åtkomsten och logga ut.

**OpenDevelop Web** är en GitHub App, och webbplatsen har inget konto och inget lösenord. Inloggningen finns bara i sidans minne. Den upphör när du stänger eller läser in sidan igen, och efter högst åtta timmar.

| För att göra detta | Behöver du |
|---|---|
| Klona en publik lagringsplats | Inloggningen |
| Klona en privat lagringsplats | Inloggningen, och appen installerad för den lagringsplatsen |
| Pusha | Inloggningen, appen installerad för den lagringsplatsen och rätt att skriva till den |

När appen inte är installerad för en lagringsplats väljer du **Hantera åtkomst till lagringsplatser** i menyn under ditt namn. Felmeddelandet från `git` har också adressen. GitHub låter dig välja vilka lagringsplatser appen får använda. För att ändra någon annans lagringsplats skapar du först en fork av den på GitHub och öppnar din fork.

Du behöver ingen inloggning för nya projekt, för mappar på din dator, för commits eller för att redigera, bygga, köra och felsöka.

Utvecklarna testade **Logga in** och **Öppna GitHub-lagringsplats** med ett program som står i stället för GitHub, ännu inte med GitHub självt.

## Vilka projekt som fungerar {#project-types}

**Arkiv > Nytt > Lösning** erbjuder alla typer i den här tabellen utom de två sista. Ett nytt konsolprogram eller bibliotek är för .NET 11, och ett nytt WPF-program för .NET 10 om du inte väljer ett annat **Framework**. Båda slagen går att köra.

| Projekt | Redigera | Bygga | Designa | Köra | Felsöka |
|---|---|---|---|---|---|
| **Console App** i C#, Visual Basic eller F# | Ja | Ja | | Ja, i panelen **Terminal** | Ja |
| **Class Library** i C#, Visual Basic eller F# | Ja | Ja | | Från ett program som använder det | Från ett konsolprogram som använder det |
| **OpenAvalon WPF Application** i C# eller Visual Basic | Ja | Ja | Ja | Ja, i [en egen flik](#run-a-wpf-program) | [Ja](#debug-a-wpf-program) |
| **OpenAvalon WPF Application** i F# | Ja | Ja | Inte provat | Ja, i [en egen flik](#run-a-wpf-program) | [Ja](#debug-a-wpf-program) |
| **OpenAvalon Windows Forms App** i C# eller Visual Basic | Ja | Ja | [Ja](#design-a-form) | Ja, i [en egen flik](#run-a-wpf-program) | [Ja](#debug-a-wpf-program) |
| **OpenAvalon Windows Forms App** i F# | Ja | Ja | Nej, skriv formuläret i kod | Ja, i [en egen flik](#run-a-wpf-program) | [Ja](#debug-a-wpf-program) |
| Testprojekt (xUnit, NUnit, MSTest) | Ja | Ja | | Nej | Nej |
| ASP.NET Core och Node.js | Som text | Nej | | Nej | Nej |

Du kan öppna befintliga projekt av de två sista typerna, men använd [skrivbordsversionen](installation.md) för att köra dem.

## Designa ett Windows Forms-formulär {#design-a-form}

Ett nytt Windows Forms-projekt öppnar sitt formulär i [designern](designers.md#windows-forms-programs), med källkoden nedanför. Dra kontroller från panelen **Verktygslåda** till formuläret, ändra dem i panelen **Egenskaper** och dubbelklicka på en knapp för att skriva dess klickhanterare.

- **Bygg ett nytt projekt en gång.** Fram till dess kan en rad under formuläret säga att typen `System.ComponentModel.Container` inte hittades. Bygget tar bort den.
- Kontroller i ditt eget projekt visas också i formuläret efter ett bygge.

## Kör ett WPF- eller Windows Forms-program {#run-a-wpf-program}

Tryck på Ctrl+F5, eller välj **Felsök > Kör utan felsökare**. Programmet öppnas i en ny flik i webbläsaren.

- Om ingen flik öppnas har webbläsaren blockerat den. Klicka på länken **Visa** med programmets namn, som då dyker upp i utvecklingsmiljöns sida.
- Alla programmets fönster finns i den enda fliken. Programmet avslutas när du stänger dess sista fönster eller fliken.
- Filer som programmet har ändrat kommer tillbaka till utvecklingsmiljön när det avslutas på det sättet. Om du stoppar det från utvecklingsmiljön går de ändringarna förlorade.
- En flik i bakgrunden står stilla, så ett program som du inte felsöker väntar medan du tittar på utvecklingsmiljön.
- Sidans egen version av OpenAvalon ritar fönstren, inte den version som ditt projekt anger.
- För Windows Forms är fliken skärmen: varje formulär har en namnlist i den, och du kan flytta, ändra storlek på, maximera och minimera formuläret där, men inte flytta ut det. Dra och släpp fungerar inom programmet, inte från eller till andra fönster.

### Felsök ett WPF- eller Windows Forms-program {#debug-a-wpf-program}

Tryck på F5. Programmet öppnas i ett eget webbläsarfönster, så att du kan placera det bredvid utvecklingsmiljön. Brytpunkter, lokala variabler och stegning fungerar som i ett konsolprogram, och programmets fönster tar inte emot inmatning medan programmet är stoppat. Shift+F5 avslutar programmet och stänger dess fönster.

**Felsök > Bryt** stoppar ett sådant program endast när något händer i dess fönster, till exempel när du klickar på en knapp.

I ett F#-projekt för WPF finns ett fel i XAML-koden bara i byggets utdata. Panelen **Fellista** säger bara att bygget misslyckades.

## Öppna en mapp på din dator {#open-a-folder-of-your-computer}

1. Välj **Arkiv > Öppna > Projekt/lösning** och sedan **Öppna en mapp på den här datorn...**. Du kan även släppa mappen på sidan.
2. Webbläsaren frågar om sidan får se och ändra filerna. Tillåt det.
3. Mappen finns nu i `/folders`, under sitt eget namn. Öppna ditt projekt där.

Det du sparar hamnar på din disk, och det som andra program ändrar där kommer till sidan. Om en fil har ändrats på båda sidor frågar OpenDevelop vilken som ska behållas. Om du tar bort fler än tio filer frågar det innan det tar bort dem på disken.

- `bin`, `obj`, `.git` och `node_modules` utväxlas inte. Det finns alltså [inget Git](#git) i en sådan mapp.
- En mapp kan ha upp till 20 000 filer och 1 GB. Filer på mer än 100 MB utelämnas.
- Vid nästa besök kan webbläsaren be om behörigheten igen.

## Var dina filer finns {#where-your-files-are}

| Filer | Var | När de försvinner |
|---|---|---|
| En mapp på din dator som du har öppnat | På din disk | Som med vilket annat program som helst |
| Allt annat: nya projekt, kloner av lagringsplatser, paket, inställningar | I den här webbläsaren, på den här datorn, för den här adressen | När du tar bort webbläsarens data för `ide.opendevelop.net`, eller stänger ett privat fönster |

**Att rensa webbplatsens data tar bort dina projekt och kloner, med alla commits som du inte har pushat.** Ingenting lagras på någon server hos oss, så ingen kan få tillbaka dem, och en annan webbläsare eller dator visar dem inte. Pusha dina commits med `git push`, eller kopiera projektet till din disk i tid. För att flytta ett projekt från webbläsaren till din disk öppnar du en mapp på din dator och kopierar projektet i panelen **Terminal**, till exempel med `cp -r "/home/OpenDevelop Projects/HelloWorld" /folders/Projects`.

Använd en flik. En andra säger att OpenDevelop är öppet i en annan flik och behåller inte dina ändringar.

## Vad som fungerar {#what-works}

- Redigera C# och Visual Basic med komplettering och felmarkeringar. F# har bara färger.
- Bygg, kör och felsök konsolprogram i C#, Visual Basic och F#, med villkorliga brytpunkter, stegning, anropsstacken, variabler och undantag.
- Designa WPF-fönster i projekt som använder [OpenAvalon](../ui-framework/use-openavalon.md), och [kör och felsök dessa program](#run-a-wpf-program) i C#, Visual Basic och F#. Designern har inte provats med F#-projekt.
- [Designa Windows Forms-formulär](#design-a-form) i C# och Visual Basic, och [kör och felsök programmen](#run-a-wpf-program) i C#, Visual Basic och F#, i projekt som använder OpenAvalon.
- [Klona en lagringsplats på GitHub](#open-a-repository), och [använd Git](#git) i utvecklingsmiljön och i panelen **Terminal**.
- Återställ NuGet-paket från nuget.org. En annan paketkälla fungerar bara om den låter webbsidor läsa den (CORS).
- Titta i sammansättningar med [dekompilatorn](assemblies.md). För att få koden högerklickar du på sammansättningens mapp **Source** och väljer **Ladda ned källkod (.zip)**. Filen har alla C#-filer, men ingen projektfil och inga resurser, så du kan inte bygga den som den är.
- Använd panelen **Terminal** med en liten uppsättning kommandon, däribland `dotnet build` och `dotnet run`. Skriv `help` för att se de andra.

## Vad skrivbordsversionen har och den här saknar {#what-does-not-work}

- **Ditt program:** ASP.NET Core-program körs inte. Ett program kan inte starta andra program eller öppna nätverkssocketar. Det finns inget `dotnet publish`: för att publicera ett program använder du skrivbordsversionen. C#-filer utan projekt körs inte.
- **Felsökare:** ingen Hot Reload, ingen anslutning till processer, inga minnesdumpar, inget **Ange nästa instruktion**, inga lambdauttryck i bevakningar och ingen stegning in i kod utan symboler, till exempel .NET självt.
- **Tester:** panelen **Enhetstester** kör dem inte.
- **Git:** den enda servern är [GitHub](#git), och det finns inga hooks, ingen SSH och inget Git LFS.
- **Verktyg:** inga Chatt, C# och F# Interactive, Android- och iOS-verktyg eller språkservrar för andra språk. Du kan inte installera tillägg.
- **SDK:** sidan har ett .NET 11 SDK. Du kan inte välja något annat.

## Projektfiler som frågar efter systemet {#msbuild}

Ett projekt kan ha villkor för operativsystemet och steg som startar andra program. I webbversionen ser MSBuild detta:

| Uttryck | Värde |
|---|---|
| `$(OS)` | `Unix` |
| `$([MSBuild]::IsOSPlatform('Browser'))` | `True` |
| `$([MSBuild]::IsOSPlatform('Windows'))`, även med `'Linux'` eller `'OSX'` | `False` |
| `$([MSBuild]::IsOsUnixLike())` | `False` |

Katalogavgränsaren är `/`. Förlita dig inte på `$(NETCoreSdkRuntimeIdentifier)` här: dess värde säger ingenting om webbläsaren och kan ändras.

Ett villkor som `'$(OS)' != 'Windows_NT'` är alltså sant, men det finns inget skal och inget systemkommando. En `Exec`-uppgift, eller en annan uppgift som startar ett program som Git eller npm, misslyckas med felet MSB6003, som säger att `sh` inte kunde köras. Med `ContinueOnError="true"` är det en varning, och bygget fortsätter.

För att utelämna ett sådant steg enbart i webbversionen frågar du efter webbläsaren:

```xml
<Target Name="AfterBuildStep" AfterTargets="Build" Condition="!$([MSBuild]::IsOSPlatform('Browser'))">
  <Exec Command="git rev-parse HEAD" />
</Target>
```

På skrivbordet körs steget som förut. Jag kontrollerade värdena ovan, det här villkoret och felet på den publika webbplatsen den 26 december 2026, med .NET SDK 11.0.101, och villkoret även på macOS, där steget körs.

## Kör bara kod som du litar på {#only-run-code-that-you-trust}

Ett program får bara filerna i den öppna lösningen. Men det körs på samma adress som utvecklingsmiljön, och kod i det som använder webbläsarens egna funktioner kan läsa och ändra allt som webbläsaren behåller för den adressen: dina andra projekt där och inställningarna. Titta därför på ett projekt från någon annan innan du kör det, precis som du skulle göra på skrivbordet. Se [Varför OpenDevelop frågar om du litar på en mapp](workspace-trust.md).

## Om det stannar {#if-it-stops}

- När OpenDevelop stannar på grund av ett fel startar sidan om av sig själv. Om det händer två gånger inom tre minuter erbjuder den **Starta igen** och **Starta utan något öppet**.
- Sparade filer behålls. Text som du inte hade sparat kommer också tillbaka, även efter att du har stängt fliken. Text som inte kunde återställas finns i en mapp `/home/unsaved-` med tidpunkten i namnet.
- När det finns en ny version av webbplatsen säger sidan det. **Läs in den nu** behåller dina filer.

## Använd din egen server {#use-your-own-server}

Du kan [lägga webbversionen på din egen server](web-server.md), till exempel för att själv bestämma när den ändras.

## Licenser och integritet {#licenses-and-privacy}

Se [licenserna](https://ide.opendevelop.net/licenses/) för allt som sidan skickar. Git har en egen licens, GPL 2, och även [dess källkod är offentlig](https://github.com/lextudio/web-git). Se även [integritetssidan](../privacy.md#opendevelop-in-the-browser).

## Vad som har provats {#what-was-tried}

Den 23 december 2026 provade jag ett utvecklingsbygge i Chrome på macOS: exemplet, att bygga, köra och brytpunkter i de tre språken, en mapp på datorn, dekompilatorn, en paketuppdatering, sparade filer efter en omläsning och den andra fliken. Den 26 december 2026 provade jag den publika webbplatsen på macOS, i en webbläsare baserad på Chromium som är en del av ett annat program: C#-exemplet med en brytpunkt och stegning, ett nytt konsolprojekt, kommandon i panelen **Terminal** och ett nytt WPF-projekt i C#. Jag ändrade dess fönster i XAML-koden, såg ändringen i designern, körde programmet och felsökte det med en brytpunkt i klickhanteraren för en knapp. Filerna fanns kvar efter en omläsning. Den webbläsaren kan inte öppna mappar på datorn och öppnade inte programmets flik av sig själv, så jag provade inte dessa två på den publika webbplatsen.

Utvecklarna körde och felsökte även ett WPF-program i C# på den publika webbplatsen, i Ardia, en annan webbläsare baserad på Chromium. I F# körde och felsökte de ett sådant program på den färdiga webbplatsen innan den publicerades. De felsökte inget WPF-program i Visual Basic. Resten av den här sidan kommer från webbversionens källkod och från dess utvecklare, vars automatiska tester även täcker WPF-designern och körning av ett WPF-program. Edge, Windows och Linux har inte provats. Den 27 december 2026 provade jag nästa version på den publika webbplatsen i samma webbläsare: en publik lagringsplats öppnad med sin adress, `git status`, `git log` och `git pull`, som då inte krävde inloggning, `dotnet build` och `dotnet run`, och ett nytt Windows Forms-projekt i C#, som byggdes och visade sitt formulär. Senare samma dag slogs inloggningen hos GitHub på, och jag såg sidan be om den. Jag loggade inte in.

På kvällen samma dag provade jag versionen med Windows Forms-designern och med själva Git på den publika webbplatsen: ett nytt Windows Forms-projekt i C# och ett i Visual Basic, med en knapp dragen från panelen **Verktygslåda**, och i Visual Basic dess klickhanterare. I en ny lagringsplats i webbläsaren provade jag commits, en tagg, `git stash` och `git rebase` i panelen **Terminal**, en commit i **Git-ändringar** och **Git Workbench**. Jag har inte provat `git push`, undermoduler, bilder i ett formulär, kontroller från projektet i ett formulär, felsökning av ett Windows Forms-program, nedladdningen av dekompilerad kod eller en fullständig inloggning: de delarna bygger på källkoden och utvecklarnas tester. De har provat inloggningen och push endast med ett simulerat GitHub.

Skärmstorlekarna kommer från ett test som utvecklarna gjorde den 28 december 2026: ett nytt WPF-projekt med alla paneler öppna, på den publika webbplatsen i Ardia. Windows Forms-designern och en ensam C#-fil testades inte i olika storlekar.
