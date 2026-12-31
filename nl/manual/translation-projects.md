# Veel bestanden tegelijk vertalen

Een vertaalproject brengt alle bestanden met teksten in één werkgebied. U ziet elke tekst van een taal in één lijst, met het bestand waarin die staat, en overal worden dezelfde termen gebruikt. OpenDevelop zelf wordt er met een vertaald. Zie [.resx-bestanden vertalen](translator.md) om één bestand te bewerken.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Gebruik een rondleiding om de stappen in de IDE te volgen: [Een programma vertalen](walkthroughs/translate-a-program.md).
<!-- /walkthroughs -->

## OpenDevelop vertalen {#translate-opendevelop}

1. Haal de broncode op: kloon `https://github.com/lextudio/OpenDevelop`.
2. Kies **Bestand > Openen > Project/Oplossing** en open daarin `translations/OpenDevelop.transproj`. U hoeft OpenDevelop niet te bouwen.
3. Een tabblad toont de talen en de bestanden, en hoe ver elk is. Als het niet vanzelf opent, klikt u met de rechtermuisknop op het project in het venster **Projecten** en kiest u **Vertalen**.
4. Kies **Openen** naast uw taal.
5. Controleer uw naam boven de lijst, in het vak met de afbeelding van een persoon. Die komt van uw GitHub-account als u bent aangemeld, of anders van uw Git-instellingen, en u kunt een andere typen. Ze wordt in de vertaalbestanden geschreven bij wat u vertaalt of controleert, dus iedereen kan haar lezen.
6. Selecteer een tekst en lees het origineel en de vertaling in de twee grote vakken onder de lijst. Verbeter de vertaling als ze fout is. Druk dan op Ctrl+Enter of kies **Gecontroleerd, volgende**: dat markeert de tekst als gecontroleerd en gaat naar de volgende. Druk op Ctrl+Shift+Enter of kies **Overslaan** om een tekst aan iemand anders over te laten.
7. Sla op met **Bestand > Alles opslaan**. Dit schrijft het vertaalbestand van uw taal, zoals `translations/xliff/fr.xlf`.
8. Commit dit bestand met Git, en `translations/OpenDevelop.tbx` als u termen hebt gewijzigd, en open een pull request.

De bestanden die OpenDevelop leest, worden bij het bouwen uit de vertaalbestanden gemaakt, dus er is verder niets te wijzigen. De Engelse teksten staan in `StringResources.resx` en in de bestanden `string-resources.json` van de invoegtoepassingen.

U hoeft een taal niet af te maken. Ook een pull request met een paar gecontroleerde teksten helpt. Als u het project opnieuw opent, toont de Vertaler de taal, de filters en de tekst waar u gebleven was.

### Als u Git niet gebruikt {#if-you-do-not-use-git}

*Nog niet uitgeprobeerd: het project openen uit een uitgepakt ZIP-bestand in de IDE. Het op die manier bouwen werkte.*

Git en een pull request zijn de manier die we aanraden: we zien precies wat u hebt gewijzigd, en uw naam staat in de geschiedenis. Als u Git niet gebruikt, kunt u in plaats daarvan het bestand sturen:

