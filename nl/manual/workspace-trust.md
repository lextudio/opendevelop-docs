# Waarom OpenDevelop vraagt of u een map vertrouwt

Wanneer u een oplossing opent uit een map die nieuw is voor OpenDevelop, vraagt het of u die map vertrouwt. Deze pagina legt uit waarom. Hoe u antwoordt, staat in [Uw eerste project](first-project.md#open-a-project-you-already-have).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Gebruik een rondleiding om de stappen in de IDE te volgen: [Een project openen dat u al hebt](walkthroughs/open-existing-project.md).
<!-- /walkthroughs -->

## Een project openen kan de code ervan uitvoeren {#opening-a-project-can-run-its-code}

Een oplossing is meer dan tekst. Verschillende dingen die een IDE ermee doet, voeren code uit die met de oplossing is meegekomen:

| Werk | Voert code uit de map uit omdat |
|---|---|
| Herstellen en bouwen | MSBuild de doelen en taken uitvoert die de projectbestanden noemen |
| Codeanalyse | Roslyn-analyzers en brongeneratoren in de IDE worden geladen |
| Uitvoeren, debuggen en testen | Het programma en de tests ervan worden gestart |
| Designers | De ontwerpweergave de assembly’s van het project laadt en de constructors van de besturingselementen uitvoert |
| Taalservices | Aanvulling en fouten de verwijzingen nodig hebben, wat de taalhosts start |
| Terminal | Een shell in de map start |

Een map van een onbekende bron kan dus alles op uw computer doen zodra een van deze start.

## Beperkte modus {#restricted-mode}

Als u de map niet vertrouwt, opent OpenDevelop de oplossing in de Beperkte modus. Niets van het bovenstaande werk wordt uitgevoerd: u kunt de bestanden lezen en bewerken, alleen met de kleuren van de grammatica, en niets wordt gebouwd of gestart. De Terminal vermeldt dit in de statusbalk. **Pakketten herstellen** en **Uitvoeren zonder foutopsporing** controleren het vertrouwen ook.

Een vertrouwensbeslissing geldt voor de map en alles eronder. OpenDevelop laat u niet een heel station of uw gebruikersmap vertrouwen, omdat dat veel te veel zou omvatten.
