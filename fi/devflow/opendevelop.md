# Automatisoi OpenDevelopia

OpenDevelopissa on DevFlow-agentti. Komentosarja voi käynnistää IDE:n, avata projektin, koostaa sen ja lukea tuloksen. OpenDevelopin dokumentaatio käyttää tätä näyttökuvien ottamiseen ja sen tarkistamiseen, että jokainen käyttöohjeessa mainittu valikkokomento ja pikanäppäin on olemassa. Komentosarjat ovat [dokumentaatiosäilön](https://github.com/lextudio/opendevelop-docs) kansiossa `tests`.

## Käynnistä IDE komentosarjaa varten {#start-the-ide-for-a-script}

Käynnistä ohjelma näillä asetuksilla:

| Asetus | Miksi |
|---|---|
| Ympäristömuuttuja `DEVFLOW_AGENT_PORT=<port>` | Agentin portti. Oletus on 9299. |
| Ympäristömuuttuja `OD_TEST_MODE=1` | Ohittaa aloituskuvan ja ensimmäisen käynnistyksen kysymykset. |
| Argumentti `-configdir:<folder>` | Uusi kansio asetuksille, jotta omia asetuksiasi ei lueta eikä muuteta. |
| Argumentti `-addindir:<folder>` | Lataa kansiosta vielä yhden apuohjelman. Valinnainen. |

Valitse vapaa portti, odota, kunnes agentti vastaa pyyntöön `GET /api/v1/agent/status`, ja odota vielä muutama sekunti: käynnistyksen aikana tehty pyyntö voi jumittaa IDE:n.

## IDE:n toiminnot {#actions-of-the-ide}

IDE tarjoaa yli 500 mukautettua toimintoa. `GET /api/v1/invoke/actions` luettelee ne. Niiden nimet alkavat merkeillä `od.`. Joitakin näillä sivuilla käytettyjä:

| Toiminto | Mitä se tekee |
|---|---|
| `od.new-solution-dialog`, `od.new-solution-dialog.create` | Avaa Uusi projekti -ikkuna sekä täytä ja lähetä se. |
| `od.open-solution`, `od.open-file` | Avaa ratkaisu ja tiedosto. |
| `od.build-solution` | Koosta ja palauta virheet. |
| `od.run-project`, `od.run-output` | Suorita käynnistysprojekti ja lue sen konsolituloste. |
| `od.debug.set-breakpoint`, `od.debug.start`, `od.debug.locals` | Virheenkorjaus. |
| `od.menu.describe-path` | Luettele AddIn-puun polun alla olevat valikkokohdat, esimerkiksi `/SharpDevelop/Workbench/MainMenu/Build`. |
| `od.unit-test.tree`, `od.unit-test.run` | Yksikkötestit-paneeli. |
| `od.forms-designer.*`, `od.wpf-designer.*` | Käytä visuaalisia suunnittelijoita. |

Toimintoa kutsutaan pyynnöllä `POST /api/v1/invoke/actions/<name>`, jonka runko on `{"args":[...]}`. Tarkista vastauksesta `success` ja `returnValue`; hiljaisuus ei tarkoita onnistumista.

IDE:n ikkuna- ja ohjausobjektipuu on osoitteessa `GET /api/v1/ui/tree`. Sen rajat ovat suhteessa ikkunan sisältöön. Valikot ja muut ponnahdusikkunat ovat erillisiä solmuja, joiden tyyppi on `PopupRoot`. `GET /api/v1/ui/screenshot?id=<id>` ottaa kuvan ikkunasta sen id:n perusteella. macOS:ssä kuvassa näkyvät vain ohjelman omat ikkunat, ja lukittu näyttö antaa tyhjiä kuvia.

## Varaus IDE:ssä {#the-lease-in-the-ide}

IDE vaatii varauksen kuten mikä tahansa muukin agentti: muuttava pyyntö ilman omaa varausta saa vastauksen "Another DevFlow session is driving this app", vaikka varaus ei olisi kenelläkään muullakaan. Katso [HTTP-rajapinta](http-api.md#lease). IDE poistaa tarkistuksen käytöstä vain, kun se käynnistetään muuttujalla `OD_TEST_MODE=1`, jota dokumentaation komentosarjat käyttävät, joten ne eivät koskaan tee varausta. Ilman tätä muuttujaa tee varaus ensin.