1. Download in plaats van stap 1 de [broncode als ZIP-bestand](https://github.com/lextudio/OpenDevelop/archive/refs/heads/master.zip) en pak het uit.
2. Voer stap 2 tot en met 7 uit.
3. Zet het vertaalbestand van uw taal in een ZIP-bestand. GitHub accepteert `.xlf`-bestanden niet zoals ze zijn.
4. Voeg het ZIP-bestand als bijlage toe aan een opmerking in het [issue van uw taal](https://github.com/lextudio/OpenDevelop/issues?q=is%3Aissue+label%3Afeature%3Alocalization+%22Translation+feedback%22), en vermeld op welke dag u de broncode hebt gedownload. Wij voegen uw wijzigingen voor u toe.

Stuur het bestand kort nadat u de broncode hebt gedownload. Hoe langer u wacht, hoe meer teksten intussen zijn gewijzigd.

## Zoeken waaraan u kunt werken {#find-what-to-work-on}

- **Hier beginnen** toont alleen de teksten die gebruikers het meest zien, zoals het hoofdmenu en de Startpagina. Het is een goede eerste ronde.
- **Gecontroleerde verbergen** laat weg wat klaar is. Het werkt samen met de andere filters.
- Het eerste vak toont slechts een deel van de teksten, zoals die zonder vertaling of met een probleem.
- **Niet gecontroleerd** in het eerste vak toont de vertalingen die nog niemand heeft gecontroleerd.
- Het tweede vak toont alleen de teksten van één bestand.
- **Reference language** toont een andere taal naast het origineel.

## Zien of een vertaling past {#see-whether-a-translation-fits}

Een korte tekst kan vaak op meerdere manieren worden vertaald. Onder de lijst ziet u wat helpt bij de keuze:

- **Where it appears** noemt de plaatsen van de tekst in het programma, tot drie.
- Een tekst van een menu wordt in zijn menu getoond, met de vertalingen van de items eromheen. Een toegangstoets die het menu meer dan eens heeft, wordt gemarkeerd. Klik op een item om naar de tekst ervan te gaan.
- Een diagram toont verwante teksten: die met hetzelfde of een vergelijkbaar origineel, met dezelfde term of uit hetzelfde gebied. Wijs een kaart aan om te zien hoe die verwant is, en klik erop om daarheen te gaan. De pijl op de werkbalk gaat terug. De knop **Weergeven als diagram** schakelt tussen het diagram en een lijst.

Een deel dat voor een tekst niets te tonen heeft, is verborgen. De knop **Details van het geselecteerde item** op de werkbalk verbergt alles en toont het weer.

Sommige teksten hebben een toegangstoets, zoals `&Open`, of een tijdelijke aanduiding, zoals `{0}`. Laat de muis op het vak van het origineel of van de vertaling rusten om te lezen wat u ermee moet doen.

## Zien wie een tekst heeft vertaald en wie hem heeft gecontroleerd {#see-who-translated-a-text-and-who-checked-it}

De kolom **Status** toont hoe ver elke tekst is gekomen en dus wat er te doen is:

| Status | Wat te doen |
|---|---|
| **Niet vertaald** | Schrijf de vertaling. |
| **Te controleren** | Vergelijk de vertaling met het origineel en verbeter haar, bijvoorbeeld omdat de originele tekst is gewijzigd. |
| **Na te kijken** | Lees de vertaling en verbeter haar indien nodig. |
| **Deels gecontroleerd** | Hetzelfde. De tekst kwam met een pull request waarvan een persoon slechts een deel heeft gecontroleerd. |
| **Gecontroleerd** | Niets. Als u de vertaling wijzigt, moet ze opnieuw worden gecontroleerd. |

Druk na elk van de eerste vier op Ctrl+Enter. Klik op de kop **Status** om de lijst te sorteren, met de teksten die eerst werk nodig hebben bovenaan.

Laat de muis op een status rusten om deze stappen als een klein diagram te zien. Het markeert de huidige stap en noemt wie de tekst heeft vertaald en wie hem heeft nagekeken, voor zover dat bekend is, en wat er nu moet gebeuren.

**Alle kolommen weergeven** op de werkbalk toont wat het vertaalbestand vastlegt, in aparte kolommen. Twee ervan vertellen u hoe ver u een vertaling kunt vertrouwen:

| Kolom | Wat ze vermeldt |
|---|---|
| **Herkomst** | Wie de vertaling heeft gemaakt: de naam van een persoon of de naam van een AI-hulpmiddel. **Onbekend** betekent dat niets laat zien wie haar heeft gemaakt. Een AI-hulpmiddel waarvan het model niet bekend is, wordt als zodanig genoemd. |
| **Controle** | Of een persoon haar heeft gecontroleerd: **Niet gecontroleerd**, **Deels gecontroleerd** of **Gecontroleerd**, met de naam van de controleur. |

Een vertaling door AI wordt altijd als zodanig genoemd. Ze blijft normaal **Na te kijken** totdat een persoon haar heeft gelezen en gemarkeerd.

De uitzondering: sommige teksten zijn **Gecontroleerd** zonder de naam van een controleur. Ze zijn gelijk aan de vertaling van Microsoft van dezelfde optie, opdracht of eigenschap, en de notitie van de geselecteerde tekst heeft de koppeling ernaar.

Als de originele tekst wijzigt, moet de vertaling ervan opnieuw worden gecontroleerd.

## Werken met de vertaalbestanden {#work-with-the-translation-files}

Vertalers werken aan één bestand per taal, zoals `xliff/fr.xlf` in de map van het project. Het bevat de teksten van alle bestanden van het programma, en ook wat die bestanden niet kunnen bevatten: de herkomst, de controle en notities. Het programma leest het niet. Het leest zijn eigen `.resx`- en `string-resources.json`-bestanden, die uit het vertaalbestand worden geschreven.

In het eigen project van OpenDevelop schrijft de build ze, en alleen de vertaalbestanden staan in de opslagplaats. Als u een Engelse tekst aan OpenDevelop toevoegt, klikt u met de rechtermuisknop op het project in het venster **Projecten**, kiest u **Vertaalbestanden bijwerken** en commit u de gewijzigde `.xlf`-bestanden erbij.

De vertaalbestanden zijn XLIFF 2.1, een standaardindeling, dus een vertaalhulpmiddel dat XLIFF 2.1 leest, kan ze ook bewerken. De herkomst van een zo gewijzigde tekst is **Onbekend**, en die geldt als **Niet gecontroleerd** totdat iemand haar in de Vertaler markeert.

## Dezelfde termen gebruiken {#use-the-same-terms}

De termen staan rechts. Elk heeft een voorkeursvertaling, en kan andere toegestane vertalingen, woordvormen en vertalingen die niet mogen worden gebruikt hebben.

- Selecteer een tekst om de termen erin te zien.
- Selecteer een term en kies de filterknop om alle teksten te zien die hem gebruiken. De lijst vermeldt ook hoeveel daarvan de term niet volgen.
- Wijzig de voorkeursvertaling van een term, en de Vertaler toont de teksten die de oude hebben, met de nieuwe tekst ernaast. Schakel het vak uit van die welke met rust moeten worden gelaten, en kies **Selectie vervangen**.
- Voer voor een taal met uitgangen, zoals Russisch of Fins, het deel van het woord dat nooit verandert in als woordvorm.

De termen staan in een TBX-bestand, een standaardindeling die ook andere vertaalhulpmiddelen lezen. De importknop neemt de termen van een ander TBX-bestand over die uw teksten gebruiken.

## Een project voor uw eigen app maken {#make-a-project-for-your-own-app}

Kies **Bestand > Nieuw > Oplossing** en kies **Translation Project**. Het `.transproj`-bestand noemt de bestanden die moeten worden vertaald:

```xml
<ItemGroup>
  <TranslationSource Include="**/*.resx" Exclude="**/bin/**;**/obj/**" />
</ItemGroup>
```

Het noemt de bestanden met de originele teksten. De vertalingen, zoals `Text.fr.resx` voor `Text.resx`, worden aan hun namen gevonden, en een ontbrekend bestand wordt met de eerste vertaling ervan gemaakt. `<Languages>` vermeldt de talen, zoals `de;fr`. Als het leeg is, heeft het project de talen die de bestanden hebben.

`<XliffFolder>` noemt de map van de vertaalbestanden. Een nieuw project heeft het. Voeg deze regel toe aan een `<PropertyGroup>` van een ouder project:

```xml
<XliffFolder>xliff</XliffFolder>
```

Zonder deze regel heeft het project geen vertaalbestanden, en toont de Vertaler niet wie een tekst heeft vertaald en wie hem heeft gecontroleerd.

### Beide soorten bestanden gelijk houden {#keep-both-kinds-of-files-the-same}

Zet in een project van het sjabloon de vertaalbestanden en de bestanden van het programma in de opslagplaats. Een taal opslaan in de Vertaler schrijft beide. Klik met de rechtermuisknop op het project in het venster **Projecten** om het met de hand te doen:

- **Vertaalbestanden bijwerken** neemt teksten over die in de bestanden van het programma zijn toegevoegd, gewijzigd of verwijderd, bijvoorbeeld nadat u nieuwe commits hebt opgehaald.
- **Programmabestanden schrijven** schrijft de bestanden van het programma uit de vertaalbestanden, bijvoorbeeld nadat u een `.xlf`-bestand met een ander hulpmiddel hebt bewerkt.

Als een vertaling op beide plaatsen is gewijzigd, wordt de tekst van het bestand van het programma behouden en moet die opnieuw worden gecontroleerd. De andere staat in de notitie van de tekst.

### Alleen de vertaalbestanden bewaren {#keep-only-the-translation-files}

Met het pakket [LeXtudio.Translation.Sdk](https://www.nuget.org/packages/LeXtudio.Translation.Sdk) maakt de build de `.resx`-bestanden van de andere talen, zoals in het eigen project van OpenDevelop. Alleen de `.xlf`-bestanden staan dan in de opslagplaats. Het pakket is een previewversie. Het sjabloon **Translation Project** gebruikt het niet, dus wijzig het project met de hand:

1. Als uw programma al vertalingen heeft, kies dan eerst **Vertaalbestanden bijwerken**, zodat de `.xlf`-bestanden ze allemaal hebben. Commit de `.xlf`-bestanden en verwijder daarna de oude bestanden van de andere talen, zoals `Texts.fr.resx`. Als ze blijven staan, stopt de build van het programma met fout MSB3577, omdat elke taal er dan twee keer is.
2. Noem de SDK en de versie ervan op de eerste regel van het `.transproj`-bestand en vermeld de talen. Dit voorbeeld staat in een map `translations` naast de map `App` van het programma:

   ```xml
   <Project Sdk="LeXtudio.Translation.Sdk/0.1.0-preview.12.1">
     <PropertyGroup>
       <Languages>de;fr</Languages>
       <TranslationRoot>..</TranslationRoot>
     </PropertyGroup>
     <ItemGroup>
       <TranslationSource Include="../App/Resources/*.resx" />
     </ItemGroup>
   </Project>
   ```

   `<TranslationRoot>` is een map waaronder alle bestanden met originele teksten staan.
3. Voeg dit doel toe aan het projectbestand van het programma. De map in `Link` is die met het originele `.resx`-bestand:

   ```xml
   <Target Name="AddTranslations" BeforeTargets="AssignTargetPaths">
     <MSBuild Projects="../translations/App.transproj" RemoveProperties="TargetFramework;RuntimeIdentifier;OutputPath">
       <Output TaskParameter="TargetOutputs" ItemName="Translation" />
     </MSBuild>
     <ItemGroup>
       <EmbeddedResource Include="@(Translation)" Link="Resources\%(Filename)%(Extension)" />
     </ItemGroup>
   </Target>
   ```

4. Bouw het programma en controleer of het de vertalingen toont. De build schrijft de bestanden van de andere talen onder `obj/culture` in de map van het vertaalproject.

OpenDevelop heeft de SDK aan boord. `dotnet build` haalt haar van nuget.org en heeft .NET 10 of nieuwer nodig.

### De termen van een ander project gebruiken {#use-the-terms-of-another-project}

Een extensie moet dezelfde woorden gebruiken als het programma dat ze uitbreidt. Met de SDK kan het vertaalproject ervan naar dat van het programma verwijzen:

```xml
<ItemGroup>
  <ProjectReference Include="../../App/translations/App.transproj" />
</ItemGroup>
```

- De termen van het andere project tellen hier ook. Ze kunnen alleen daar worden gewijzigd.
- Een term hoort bij slechts één project. Als een woord in beide lijsten staat, stopt de build met fout LXTR005, die het noemt. Verwijder het uit uw eigen lijst.
- Zonder `<Languages>` heeft het project de talen van het andere.
- De teksten van het andere project blijven daar. Ze worden hier niet gebouwd en niet geteld.

Hiervoor is versie 0.1.0-preview.12.1 van de SDK of een latere nodig.
