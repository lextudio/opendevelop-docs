<!-- Luotu OpenDevelopista skriptillä scripts/generate-walkthroughs.mjs. Älä muokkaa: muuta teksti IDE:ssä. -->

# Julkaise OpenAvalon-sovellus

Tee ohjelmastasi paketti, jonka muut voivat asentaa.

Tämä on IDE:n opastus **Julkaise OpenAvalon-sovellus**. IDE:ssä **Ohje > Opastukset** näyttää samat vaiheet ja merkitsee tehdyt. Sitä ei ole verkkoversiossa.

## 1. Avaa tai luo ohjelma {#create}

Avaa OpenAvalon-projektisi tai valitse Tiedosto > Uusi > Ratkaisu ja sitten "OpenAvalon WPF Application".

## 2. Varmista, että se toimii {#run}

Paina F5 ja kokeile ohjelmaa. Sulje se sitten.

## 3. Käynnistä ohjattu toiminto {#wizard}

Valitse projekti Projektit-paneelista ja paina tätä painiketta, tai napsauta projektia hiiren kakkospainikkeella ja valitse "Julkaise". Valitse, mitä muut saavat: .msix-paketti tehdään Windowsissa, .app tai .dmg macOS:ssä ja .deb-paketti Linuxissa ja macOS:ssä.

Painike IDE:ssä: **Julkaise**

## 4. Kuvaile sovellus {#about}

Anna nimi, sovellustunnus ja versio. Tunnus pysyy samana kaikissa versioissa, esimerkiksi com.example.myapp. Nämä arvot tallennetaan projektitiedostoon. Anna Linux-paketille myös ylläpitäjä.

## 5. Päätä allekirjoituksesta {#sign}

Allekirjoitettu paketti asentuu ilman varoitusta. Siihen tarvitset Windows-varmenteen tai Applen Developer ID:n macOS:ää varten. Voit jättää allekirjoituksen pois, kun kokeilet ohjattua toimintoa.

## 6. Hae paketti {#result}

Viimeinen sivu koostaa paketin. "Näytä kansiossa" vie tiedoston luo. Sivu näyttää myös komennon, jota voit käyttää omissa komentosarjoissasi.

## 7. Kokeile sitä toisessa tietokoneessa {#try}

Asenna paketti tietokoneeseen, jossa ei ole .NET SDK:ta. Nosta versionumeroa, ennen kuin julkaiset uudelleen.

## Lue lisää {#read-more}

- [Publish a program](../../../manual/publishing.md)
