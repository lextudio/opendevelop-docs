# Projecttypen en talen

**Bestand > Nieuw > Oplossing** opent het venster New Project. De sjablonen komen van de .NET SDK die is geselecteerd in **Extra > Opties > Algemeen > .NET SDK**, dus de lijst is die welke `dotnet new list` voor die SDK toont. Sjablonen die u met `dotnet new install` toevoegt, verschijnen ook.

Het venster heeft twee stappen: eerst kiest u een sjabloon, daarna geeft u het project een naam en stelt u het in. Deze pagina beschrijft het venster van OpenDevelop 6.0 op macOS. Oudere versies hadden één pagina.

## Stap 1: een sjabloon kiezen {#step-1-choose-a-template}

![De eerste stap van het venster New Project, met het zoeken beperkt tot Console App](../../manual/images/new-project.png)

Elk sjabloon wordt vermeld met het pictogram, de beschrijving en een regel met de talen en tags, zoals `C# · F# · VB · Common · Console`. De regel onder de lijst vermeldt hoeveel sjablonen worden getoond.

- **Zoekvak.** Typ een deel van een naam, een korte naam, een beschrijving of een tag, zoals `console` of `blazor`. Het vak toont de sneltoets Ctrl+E, die ik niet heb uitgeprobeerd. Met `console` stond er "1 of 238 template(s) match." Wanneer de IDE in een andere taal draait, hebben de sjablonen van de SDK namen in die taal als de SDK die heeft. Het vak vindt dan de Engelse naam niet, maar wel de korte naam, zoals `console`, `classlib`, `xunit` of `webapi`.
- **Linkerkant.** **Projecttype** beperkt de lijst tot één groep: **Console**, **Bureaublad**, **Web**, **Mobiel**, **Bibliotheek**, **Test**, **Cloud en services**, **AI** of **Overig**. **Platform** beperkt de lijst tot de sjablonen voor **Windows**, **macOS**, **Linux**, **Android**, **iOS**, **Mac Catalyst**, **Browser** of **Tizen**. **Alle projecttypen** toont alles; op de build die voor deze pagina is gebruikt, waren dat 55 vermeldingen. Nadat u een project hebt gemaakt, toont een vermelding **Recent** bovenaan de sjablonen die u hebt gebruikt. Het venster onthoudt ook de groep die u het laatst koos.
- **Taalvak.** Het vak naast het zoekveld filtert op taal. Het begint bij **Alle talen**. Ik kon niet controleren welke keuzes het biedt, omdat het testhulpprogramma de geopende lijst niet kan lezen.

Selecteer een sjabloon en kies **Volgende**.

## Stap 2: het project instellen {#step-2-set-up-the-project}

![De tweede stap van het venster New Project voor Console App](../../manual/images/new-project-configure.png)

De titel noemt het sjabloon en de taal ervan, bijvoorbeeld "Configure your new project: Console App (C#)".

1. Voer de **Projectnaam** in en controleer de **Locatie**, vooral de eerste keer. De **Naam van oplossing** volgt de projectnaam, tenzij u die wijzigt. De regel onderaan, **Maken in**, toont de map die wordt gemaakt.
2. Laat **Map voor oplossing maken** geselecteerd om het oplossingsbestand in een eigen map te zetten.
3. **Taal** toont de taal van het sjabloon, met de .NET-versie, zoals `C# (.NET 10)`.
4. Stel zo nodig de **Sjabloonopties** in. Dat zijn de opties van het sjabloon zelf. Console App biedt bijvoorbeeld **Framework**, **Target framework override**, **Language version**, **Skip restore**, **Do not use top-level statements** en **Enable native AOT publish**. **Aanvullende sjabloonopties (geavanceerd)** neemt andere opties zoals u ze na `dotnet new` zou typen.
5. Kies **Maken**. Met een lege projectnaam is de knop uitgeschakeld. **Vorige** gaat terug naar de eerste stap.

Toen ik **Maken** koos, schreef OpenDevelop `HelloWorld.slnx` en de projectmap. Voordat het de oplossing opende, vroeg het of ik de map vertrouw; zie [Uw eerste project](first-project.md#open-a-project-you-already-have).

## Projecten die niet van .NET zijn {#folder-projects}

Vanaf 6.0.1 kan Nieuw project ook een project maken dat een oplossing niet kan bevatten, zoals een Lazarus-project. OpenDevelop heeft zelf zo'n sjabloon niet; het komt uit een extensie, of u hebt het toegevoegd met `dotnet new install`.

Bij zo'n sjabloon schrijft OpenDevelop geen oplossing en verbergt het de velden van de oplossing. Het nieuwe project wordt als map geopend, net als bij [Een map openen](projects.md#open-a-folder). Laat **Map voor project maken** aangevinkt om het project in een map met de projectnaam te zetten; zonder vinkje komen de bestanden rechtstreeks op de locatie. Deze sjablonen worden niet vermeld wanneer u een project aan een geopende oplossing toevoegt.

Schrijft u zelf zo'n sjabloon, geef het dan de tag `"opens": "folder"` in de `template.json`.

## Welk sjabloon voor welke taak {#which-template-for-which-job}

| U wilt | Zoek naar |
|---|---|
| Een programma voor de opdrachtregel | **Console App** |
| Een bibliotheek om code te delen | **Class Library** |
| Een Windows-bureaubladapp | **WPF Application** of **Windows Forms App**; zie [UI-frameworks](../ui-framework/README.md) |
| Een WPF-app voor Windows, macOS en Linux | **WPF Application (OpenAvalon)**. Op macOS uitgeprobeerd: hij bouwt, start met F5 en wordt in de designer geopend |
| Een website of -service | **ASP.NET Core**-sjablonen, **Blazor Web App**, **Web API**, **Worker Service** |
| Tests | **xUnit**-, **MSTest**- of **NUnit**-testprojecten; zie [Unittests](unit-testing.md) |
| Een telefoon- of platformonafhankelijke app | **.NET MAUI**, **Avalonia**, **Uno Platform** |

Vanaf 6.0.1 staan op macOS en Linux de sjablonen voor WPF en Windows Forms van Microsoft onderaan in de lijst, zijn ze gemarkeerd met **Alleen Windows** en noemen ze het OpenAvalon-sjabloon dat overal werkt. Wanneer u daar zo'n project maakt, vraagt OpenDevelop of `EnableWindowsTargeting` moet worden toegevoegd, wat het project nodig heeft om buiten Windows te bouwen. **Annuleren** gaat terug naar het venster.

De designers voor WPF en Windows Forms worden beschreven in [Visuele designers](designers.md).
