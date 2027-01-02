# AWS Lambda

AWS Lambda -apuohjelma näyttää AWS:n komentorivityökalun (`aws`) tilan, luettelee Lambda-funktiosi ja niiden lokit ja ottaa projektin käyttöön Lambdassa. Se on `aws`- ja `dotnet lambda` -työkalujen käyttöliittymä: se ei sisällä kumpaakaan eikä koskaan kysy eikä tallenna salasanaa, avainta tai tokenia.

> **Uusi ja esiversio.** Apuohjelma kuuluu [opendevelop-addins](https://github.com/lextudio/opendevelop-addins)-säilön julkaisuun `v6.0.2` ja toimii OpenDevelop 6.0.0:ssa ja uudemmissa. Asenna se **Apuohjelmien hallinnasta**, kuten [Ylimääräiset apuohjelmat](extra-addins.md) kuvaa.

## Mitä tarvitset ensin {#what-you-need-first}

- [AWS CLI:n](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html), johon on kirjauduttu (esimerkiksi komennolla `aws sso login`) ja jossa on oletusalue. Apuohjelma etsii `aws`-työkalua `PATH`-muuttujasta ja tavallisista asennuskansioista.
- Käyttöönottoa varten yleisen **Amazon.Lambda.Tools**-työkalun (`dotnet tool install -g Amazon.Lambda.Tools`), olemassa olevan IAM-roolin funktiolle sekä projektin, jonka olet avannut luotettuna kansiona. Lambda on maksullinen palvelu, vaikka käyttö pysyisi ilmaisen kiintiön rajoissa.

## Kerro OpenDevelopille, missä aws on {#tell-opendevelop-where-aws-is}

Jos `aws` on asennettu paikkaan, josta apuohjelma ei etsi, valitse se kohdassa **Työkalut > Asetukset > Työkalut > AWS Lambda**. Sivu näyttää, mitä automaattinen haku löytää. Valitsemaasi tiedostoa käytetään yksinään: jos sitä ei ole, ikkuna kertoo sen.

## Tarkastele funktioitasi {#look-at-your-functions}

1. Valitse **Työkalut > AWS Lambda...**. Ikkuna näyttää `aws`-version, tilin, alueen ja sen, kenenä olet kirjautunut.
2. Jos identiteettiä ei ole, valitse **Kirjaudu sisään (SSO)...**. Se suorittaa komennon `aws sso login` **Terminaali**-paneelissa.
3. Luettelo näyttää alueen Lambda-funktiot. Valitse funktio nähdäksesi sen suoritusympäristön, tilan, muistin ja ARN:n, tulosta sen lokin viimeisin tunti **Tuloste**-ikkunaan komennolla **Lokit** tai kopioi ARN komennolla **Kopioi ARN**.

Kun `aws` ilmoittaa virheestä, kuten puuttuvasta käyttöoikeudesta, ikkuna näyttää sen viestin alaosassa.

## Ota projekti käyttöön {#deploy-a-project}

Valitse projekti **Projektit**-paneelissa ja valitse **Työkalut > Ota käyttöön Lambdassa...**. Apuohjelma kysyy funktion nimen, alueen ja IAM-roolin **nimen** (ei sen ARN:ää), näyttää täsmällisen `dotnet lambda deploy-function` -komennon ja käytettävän tilin ja suorittaa komennon **Terminaali**-paneelissa, kun olet vahvistanut. Apuohjelma ei luo roolia eikä näe tulosta: valitse sen jälkeen **Päivitä**.

## Mitä kokeiltiin {#what-was-tried}

Ikkunaa, funktioluetteloa, lokeja ja virheriviä kokeiltiin OpenDevelop 6.0:lla macOS:ssä `aws`-työkalun korvikkeella, joka antaa kiinteät vastaukset. Oikean `aws`- ja `dotnet lambda` -työkalun tulosteita **ei** tarkistettu: niitä ei ollut asennettu koneelle, joten jäsennys noudattaa AWS:n dokumentaatiota. **Ota käyttöön Lambdassa...** -komentoa ei suoritettu AWS:ää vastaan. Windowsia ja Linuxia ei kokeiltu.
