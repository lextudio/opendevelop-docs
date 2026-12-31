# GitHub

OpenDevelop kan uw opslagplaatsen op GitHub tonen en er een klonen en openen. Deze pagina gaat over de desktopversie. De [webversie](web.md#git) meldt zich anders aan.

U hebt geen account bij GitHub nodig om OpenDevelop te gebruiken, en het vraagt u nooit uit zichzelf om aan te melden.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Gebruik een rondleiding om de stappen in de IDE te volgen: [Werken met GitHub](walkthroughs/use-github.md).
<!-- /walkthroughs -->

## Wat aanmelden toevoegt {#what-a-sign-in-adds}

| Om dit te doen | Zonder aanmelding | Aangemeld |
|---|---|---|
| Projecten maken, bewerken, bouwen en debuggen | Ja | Ja |
| Openbare opslagplaatsen klonen | Ja | Ja |
| Uw opslagplaatsen zien en doorzoeken | Nee | Ja |
| Privéopslagplaatsen klonen | Als Git zich kan aanmelden | Ja |
| Wijzigingen naar GitHub pushen | Als Git zich kan aanmelden | Als Git zich kan aanmelden |

De aanmelding is voor de lijst en het klonen. Wanneer u later pullt of pusht, gebruikt `git` zijn eigen aanmelding, zoals in een terminal.

## Een opslagplaats klonen en openen {#clone-and-open-a-repository}

U hebt `git` op uw computer nodig.

1. Kies **Bestand > GitHub-opslagplaats openen**, of de knop op de Startpagina.
2. Selecteer een van uw opslagplaatsen. **Opslagplaatsen zoeken** en de lijst met eigenaren maken de lijst korter. Voer voor elke andere opslagplaats `owner/name` of het adres op github.com in bij **Opslagplaats**.
3. Kies desgewenst een andere **Branch** of **Map**.
4. Kies **Klonen**.

**Annuleren** stopt een lopende kloon en verwijdert de nieuwe map ervan.

OpenDevelop haalt ook de submodules op. Daarna opent het de oplossing, of anders een project of de `README.md`. Als de opslagplaats al in de map staat, is de knop **Openen**.

Een map die nieuw is voor OpenDevelop, kan eerst om uw [vertrouwen](workspace-trust.md) vragen.

## Aanmelden {#sign-in}

1. Kies **Aanmelden** aan het rechteruiteinde van de menurij. Een tabel toont wat de aanmelding toevoegt.
2. Kies daar **Aanmelden**. OpenDevelop toont een code.
3. Kies **Code kopiëren en GitHub openen**. Uw browser wordt geopend.
4. Voer de code op GitHub in en sta de app **OpenDevelop Desktop** toe. Deze mag alleen uw opslagplaatsen lezen. De webversie gebruikt een andere app.

Uw afbeelding en naam vervangen dan **Aanmelden**. Voer alleen een code in die OpenDevelop u toont, nooit een die iemand u stuurt.

OpenDevelop krijgt nooit uw wachtwoord. Het bewaart de aanmelding in de opslag voor geheimen van uw systeem, zodat u na een herstart aangemeld blijft:

| Systeem | Opslag |
|---|---|
| Windows | Referentiebeheer |
| macOS | Sleutelhanger |
| Linux | De sleutelbos van uw bureaublad, via het programma `secret-tool`. Zonder dat programma eindigt de aanmelding samen met OpenDevelop |

## Als een privéopslagplaats ontbreekt {#if-a-private-repository-is-missing}

OpenDevelop ziet alleen de privéopslagplaatsen waartoe u de app toegang hebt gegeven:

1. Klik op uw naam in de menurij en kies **Toegang tot opslagplaatsen beheren**.
2. Kies op GitHub het account of de organisatie en daarna de opslagplaatsen. Een organisatie moet dit mogelijk goedkeuren.
3. Ga terug naar **GitHub-opslagplaats openen** en kies **Vernieuwen**.

## Afmelden {#sign-out}

Klik op uw naam en kies **Afmelden**. Dit verwijdert de aanmelding van uw computer. Verwijder ook **OpenDevelop Desktop** in [uw instellingen op GitHub](https://github.com/settings/apps/authorizations) om de toestemming in te trekken.

Deze pagina is geschreven op basis van de broncode. Nog niemand heeft zich in de desktopversie met een echt account aangemeld, en ik heb de andere stappen ook niet uitgeprobeerd.
