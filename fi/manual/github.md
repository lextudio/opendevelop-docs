# GitHub

OpenDevelop voi näyttää GitHub-säilösi sekä kloonata ja avata jonkin niistä. Tämä sivu koskee työpöytäversiota. [Verkkoversio](web.md#git) kirjautuu eri tavalla.

Et tarvitse GitHub-tiliä OpenDevelopin käyttämiseen, eikä se koskaan pyydä sinua kirjautumaan omia aikojaan.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Jos haluat seurata vaiheita IDE:ssä, käytä opastusta: [Käytä GitHubia](walkthroughs/use-github.md).
<!-- /walkthroughs -->

## Mitä kirjautuminen tuo lisää {#what-a-sign-in-adds}

| Mitä haluat tehdä | Ilman kirjautumista | Kirjautuneena |
|---|---|---|
| Luoda, muokata, koostaa ja korjata projekteja | Kyllä | Kyllä |
| Kloonata julkisia säilöjä | Kyllä | Kyllä |
| Nähdä ja hakea säilöjäsi | Ei | Kyllä |
| Kloonata yksityisiä säilöjä | Jos Git voi kirjautua | Kyllä |
| Pushata muutoksia GitHubiin | Jos Git voi kirjautua | Jos Git voi kirjautua |

Kirjautuminen on luetteloa ja kloonaamista varten. Kun myöhemmin teet pull- tai push-toiminnon, `git` käyttää omaa kirjautumistaan kuten terminaalissa.

## Kloonaa ja avaa säilö {#clone-and-open-a-repository}

Tarvitset `git`-ohjelman tietokoneellesi.

1. Valitse **Tiedosto > Avaa GitHub-säilö** tai Aloitussivun painike.
2. Valitse jokin säilöistäsi. **Etsi säilöjä** ja omistajien luettelo lyhentävät luetteloa. Muulle säilölle kirjoita kenttään **Säilö** `owner/name` tai sen osoite github.comissa.
3. Valitse halutessasi toinen **Branch** tai **Kansio**.
4. Valitse **Kloonaa**.

**Peruuta** pysäyttää käynnissä olevan kloonauksen ja poistaa sen uuden kansion.

OpenDevelop hakee myös alimoduulit. Sitten se avaa ratkaisun tai muuten projektin tai `README.md`-tiedoston. Jos säilö on jo kansiossa, painike on **Avaa**.

OpenDevelopille uusi kansio voi ensin kysyä [luottamustasi](workspace-trust.md).

## Kirjaudu sisään {#sign-in}

1. Valitse **Kirjaudu sisään** valikkorivin oikeasta päästä. Taulukko näyttää, mitä kirjautuminen tuo lisää.
2. Valitse siellä **Kirjaudu sisään**. OpenDevelop näyttää koodin.
3. Valitse **Kopioi koodi ja avaa GitHub**. Selaimesi avautuu.
4. Kirjoita koodi GitHubiin ja salli sovellus **OpenDevelop Desktop**. Se saa vain lukea säilöjäsi. Verkkoversio käyttää toista sovellusta.

Kuvasi ja nimesi korvaavat sitten painikkeen **Kirjaudu sisään**. Kirjoita vain koodi, jonka OpenDevelop näyttää sinulle, älä koskaan sellaista, jonka joku lähettää sinulle.

OpenDevelop ei koskaan saa salasanaasi. Se säilyttää kirjautumisen järjestelmäsi salaisuuksien säilössä, joten pysyt kirjautuneena uudelleenkäynnistyksen jälkeen:

| Järjestelmä | Säilö |
|---|---|
| Windows | Credential Manager |
| macOS | Avainnippu |
| Linux | Työpöytäsi avainnippu ohjelman `secret-tool` kautta. Ilman sitä kirjautuminen päättyy OpenDevelopin mukana |

## Jos yksityinen säilö puuttuu {#if-a-private-repository-is-missing}

OpenDevelop näkee vain ne yksityiset säilöt, joihin olet antanut sovellukselle käyttöoikeuden:

1. Napsauta nimeäsi valikkorivillä ja valitse **Hallitse säilöjen käyttöoikeuksia**.
2. Valitse GitHubissa tili tai organisaatio ja sitten säilöt. Organisaation voi olla tarpeen hyväksyä tämä.
3. Palaa kohtaan **Avaa GitHub-säilö** ja valitse **Päivitä**.

## Kirjaudu ulos {#sign-out}

Napsauta nimeäsi ja valitse **Kirjaudu ulos**. Tämä poistaa kirjautumisen tietokoneeltasi. Jos haluat perua myös luvan, poista **OpenDevelop Desktop** [GitHub-asetuksistasi](https://github.com/settings/apps/authorizations).

Tämä sivu on kirjoitettu lähdekoodin perusteella. Kukaan ei ole vielä kirjautunut oikealla tilillä työpöytäversiossa, enkä ole kokeillut muitakaan vaiheita.
