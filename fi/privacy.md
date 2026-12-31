# Tietosuoja

Tämä sivu koskee verkkosivustoa [opendevelop.net](https://opendevelop.net), jota LeXtudio Inc. ylläpitää. Se ei koske asentamaasi OpenDevelop-ohjelmaa. Viimeksi muutettu 26. joulukuuta 2026.

## Google Analytics, vain jos hyväksyt {#google-analytics-only-if-you-accept}

Haluamme tietää, mitä sivuja luetaan, jotta voimme parantaa niitä. Sivusto käyttää siihen Google Analyticsia Google Tag Managerin kautta, mutta vasta, kun valitset **Accept**. Sitä ennen, ja jos valitset **Reject**, selaimesi ei ota tämän sivuston takia yhteyttä Googleen, eikä sivusto aseta evästeitä.

Jos hyväksyt:

- Google saa avaamasi sivut, sen, kuinka pitkälle vierität, ja valitsemasi linkit ja lataukset sekä selaimesi ja laitteesi tyypin, likimääräisen sijaintisi ja IP-osoitteesi.
- Selaimesi tallentaa evästeet `_ga` ja `_ga_4NTTFFSEWG` enintään kahdeksi vuodeksi. Ne yhdistävät saman selaimen käynnit.
- Google voi käsitellä tietoja Yhdysvalloissa ja muissa maissa. Katso, [miten Google käyttää näitä tietoja](https://policies.google.com/technologies/partner-sites).

Näemme tilastoja, emme nimeäsi.

## Muuta valintaasi {#change-your-choice}

Voit muuttaa valintaasi milloin tahansa: <CookieSettings />. Jos valitset **Reject** hyväksyttyäsi aiemmin, sivusto pysäyttää Google Analyticsin ja poistaa sen evästeet.

Selaimesi muistaa valinnan paikallisessa tallennustilassaan. Sitä ei lähetetä meille. Jos poistat tämän sivuston tiedot selaimestasi, sivusto kysyy uudelleen.

## Cloudflare {#cloudflare}

Cloudflare toimittaa tämän sivuston. Kuten jokainen verkkopalvelin, se saa IP-osoitteesi ja pyytämäsi sivun osoitteen. Katso [Cloudflaren tietosuojakäytäntö](https://www.cloudflare.com/privacypolicy/).

## OpenDevelop selaimessa {#opendevelop-in-the-browser}

Verkkoversio toimii selaimessasi osoitteessa [ide.opendevelop.net](https://ide.opendevelop.net/). IDE toimii selaimessasi eikä lähetä koodiasi meille. Vain kun käytät Gitiä GitHubin kanssa, kloonaamasi ja pushaamasi kulkee palvelimemme kautta. Tämä osio koskee vain tuota osoitetta. Jos käytät verkkoversiota [jonkun muun palvelimella](manual/web-server.md), kysy sen ylläpitäjiltä.

- Tiedostosi, asetuksesi ja palauttamasi paketit pysyvät tässä selaimessa, tallennustilassa, jota se pitää tätä osoitetta varten. Jos avaat tietokoneesi kansion, OpenDevelop lukee ja muuttaa sen tiedostoja, kun selain on kysynyt sinulta.
- Kun asiakirjassa on tallentamattomia muutoksia, selain säilyttää sen tekstin kopion samassa tallennustilassa avoimen ratkaisun ja tiedostojen nimien sekä kohdistimen paikan kanssa. Kopio poistuu, kun tallennat tai suljet asiakirjan. Teksti, jota ei voitu palauttaa kaatumisen jälkeen, säilyy, kunnes poistat sen.
- Cloudflare toimittaa sivun, kuten tämänkin sivuston.
- Kun kloonaat, teet pullin tai pushin, selaimesi lähettää Gitin pyynnöt ide.opendevelop.net-sivustolle, ja siellä Cloudflaressa toimiva pieni ohjelma välittää ne GitHubille. GitHub ei vastaa suoraan muiden sivustojen sivuille. Säilöjen nimet, niiden sisältö ja kirjautumisesi kulkevat tämän ohjelman kautta. Itse ohjelmassa ei ole koodia, joka tallentaisi tai kirjaisi niitä lokiin. Se toimii kuitenkin Cloudflaressa, joka saattaa säilyttää pyynnöistä lokeja, joissa ovat IP-osoitteesi ja säilöjen nimet: katso [Cloudflaren tietosuojakäytäntö](https://www.cloudflare.com/privacypolicy/). Voit lukea [sen koodin](https://github.com/lextudio/opendevelop-web/blob/master/server.js).
- Kirjaudut GitHubin omalla sivulla GitHub-sovelluksella **OpenDevelop Web**, joten emme koskaan saa salasanaasi. GitHub antaa sivulle avaimen enintään kahdeksaksi tunniksi. Se on vain sivun muistissa ja häviää, kun suljet tai lataat sivun uudelleen. GitHubin asetuksissasi voit perua luvan milloin tahansa. Katso [GitHubin tietosuojalausunto](https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement).
- Kun olet kirjautunut, selaimesi saa nimesi, kuvasi ja säilöjesi luettelon suoraan GitHubista.
- Ilman Gitiä et tarvitse kirjautumista, eikä mitään tästä tapahdu.
- Kun palautat tai etsit paketteja, selaimesi ottaa yhteyttä nuget.orgiin ja mihin tahansa muuhun lisäämääsi pakettilähteeseen. Ne saavat IP-osoitteesi ja pakettien nimet. nuget.orgin osalta katso [Microsoftin tietosuojalausunto](https://go.microsoft.com/fwlink/?LinkId=521839).
- Suorittamasi ohjelma voi itse ottaa yhteyttä muihin palvelimiin.
- Verkkoversiossa ei ole Google Analyticsia. Jos hyväksyit sen opendevelop.net-sivustolla, selaimesi lähettää sen kaksi evästettä myös ide.opendevelop.net-sivustolle; emme käytä niitä siellä.

Poista kaikki poistamalla ide.opendevelop.net-sivuston tiedot selaimestasi. Tietokoneesi kansioiden tiedostot säilyvät.

## Kysymykset {#questions}

Avaa issue säilössä [lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues). Issuet ovat julkisia, joten älä kirjoita niihin henkilötietoja.
