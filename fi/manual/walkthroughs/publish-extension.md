<!-- Luotu OpenDevelopista skriptillä scripts/generate-walkthroughs.mjs. Älä muokkaa: muuta teksti IDE:ssä. -->

# Julkaise apuohjelma

Pakkaa apuohjelmasi, testaa paketti ja anna muiden asentaa se GitHubista.

Tämä on IDE:n opastus **Julkaise apuohjelma**. IDE:ssä **Ohje > Opastukset** näyttää samat vaiheet ja merkitsee tehdyt. Sitä ei ole verkkoversiossa.

## 1. Avaa apuohjelmasi {#open}

Avaa toimivan apuohjelman ratkaisu. Opastus "Kirjoita yksinkertainen apuohjelma" näyttää, miten sellainen kirjoitetaan.

## 2. Pakkaa se {#pack}

Napsauta projektia hiiren kakkospainikkeella, valitse "Avaa terminaalissa" ja anna tämä komento:

```bash
dotnet build -c Release -t:PackOdAddin -p:OpenDevelopDistributionBuild=true -p:OpenDevelopAddinReleaseVersion=1.0.0
```

Kansiossa bin/odaddin on nyt tiedosto, jolla on projektin nimi ja pääte .odaddin.

Merkitse sitten tämä vaihe tehdyksi.

## 3. Testaa paketti {#test}

Avaa Työkalut > Lisäosien hallinta, valitse "Asenna arkistosta" ja valitse tiedosto. Käynnistä OpenDevelop uudelleen ja kokeile apuohjelmaasi niin kuin käyttäjäsi tekevät.

Merkitse sitten tämä vaihe tehdyksi.

## 4. Julkaise se GitHubissa {#release}

Vie koodi julkiseen GitHub-repositoryyn. Luo siellä julkaisu tagilla v1.0.0 ja liitä tiedosto verkkosivustolla tai GitHub CLI:llä:

```bash
gh release create v1.0.0 bin/odaddin/MyExtension.odaddin
```

Tagin on vastattava paketin versiota.

Merkitse sitten tämä vaihe tehdyksi.

## 5. Kerro muille, miten se asennetaan {#users}

Käyttäjät kirjoittavat repositorysi muodossa owner/name kohtaan Työkalut > Asetukset > AddInit > Luotetut tietovarastot. Lisäosien hallinta tarjoaa sitten apuohjelmasi ja sen päivitykset. Apuohjelmalla on kaikki käyttäjänsä oikeudet, joten kerro, kuka olet.

Merkitse sitten tämä vaihe tehdyksi.

## 6. Jatka oppimista {#more}

Opas luettelee versioiden säännöt ja muut julkaisutavat.

[Avaa opas](../../../extensibility/publishing.md)

## Lue lisää {#read-more}

- [AddIns](../../../manual/addins.md)
