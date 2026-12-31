# Bouwen

## Bouwopdrachten {#build-commands}

| Om dit te doen | Opdracht | Sneltoets |
|---|---|---|
| Compileren wat is gewijzigd | **Bouwen > Oplossing bouwen** | Ctrl+Shift+B (Cmd+Shift+B op macOS) |
| Alles opnieuw compileren | **Bouwen > Oplossing herbouwen** | Alt+F8 (Option+F8 op macOS) |
| De build-uitvoer verwijderen | **Bouwen > Oplossing opschonen** | |
| Een actieve build stoppen | **Bouwen > Bouwen afbreken** | |

**Bouwen afbreken** beëindigt `dotnet build` en alles wat het heeft gestart. Ik heb de opdracht voor deze pagina niet uitgeprobeerd.

Wanneer een project is geselecteerd, bevat het menu **Bouwen** ook opdrachten voor alleen dat project: Ctrl+B (Cmd+B op macOS) bouwt het en Alt+F9 (Option+F9 op macOS) herbouwt het.

De build gebruikt MSBuild uit de .NET SDK die is geselecteerd in **Extra > Opties > Algemeen > .NET SDK**. Als een project is gericht op een versie van .NET die deze SDK niet ondersteunt, selecteer dan een andere. Op Windows kunt u in plaats daarvan met de MSBuild van Visual Studio bouwen, zie [Build Tools op Windows](installation.md#build-tools).

## Configuraties {#configurations}

Een oplossing heeft normaal een Debug-configuratie, die het beste is om fouten te vinden, en een Release-configuratie, die geoptimaliseerd is. Kies er een in **Bouwen > Configuratie instellen** en het platform in **Bouwen > Platform instellen**. Kies **Bouwen > Configuraties/platforms bewerken** om ze toe te voegen of te wijzigen.

## Fouten en uitvoer {#errors-and-output}

Het venster **Foutenlijst** toont fouten, waarschuwingen en berichten. Dubbelklik op een vermelding om naar de code te gaan. Het venster **Uitvoer** bevat de volledige tekst van de build; kies de categorie **Bouwen** als het iets anders toont. Als een venster niet zichtbaar is, opent u het met **Weergave > Foutenlijst** of **Weergave > Uitvoer**.

![Het venster Foutenlijst toont een fout in Program.cs](../../manual/images/error-list.png)

## Pakketten {#packages}

**Project > Pakketten beheren** zoekt, installeert, werkt bij en verwijdert NuGet-pakketten. Het toont ook welke pakketten verouderd zijn of bekende beveiligingsproblemen hebben. **Project > Pakketten herstellen** downloadt de pakketten waarnaar het project al verwijst; een build doet dit ook wanneer dat nodig is.

Waar pakketten vandaan komen, stelt u in bij **Extra > Opties > Pakketbeheer > Pakketbronnen**. Zie [NuGet-pakketten](packages.md) voor de stappen.

## Bouwopties {#build-options}

**Extra > Opties > Algemeen > Projecten en oplossingen** stelt in

- hoeveel projecten tegelijk worden gebouwd;
- hoe gedetailleerd de build naar het venster **Uitvoer** schrijft;
- wat wordt gebouwd voordat een programma start;
- of een build stopt na het eerste project dat mislukt.

Een oplossing kan projecten bevatten die OpenDevelop niet kon laden. Aan het einde van de build-uitvoer worden ze genoemd, omdat ze niet zijn gebouwd.

### Opties van een project {#project-options}

De opties van een enkel project staan in **Project > Projectopties**. Twee van de pagina’s:

- **Compileren**, voor C# en F#: de opties van de compiler, zoals voorwaardelijke symbolen en optimalisatie. Voor F# ook tail calls, de taalversie, nullable-verwijzingstypen en andere vlaggen.
- **Assembly-info**, voor C#: de titel, het bedrijf, het copyright, de versies en de andere gegevens van het programmabestand. Als het project deze waarden in de broncode bewaart, zegt de pagina dat en wijzigt ze niets.

Alle pagina’s tonen de waarden die de build echt gebruikt, ook die uit `Directory.Build.props`. Opslaan schrijft alleen wat u hebt gewijzigd. Ik heb deze pagina’s nog niet uitgeprobeerd.

## Als een build niet start {#if-a-build-does-not-start}

Een oplossing in de Beperkte modus kan niet worden gebouwd. Kies **Extra > Werkruimtevertrouwen** als u de map ervan wilt vertrouwen.
