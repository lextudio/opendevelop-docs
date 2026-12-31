# Käännä .resx-tiedostoja

Käännökset-työkalulla muokataan sovelluksen käännöksiä. Se avaa kulttuuritiedoston, kuten `Text.fr.resx`, joka on alkuperäiset tekstit sisältävän `Text.resx`-tiedoston vieressä. Valitse tiedoston **Käännökset**-välilehti. Sillä muokataan myös gettextin `.po`-tiedostoja.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Translate a program](walkthroughs/translate-a-program.md).
<!-- /walkthroughs -->

## Mitä se näyttää {#what-it-shows}

Jokainen rivi on yksi teksti alkuperäisen, käännöksesi ja tilan kanssa. Teksti ilman käännöstä on **Kääntämättä**.

Käännökset tarkistaa myös käännöksiä: rikkoutuneet paikkamerkit, kuten kadonnut `{0}`, sanaston sanat ja toisistaan poikkeavat käännökset. Se säilyttää tarkistustilan, korvaa tekstiä esikatselun jälkeen, näyttää toisen kielen alkuperäisen vieressä vertailua varten ja voi kääntää puuttuvat merkinnät agentilla, jonka valitsit [Keskustelussa](chat.md). Kääntäminen lähettää tekstit kyseisen agentin palveluun. Lue konekäännökset ennen kuin julkaiset ne.

## Mitä kokeiltiin {#what-was-tried}

macOS:ssä Apple-sirulla version 6.0.0 testiversiolla IDE:n automaation kautta: ranskankielinen tiedosto, jossa toinen kahdesta tekstistä oli käännetty, laskettiin oikein, kadonneesta `{0}`:sta ilmoitettiin, ja Käännökset suunnitteli puuttuvan tekstin kääntämisen. En suorittanut käännöstä. Sanasto-, tarkistus-, korvaus- ja vertailutoimintoja ei kokeiltu, eikä Windowsia eikä Linuxia.
