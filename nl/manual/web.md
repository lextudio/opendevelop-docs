---
description: Gebruik de gratis OpenDevelop-IDE in Chrome of Edge zonder haar te installeren. Wat werkt, wat niet, waar de browser uw bestanden bewaart en hoe u ze niet kwijtraakt.
---

# OpenDevelop in de browser

De webversie is de IDE in een webpagina: [ide.opendevelop.net](https://ide.opendevelop.net/). Er is niets te installeren, zelfs geen .NET. De editor, de compiler en uw programma’s draaien in de browser, op uw computer. [Maak een nieuw project](#make-a-project) wanneer u een idee wilt uitproberen. U kunt ook [een opslagplaats van GitHub openen](#open-a-repository) met het adres ervan.

::: warning Dit is een preview
Het is een ontwikkelbuild. Ze kan nieuwer zijn dan de laatste release en is niet zo stabiel als de bureaubladversie. Bewaar projecten die ertoe doen in [een map van uw computer](#where-your-files-are) of push ze naar GitHub. Voor het dagelijkse werk [installeert u OpenDevelop](installation.md).
:::

## Wanneer u de bureaubladversie gebruikt {#desktop-version}

De webversie is goed om op elk moment een idee in een nieuw project uit te proberen, om in een opslagplaats te kijken en voor kleine programma’s. [Installeer de bureaubladversie](installation.md) wanneer u:

- ASP.NET Core-programma’s wilt uitvoeren of unittests wilt uitvoeren
- code wilt wijzigen terwijl het programma draait, met Hot Reload
- een programma wilt publiceren
- met codeeragents in het venster **Chat** wilt werken of invoegtoepassingen wilt installeren
- een andere Git-server dan GitHub wilt gebruiken

[Deze tabel](../features/mobile-and-web.md#at-a-glance) vergelijkt alle versies, en [de lijst hieronder](#what-does-not-work) heeft de details.

## Open source, zonder verborgen server {#open-source}

- **Iedereen kan de code krijgen.** OpenDevelop is open source onder de MIT-licentie, de webversie inbegrepen: hier is [de broncode](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Launchers/Browser), en hier is [de voltooide site](https://github.com/lextudio/opendevelop-web). U kunt haar lezen, bouwen, wijzigen en [op uw eigen server zetten](web-server.md). De geschiedenis van de opslagplaats van de site noemt de OpenDevelop-commit waaruit elke update is gebouwd.
- **Het hele werk aan een programma, in één pagina.** Maak een project of kloon er een, bewerk het, ontwerp de vensters ervan, bouw, voer uit en debug het, en push uw wijzigingen. [De tabel hieronder](#project-types) vertelt wat voor welk project werkt.
- **Alles draait in de sandbox van de browser.** De IDE, de compilers en uw programma’s zijn WebAssembly in Chrome of Edge. Er is geen account van ons.
- **De server doet twee dingen.** Hij verstuurt de bestanden van de site. En wanneer u Git met GitHub gebruikt, geeft hij de verzoeken van Git door, omdat GitHub geen antwoord geeft aan pagina’s van andere sites. Wat u kloont of pusht, gaat er dan doorheen, maar hij heeft geen code die het opslaat. De [privacypagina](../privacy.md#opendevelop-in-the-browser) vertelt wat Cloudflare mag loggen. U kunt [zijn programma](https://github.com/lextudio/opendevelop-web/blob/master/server.js) ook lezen.

U hoeft ons niet op ons woord te geloven. Open de ontwikkelaarshulpmiddelen van de browser en kijk op het tabblad **Network**. Afgezien van de site zelf neemt de IDE contact op met nuget.org en de pakketbronnen die u hebt toegevoegd, wanneer u pakketten zoekt of herstelt. De verzoeken van Git gaan naar de site, op adressen die met `/github/` beginnen. Een programma dat u uitvoert, kan zelf contact opnemen met andere servers. Zie de [privacypagina](../privacy.md#opendevelop-in-the-browser).

## Wat u nodig hebt {#what-you-need}

- Een actuele Chrome of Edge op een computer, met grafische versnelling ingeschakeld. Firefox, Safari en telefoons werken niet.
- Een scherm van 1440 × 900 of meer. Voor de designers is 1920 × 1080 beter. Dit zijn de maten na de schaling van uw systeem: een scherm van 2880 × 1800 op 200 % telt als 1440 × 900. De pagina start niet op een scherm waarvan de kortste zijde kleiner is dan 500.
- Een goede verbinding voor het eerste bezoek: ongeveer 90 MB voordat het venster verschijnt, en ongeveer 130 MB meer wanneer u het eerste project opent, voor de .NET SDK, de build en de C#-service. Deze getallen zijn berekend uit de bestanden van de site. De browser bewaart de bestanden, dus latere bezoeken starten sneller.

Maak op een kleiner scherm ruimte voor de designer: zet [automatisch verbergen](windows.md) aan voor vensters zoals **Uitvoer** en **Git-wijzigingen**, of sluit ze.

Als de browser of het scherm OpenDevelop niet kan uitvoeren, zegt de pagina wat ontbreekt voordat de grote download begint, en verwijst naar de bureaubladversie.

## Een idee uitproberen in een nieuw project {#make-a-project}

Wanneer u iets wilt uitproberen, maakt u een nieuw project. Daarvoor is geen aanmelding, installatie of map van uw computer nodig. Kies het sjabloon dat past:

| Uit te proberen | Sjabloon |
|---|---|
| Een stukje code, een algoritme of een NuGet-pakket | **Console App** |
| Een venster met XAML | **OpenAvalon WPF Application** |
| Een formulier met besturingselementen | **OpenAvalon Windows Forms App** |
| Code die meerdere programma’s delen | **Class Library** |

Elk is er voor C#, Visual Basic en F#. [Deze tabel](#project-types) vertelt wat voor welke werkt.

Voor een consoleprogramma zijn dit de stappen. Ze verschillen van [die van de bureaubladversie](first-project.md).

1. Kies **Bestand > Nieuw > Oplossing**, selecteer **Console App** en kies **Volgende**. Als de lijst kort is, bevat ze alleen de sjablonen die u eerder hebt gebruikt: kies **Alle projecttypen**.
2. Voer de naam `HelloWorld` in. Houd de locatie `/home/OpenDevelop Projects` aan, die in de browser staat, of voer een map van uw computer onder `/folders` in: zie [hieronder](#open-a-folder-of-your-computer).
3. Laat **Map voor oplossing maken** geselecteerd en kies **Maken**. Een project dat direct in `/home` of `/folders` staat, bouwt niet.
4. Bij het eerste project downloadt de pagina de .NET SDK en zegt **Loading the .NET SDK…**. Wacht totdat het project in het venster **Projecten** staat. Dan wordt het belangrijkste bronbestand geopend.
5. Druk op Ctrl+F5. Het programma wordt gebouwd en draait in het venster **Terminal**, omdat er geen consolevenster is.
6. Druk op F5 om het te debuggen. De debugger is er een die voor de browser is gemaakt, en hij [kan minder](#what-does-not-work) dan die van de bureaubladversie.

Chrome en Edge houden sommige sneltoetsen voor zichzelf, zoals Ctrl+N, Ctrl+T en Ctrl+W. Gebruik de menu’s voor die opdrachten.

Een WPF- of Windows Forms-project start op dezelfde manier. Het venster of formulier ervan wordt in de designer geopend, behalve een formulier in F#, en [het programma draait in een eigen tabblad](#run-a-wpf-program).

Kies **Project > Pakketten beheren...** om een pakket uit te proberen. [Kopieer het naar uw schijf of push het](#where-your-files-are) om het project te bewaren.

### Als u C# leert {#learn-csharp}

U kunt uw eerste programma schrijven en uitvoeren zonder er een computer voor in te richten. U hebt geen Visual Studio, geen Visual Studio Code, geen .NET SDK en geen account nodig: open de pagina, maak een **Console App** en druk op Ctrl+F5. Aanvulling, foutmarkeringen en een debugger met onderbrekingspunten zijn er vanaf het begin. Dit helpt ook op een computer waarop u geen programma’s mag installeren, als die Chrome of Edge heeft.

Visual Studio Code heeft ook een webversie, maar die is gemaakt om te lezen en te bewerken. In de [documentatie](https://code.visualstudio.com/docs/setup/vscode-web) ervan staat dat de terminal en de debugger daar niet beschikbaar zijn, en wordt de bureaubladtoepassing, GitHub Codespaces of een tunnel naar een andere computer aanbevolen om code uit te voeren. OpenDevelop bouwt, voert uit en debugt uw programma in de pagina zelf, zonder computer erachter.

Weet dit voordat u begint: het eerste bezoek is [een grote download](#what-you-need), en uw programma’s staan alleen in deze browser totdat u ze [ergens anders opslaat](#where-your-files-are).

## Een voorbeeld uitproberen {#try-a-sample}

1. Kies **Bestand > Openen > Project/Oplossing**. Het venster begint in de map `samples`.
2. Open `Menu` en selecteer `Menu.csproj`. OpenDevelop vraagt of u de map vertrouwt; kies **Map vertrouwen**.
3. Druk op Ctrl+F5. Het programma wordt gebouwd en draait in het venster **Terminal**, waar het om uw naam vraagt.
4. Stel een onderbrekingspunt in `Program.cs` in en druk op F5 om het te debuggen. Zie [Foutopsporing](debugging.md).

De andere voorbeelden zijn `FSharp`, `VisualBasic` en `Mouse`.

## Een opslagplaats van GitHub openen {#open-a-repository}

### Vanuit de IDE {#from-the-ide}

1. Kies **Bestand > GitHub-opslagplaats openen**, of de knop op de Startpagina.
2. [Meld u aan](#github-sign-in). Het venster toont dan uw opslagplaatsen.
3. Selecteer er een, of voer `owner/name` of een adres van github.com in bij **Opslagplaats**. U kunt een andere vertakking kiezen.
4. Kies **Klonen**. OpenDevelop kloont de opslagplaats met de submodules en opent haar.

### Via een adres {#by-an-address}

Zet de eigenaar en de naam van de opslagplaats achter `https://ide.opendevelop.net/open/`:

```text
https://ide.opendevelop.net/open/<owner>/<repository>
https://ide.opendevelop.net/open/<owner>/<repository>/tree/<branch>
```

1. Open dat adres in Chrome of Edge. Terwijl de IDE laadt, vraagt de pagina u om u bij GitHub aan te melden. Kies **Aanmelden** en sta de app **OpenDevelop Web** toe in het venster dat opent. Zie [Aanmelden bij GitHub](#github-sign-in).
2. De opslagplaats wordt met de submodules gekloond, en de pagina toont de voortgang. **Annuleren** stopt dit.
3. OpenDevelop vraagt of u de map vertrouwt. Daarna opent het de oplossing. Als er geen is, opent het een project of de README.

De kloon staat in `/home/repos/<owner>/<repository>`, in de browser. Als u hetzelfde adres opnieuw opent, opent OpenDevelop die kloon met uw wijzigingen en downloadt het haar niet opnieuw. Gebruik `git pull` om nieuwe commits op te halen.

### Koppelen naar uw eigen opslagplaats {#link-to-your-repository}

Met zo’n adres in uw README kunnen anderen uw project openen zonder iets te installeren. Kopieer deze regel en zet de eigenaar en de naam van uw opslagplaats erin:

```markdown
[Open in OpenDevelop](https://ide.opendevelop.net/open/<owner>/<repository>)
```

- Bezoekers hebben Chrome of Edge op een computer nodig en moeten zich bij GitHub aanmelden, ook voor een openbare opslagplaats. Vermeld dat naast de koppeling.
- Open de koppeling eerst zelf en bouw het project daar. [Niet elk project werkt](#project-types).

## Git gebruiken {#git}

[Git-wijzigingen en Git Workbench](git.md) werken zoals in de bureaubladversie: daar kunt u stagen, committen, bestanden vergelijken en de geschiedenis bekijken. U kunt ook `git`-opdrachten typen in het venster **Terminal**. Het is [Git zelf](https://github.com/lextudio/web-git), versie 2.98, in de pagina. Vertel Git vóór uw eerste commit wie u bent en gebruik de naam en het adres die de commits moeten tonen:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

Daarna, in de map van de opslagplaats:

```bash
git status
git add .
git commit -m "Describe the change"
git push
```

Vertakkingen, `merge`, `rebase`, `stash`, `tag`, `submodule` en klonen met `--depth` werken ook. Wat een ander programma nodig heeft, werkt niet: hooks, SSH, Git LFS, een pager en een editor. Geef dus het bericht van een commit met `-m` mee.

Als u en iemand anders beide commits hebben gemaakt, vraagt `git pull` hoe ze moeten worden samengevoegd. Gebruik `git pull --rebase` of `git pull --no-rebase`.

Typ `git init` in de map van een nieuw project om Git daarin te gebruiken. Nieuwe projecten hebben geen `.gitignore`, dus maak er een met de regels `bin/`, `obj/` en `.od/` vóór de eerste `git add .`.

- Alleen opslagplaatsen van github.com werken, via HTTPS. Een SSH-adres van GitHub wordt als een adres voor HTTPS gebruikt.
- Er is geen Git in [een map van uw computer](#open-a-folder-of-your-computer), omdat de `.git` ervan buiten de pagina blijft. Gebruik daar de Git van uw computer.
- De hele opslagplaats moet in het geheugen van de browser passen, en één push kan hoogstens ongeveer 100 MB hebben.
- Een opslagplaats die wordt geopend, bouwt mogelijk toch niet. Bij een Uno Platform-project had het herstellen van de pakketten niet genoeg geheugen.

### Aanmelden bij GitHub {#github-sign-in}

Alles wat naar GitHub gaat, heeft een aanmelding nodig: klonen, ook van een openbare opslagplaats, `git pull` en `git push`. De pagina vraagt erom wanneer het nodig is, en u meldt zich aan op de eigen pagina van GitHub. U kunt zich ook zelf aanmelden: kies **Aanmelden** aan het rechteruiteinde van de menurij. Een tabel toont wat zonder en met aanmelding werkt. Daarna staan daar uw foto en naam, met een menu om de toegang te beheren en af te melden.

**OpenDevelop Web** is een GitHub App, en de site bewaart geen account en geen wachtwoord. De aanmelding bestaat alleen in het geheugen van de pagina. Ze eindigt wanneer u de pagina sluit of herlaadt, en na hoogstens acht uur.

| Om dit te doen | Hebt u nodig |
|---|---|
| Een openbare opslagplaats klonen | De aanmelding |
| Een privéopslagplaats klonen | De aanmelding, en de app geïnstalleerd voor die opslagplaats |
| Pushen | De aanmelding, de app geïnstalleerd voor die opslagplaats en het recht om ernaar te schrijven |

Als de app niet voor een opslagplaats is geïnstalleerd, kiest u **Toegang tot opslagplaatsen beheren...** in het menu onder uw naam. Het foutbericht van `git` bevat het adres ook. GitHub laat u kiezen welke opslagplaatsen de app mag gebruiken. Fork de opslagplaats van iemand anders eerst bij GitHub en open uw fork om haar te wijzigen.

U hoeft zich niet aan te melden voor nieuwe projecten, voor mappen van uw computer, voor commits of om te bewerken, bouwen, uitvoeren en debuggen.

De ontwikkelaars hebben **Aanmelden** en **GitHub-opslagplaats openen** getest met een programma dat GitHub vervangt, nog niet met GitHub zelf.

## Welke projecten werken {#project-types}

**Bestand > Nieuw > Oplossing** biedt alle typen van deze tabel behalve de laatste twee. Een nieuw consoleprogramma of een nieuwe bibliotheek is voor .NET 11, en een nieuw WPF-programma voor .NET 10, tenzij u een ander **Framework** kiest. Beide soorten draaien.

| Project | Bewerken | Bouwen | Ontwerpen | Uitvoeren | Debuggen |
|---|---|---|---|---|---|
| **Console App** in C#, Visual Basic of F# | Ja | Ja | | Ja, in het venster **Terminal** | Ja |
| **Class Library** in C#, Visual Basic of F# | Ja | Ja | | Vanuit een programma dat haar gebruikt | Vanuit een consoleprogramma dat haar gebruikt |
| **OpenAvalon WPF Application** in C# of Visual Basic | Ja | Ja | Ja | Ja, in [een eigen tabblad](#run-a-wpf-program) | [Ja](#debug-a-wpf-program) |
| **OpenAvalon WPF Application** in F# | Ja | Ja | Niet uitgeprobeerd | Ja, in [een eigen tabblad](#run-a-wpf-program) | [Ja](#debug-a-wpf-program) |
| **OpenAvalon Windows Forms App** in C# of Visual Basic | Ja | Ja | [Ja](#design-a-form) | Ja, in [een eigen tabblad](#run-a-wpf-program) | [Ja](#debug-a-wpf-program) |
| **OpenAvalon Windows Forms App** in F# | Ja | Ja | Nee, schrijf het formulier in code | Ja, in [een eigen tabblad](#run-a-wpf-program) | [Ja](#debug-a-wpf-program) |
| Testprojecten (xUnit, NUnit, MSTest) | Ja | Ja | | Nee | Nee |
| ASP.NET Core en Node.js | Als tekst | Nee | | Nee | Nee |

U kunt bestaande projecten van de laatste twee typen openen, maar gebruik de [bureaubladversie](installation.md) om ze uit te voeren.

## Een Windows Forms-formulier ontwerpen {#design-a-form}

Een nieuw Windows Forms-project opent het formulier in de [designer](designers.md#windows-forms-programs), met de broncode eronder. Sleep besturingselementen uit het venster **Werkset** op het formulier, wijzig ze in het venster **Eigenschappen** en dubbelklik op een knop om de klikhandler ervan te schrijven.

- **Bouw een nieuw project één keer.** Tot die tijd kan een regel onder het formulier zeggen dat het type `System.ComponentModel.Container` niet is gevonden. De build verwijdert die.
- Besturingselementen van uw eigen project verschijnen ook na een build in het formulier.

## Een WPF- of Windows Forms-programma uitvoeren {#run-a-wpf-program}

Druk op Ctrl+F5 of kies **Foutopsporing > Uitvoeren zonder foutopsporing**. Het programma wordt in een nieuw tabblad van de browser geopend.

- Als er geen tabblad wordt geopend, heeft de browser het geblokkeerd. Klik op de koppeling **Show** met de naam van het programma, die dan in de pagina van de IDE verschijnt.
- Alle vensters van het programma staan in dat ene tabblad. Het programma eindigt wanneer u het laatste venster of het tabblad sluit.
- Bestanden die het programma heeft gewijzigd, komen terug naar de IDE wanneer het op die manier eindigt. Als u het vanuit de IDE stopt, gaan die wijzigingen verloren.
- Een tabblad op de achtergrond staat stil, dus een programma dat u niet debugt, wacht terwijl u naar de IDE kijkt.
- De eigen versie van OpenAvalon van de pagina tekent de vensters, niet de versie die uw project noemt.
- Voor Windows Forms is het tabblad het scherm: elk formulier heeft daarin een titelbalk, en u kunt het formulier daar verplaatsen, vergroten of verkleinen, maximaliseren en minimaliseren, maar niet eruit slepen. Slepen en neerzetten werkt binnen het programma, niet van of naar andere vensters.

### Een WPF- of Windows Forms-programma debuggen {#debug-a-wpf-program}

Druk op F5. Het programma wordt in een eigen browservenster geopend, zodat u het naast de IDE kunt zetten. Onderbrekingspunten, lokale variabelen en stappen werken zoals bij een consoleprogramma, en het venster van het programma neemt geen invoer aan terwijl het programma is gestopt. Shift+F5 beëindigt het programma en sluit het venster.

**Foutopsporing > Onderbreken** stopt zo’n programma alleen wanneer er iets in het venster ervan gebeurt, bijvoorbeeld wanneer u op een knop klikt.

In een F#-project voor WPF staat een fout in de XAML alleen in de uitvoer van de build. Het venster **Foutenlijst** zegt alleen dat de build is mislukt.

## Een map van uw computer openen {#open-a-folder-of-your-computer}

1. Kies **Bestand > Openen > Project/Oplossing** en daarna **Open a folder of this computer...**. U kunt de map ook op de pagina neerzetten.
2. De browser vraagt of de pagina de bestanden mag zien en wijzigen. Sta dit toe.
3. De map staat nu in `/folders`, onder haar eigen naam. Open uw project daar.

Wat u opslaat, gaat naar uw schijf, en wat andere programma’s daar wijzigen, komt in de pagina. Als een bestand aan beide kanten is gewijzigd, vraagt OpenDevelop welk te behouden. Als u meer dan tien bestanden verwijdert, vraagt het voordat het ze op de schijf verwijdert.

- `bin`, `obj`, `.git` en `node_modules` worden niet uitgewisseld. Daarom is er [geen Git](#git) in zo’n map.
- Een map kan tot 20.000 bestanden en 1 GB hebben. Bestanden van meer dan 100 MB worden weggelaten.
- Bij het volgende bezoek kan de browser de toestemming opnieuw vragen.

## Waar uw bestanden zijn {#where-your-files-are}

| Bestanden | Waar | Wanneer ze weg zijn |
|---|---|---|
| Een map van uw computer die u hebt geopend | Op uw schijf | Zoals bij elk ander programma |
| Al het andere: nieuwe projecten, klonen van opslagplaatsen, pakketten, instellingen | In deze browser, op deze computer, voor dit adres | Wanneer u de browsergegevens voor `ide.opendevelop.net` verwijdert, of een privévenster sluit |

**Als u de gegevens van de site wist, verwijdert u uw projecten en klonen, met alle commits die u niet hebt gepusht.** Niets wordt op een server van ons bewaard, dus niemand kan ze terughalen, en een andere browser of computer toont ze niet. Push uw commits op tijd met `git push` of kopieer het project op tijd naar uw schijf. Open om een project van de browser naar uw schijf te verplaatsen een map van uw computer en kopieer het project in het venster **Terminal**, bijvoorbeeld met `cp -r "/home/OpenDevelop Projects/HelloWorld" /folders/Projects`.

Gebruik één tabblad. Een tweede zegt dat OpenDevelop in een ander tabblad is geopend en bewaart uw wijzigingen niet.

## Wat werkt {#what-works}

- C# en Visual Basic bewerken met aanvulling en foutmarkeringen. F# heeft alleen kleuren.
- Consoleprogramma’s in C#, Visual Basic en F# bouwen, uitvoeren en debuggen, met voorwaardelijke onderbrekingspunten, stappen, de aanroepstack, variabelen en uitzonderingen.
- WPF-vensters ontwerpen van projecten die [OpenAvalon](../ui-framework/use-openavalon.md) gebruiken, en [deze programma’s uitvoeren en debuggen](#run-a-wpf-program) in C#, Visual Basic en F#. De designer is niet met F#-projecten uitgeprobeerd.
- [Windows Forms-formulieren ontwerpen](#design-a-form) in C# en Visual Basic, en [de programma’s uitvoeren en debuggen](#run-a-wpf-program) in C#, Visual Basic en F#, in projecten die OpenAvalon gebruiken.
- [Een opslagplaats van GitHub klonen](#open-a-repository) en [Git gebruiken](#git) in de IDE en in het venster **Terminal**.
- NuGet-pakketten van nuget.org herstellen. Een andere pakketbron werkt alleen als die webpagina’s toestaat haar te lezen (CORS).
- In assemblies kijken met de [decompiler](assemblies.md). Klik met de rechtermuisknop op de map **Broncode** van de assembly en kies **Broncode downloaden (.zip)** om de code te krijgen. Het bestand bevat alle C#-bestanden, maar geen projectbestand en geen resources, dus u kunt het niet zo bouwen.
- Het venster **Terminal** gebruiken met een kleine verzameling opdrachten, waaronder `dotnet build` en `dotnet run`. Typ `help` om de andere te zien.

## Wat de bureaubladversie heeft en deze niet {#what-does-not-work}

- **Uw programma:** ASP.NET Core-programma’s draaien niet. Een programma kan geen andere starten of netwerksockets openen. Er is geen `dotnet publish`: gebruik de bureaubladversie om een programma te publiceren. C#-bestanden zonder project draaien niet.
- **Debugger:** geen Hot Reload, geen koppelen, geen geheugendumps, geen **Volgende instructie instellen**, geen lambda’s in controles en niet instappen in code zonder symbolen, zoals .NET zelf.
- **Tests:** het venster **Unittests** voert ze niet uit.
- **Git:** de enige server is [GitHub](#git), en er zijn geen hooks, geen SSH en geen Git LFS.
- **Hulpprogramma's:** geen Chat, C# en F# Interactive, Android- en iOS-hulpprogramma’s of taalservers voor andere talen. U kunt geen invoegtoepassingen installeren.
- **SDK:** de pagina heeft één .NET 11 SDK. U kunt geen andere kiezen.

## Projectbestanden die naar het systeem vragen {#msbuild}

Een project kan voorwaarden voor het besturingssysteem hebben en stappen die andere programma’s starten. In de webversie ziet MSBuild dit:

| Expressie | Waarde |
|---|---|
| `$(OS)` | `Unix` |
| `$([MSBuild]::IsOSPlatform('Browser'))` | `True` |
| `$([MSBuild]::IsOSPlatform('Windows'))`, ook met `'Linux'` of `'OSX'` | `False` |
| `$([MSBuild]::IsOsUnixLike())` | `False` |

Het mapscheidingsteken is `/`. Vertrouw hier niet op `$(NETCoreSdkRuntimeIdentifier)`: de waarde ervan zegt niets over de browser en kan veranderen.

Dus een voorwaarde zoals `'$(OS)' != 'Windows_NT'` is waar, maar er is geen shell en geen systeemopdracht. Een `Exec`-taak, of een andere taak die een programma zoals Git of npm start, mislukt met de fout MSB6003, die zegt dat `sh` niet kon worden uitgevoerd. Met `ContinueOnError="true"` is het een waarschuwing en gaat de build verder.

Vraag naar de browser om zo’n stap alleen in de webversie weg te laten:

```xml
<Target Name="AfterBuildStep" AfterTargets="Build" Condition="!$([MSBuild]::IsOSPlatform('Browser'))">
  <Exec Command="git rev-parse HEAD" />
</Target>
```

Op de desktop wordt de stap uitgevoerd zoals voorheen. Ik heb de bovenstaande waarden, deze voorwaarde en de fout op 26 december 2026 op de openbare site gecontroleerd, met de .NET SDK 11.0.101, en de voorwaarde ook op macOS, waar de stap wordt uitgevoerd.

## Voer alleen code uit die u vertrouwt {#only-run-code-that-you-trust}

Een programma krijgt alleen de bestanden van de geopende oplossing. Maar het draait op hetzelfde adres als de IDE, en code erin die de eigen functies van de browser gebruikt, kan alles lezen en wijzigen wat de browser voor dat adres bewaart: uw andere projecten daar en de instellingen. Kijk dus naar een project van iemand anders voordat u het uitvoert, zoals u op de desktop zou doen. Zie [Waarom OpenDevelop vraagt of u een map vertrouwt](workspace-trust.md).

## Als het stopt {#if-it-stops}

- Wanneer OpenDevelop door een fout stopt, start de pagina vanzelf opnieuw. Als dat twee keer binnen drie minuten gebeurt, biedt het **Start again** en **Start with nothing open** aan.
- Opgeslagen bestanden blijven behouden. Tekst die u niet had opgeslagen, komt ook terug, ook nadat u het tabblad had gesloten. Tekst die niet kon worden teruggehaald, staat in een map `/home/unsaved-` met de tijd in de naam.
- Als er een nieuwe versie van de site is, zegt de pagina dat. **Load it now** behoudt uw bestanden.

## Uw eigen server gebruiken {#use-your-own-server}

U kunt [de webversie op uw eigen server zetten](web-server.md), bijvoorbeeld om zelf te beslissen wanneer ze verandert.

## Licenties en privacy {#licenses-and-privacy}

Zie de [licenties](https://ide.opendevelop.net/licenses/) van alles wat de pagina verstuurt. Git heeft een eigen licentie, de GPL 2, en [de broncode ervan is openbaar](https://github.com/lextudio/web-git). Zie ook de [privacypagina](../privacy.md#opendevelop-in-the-browser).

## Wat is uitgeprobeerd {#what-was-tried}

Op 23 december 2026 heb ik een ontwikkelbuild in Chrome op macOS uitgeprobeerd: het voorbeeld, bouwen, uitvoeren en onderbrekingspunten in de drie talen, een map van de computer, de decompiler, een pakketupdate, opgeslagen bestanden na herladen en het tweede tabblad. Op 26 december 2026 heb ik de openbare site op macOS uitgeprobeerd, in een op Chromium gebaseerde browser die deel is van een ander programma: het C#-voorbeeld met een onderbrekingspunt en stappen, een nieuw consoleproject, opdrachten in het venster **Terminal** en een nieuw WPF-project in C#. Ik wijzigde het venster ervan in de XAML, zag de wijziging in de designer, voerde het programma uit en debugde het met een onderbrekingspunt in de klikhandler van een knop. De bestanden waren er na herladen nog. Die browser kan geen mappen van de computer openen en opende het tabblad van het programma niet vanzelf, dus die twee heb ik niet op de openbare site uitgeprobeerd.

De ontwikkelaars hebben ook een C# WPF-programma op de openbare site uitgevoerd en gedebugd, in Ardia, een andere op Chromium gebaseerde browser. In F# hebben ze zo’n programma op de voltooide site uitgevoerd en gedebugd voordat die werd gepubliceerd. Ze hebben geen WPF-programma in Visual Basic gedebugd. De rest van deze pagina komt uit de broncode van de webversie en van de ontwikkelaars ervan, wier automatische tests ook de WPF-designer en het uitvoeren van een WPF-programma omvatten. Edge, Windows en Linux zijn niet uitgeprobeerd. Op 27 december 2026 heb ik de volgende versie op de openbare site in dezelfde browser uitgeprobeerd: een openbare opslagplaats die via het adres werd geopend, `git status`, `git log` en `git pull`, waarvoor toen geen aanmelding nodig was, `dotnet build` en `dotnet run`, en een nieuw Windows Forms-project in C#, dat bouwde en het formulier toonde. Later die dag werd de aanmelding bij GitHub ingeschakeld, en ik zag de pagina erom vragen. Ik heb me niet aangemeld.

In de avond van die dag heb ik de versie met de Windows Forms-designer en met Git zelf op de openbare site uitgeprobeerd: een nieuw Windows Forms-project in C# en een in Visual Basic, met een knop die uit het venster **Werkset** was gesleept, en in Visual Basic de klikhandler ervan. In een nieuwe opslagplaats in de browser heb ik commits, een tag, `git stash` en `git rebase` in het venster **Terminal**, een commit in **Git-wijzigingen** en **Git Workbench** uitgeprobeerd. Ik heb `git push`, submodules, afbeeldingen in een formulier, besturingselementen van het project in een formulier, het debuggen van een Windows Forms-programma, het downloaden van gedecompileerde code en een volledige aanmelding niet uitgeprobeerd: die delen volgen de broncode en de tests van de ontwikkelaars. Zij hebben de aanmelding en de push alleen met een gesimuleerde GitHub uitgeprobeerd.

De schermmaten komen uit een test van de ontwikkelaars op 28 december 2026: een nieuw WPF-project met alle vensters open, op de openbare site in Ardia. De Windows Forms-designer en een los C#-bestand zijn niet op verschillende groottes getest.
