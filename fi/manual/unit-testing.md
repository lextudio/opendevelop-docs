# Yksikkötestaus

**Yksikkötestit**-paneeli löytää ratkaisusi testit, suorittaa ne ja näyttää, mitkä läpäisivät. Se on vasemmalla **Projektit**-paneelin vieressä. Jos se ei ole näkyvissä, avaa se **Näytä**-valikosta.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Jos haluat seurata vaiheita IDE:ssä, käytä opastusta: [Testaa koodisi](walkthroughs/unit-tests.md).
<!-- /walkthroughs -->

## Käytä Microsoft.Testing.Platformia {#microsoft-testing-platform}

Paneeli suorittaa testit [Microsoft.Testing.Platformin](https://learn.microsoft.com/dotnet/core/testing/microsoft-testing-platform-intro) kautta, itse testiprojektiin sisäänrakennetun testien suorittajan. Vanhempaa VSTest-suorittajaa ei tueta. Tällä on seuraus projektimalleille: .NET 10 SDK:n **xUnit Test Project**-, **MSTest Test Project**- ja **NUnit Test Project** -mallit tekevät VSTest-projekteja. Paneeli luettelee niiden testit lähdekoodista, mutta se ei voi suorittaa niitä ja kertoo sen linkillä tähän osioon.

### Uusi projekti {#a-new-project}

Uudempien .NET SDK:iden mallit saattavat tarjota oikean suorittajan asetuksena Uusi projekti -ikkunassa, kuten xUnit v3 -valinnan tai MSTestin ja NUnitin testien suorittaja-asetuksen. Valitse se siellä. .NET 10:n malleissa ei ole xUnitille ja NUnitille tällaista asetusta, joten muuta projektitiedostoa projektin luomisen jälkeen.

### Olemassa oleva VSTest-projekti {#an-existing-vstest-project}

Muuta projektitiedostoa seuraavasti ja aseta `OutputType` arvoon `Exe` kaikissa kolmessa tapauksessa:

- **xUnit:** viittaa pakettiin `xunit.v3` eikä `xunit` ja aseta `UseMicrosoftTestingPlatformRunner` arvoon `true`. Poista `Microsoft.NET.Test.Sdk`- ja `xunit.runner.visualstudio`-viittaukset.
- **MSTest:** aseta `EnableMSTestRunner` arvoon `true`.
- **NUnit:** aseta `EnableNUnitRunner` arvoon `true`.

Koosta sitten ratkaisu. Paneeli ottaa projektin huomioon koonnin jälkeen.

OpenDevelop 6.0.0:ssa ja aiemmissa paneeli ei näe muutosta ennen kuin suljet ratkaisun ja avaat sen uudelleen.

## Suorita testit {#run-tests}

![Yksikkötestit-paneeli onnistuneen ajon jälkeen](../../manual/images/unit-tests.png)

Koosta ratkaisu ensin, koska paneeli luettelee viimeisimmän koonnin testit. Käytä sitten valikkoa **Analyysi > Testi**:

| Mitä haluat tehdä | Komento |
|---|---|
| Suorittaa ratkaisun jokaisen testin | **Analyysi > Testi > Suorita kaikki testit** |
| Suorittaa yhden projektin testit | **Analyysi > Testi > Suorita nykyisen projektin testit** |
| Pysäyttää ajon | **Analyysi > Testi > Pysäytä testit** |

Samat komennot ovat paneelin työkalurivillä. Suorita vain osa testeistä napsauttamalla paneelissa projektia, luokkaa tai testiä hiiren kakkospainikkeella ja valitsemalla **Suorita testit**.

Vihreä ympyrä on läpäissyt testi ja punainen epäonnistunut. Paneelin alarivi laskee ne. **Tuloste**-paneelin **Yksikkötestit**-luokassa on ajon teksti, rivi kutakin testiä kohti.

## Tee virheenkorjaus testille {#debug-a-test}

Napsauta paneelissa testiä hiiren kakkospainikkeella ja valitse **Suorita virheenkorjaimessa**. Virheenkorjain pysähtyy asettamiisi keskeytyskohtiin, kuten ohjelmassa, sekä testin riville, jolla väite epäonnistuu. Katso [Virheenkorjaus](debugging.md).

## Siirry testiin {#go-to-a-test}

Napsauta paneelissa testiä hiiren kakkospainikkeella ja avaa sen lähdekoodi valitsemalla **Siirry määritelmään**.

## Asetukset {#options}

**Työkalut > Asetukset > Työkalut > Yksikkötestit** sisältää paneelin asetukset.
