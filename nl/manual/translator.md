# .resx-bestanden vertalen

De Vertaler bewerkt de vertalingen van een app. Hij opent een cultuurbestand, zoals `Text.fr.resx`, dat naast het bestand met de originele teksten, `Text.resx`, staat. Kies het tabblad **Vertaler** van het bestand. Hij bewerkt ook gettext-bestanden `.po`.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Gebruik een rondleiding om de stappen in de IDE te volgen: [Een programma vertalen](walkthroughs/translate-a-program.md).
<!-- /walkthroughs -->

## Wat het toont {#what-it-shows}

Elke rij is één tekst, met het origineel, uw vertaling en een status. Een tekst zonder vertaling is **Niet vertaald**.

De Vertaler controleert ook de vertalingen: beschadigde tijdelijke aanduidingen zoals een verloren `{0}`, de woorden van een woordenlijst en vertalingen die van elkaar verschillen. Hij houdt een controlestatus bij, vervangt tekst na een voorbeeld, toont een andere taal naast het origineel ter referentie en kan de ontbrekende vermeldingen vertalen met de agent die u in [Chat](chat.md) hebt gekozen. Vertalen stuurt de teksten naar de service van die agent. Lees machinale vertalingen voordat u ze uitbrengt.

## Wat is uitgeprobeerd {#what-was-tried}

Op macOS met Apple silicon, met een testversie van 6.0.0, via de automatisering van de IDE: een Frans bestand met een van twee teksten vertaald werd als zodanig geteld, de verloren `{0}` werd gemeld en de Vertaler plande de vertaling van de ontbrekende tekst. Ik heb de vertaling niet uitgevoerd. De functies voor woordenlijst, controle, vervangen en referentie zijn niet uitgeprobeerd, en Windows en Linux ook niet.
