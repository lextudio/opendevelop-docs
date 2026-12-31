# Laajennettavuus

Dokumentaatio ja esimerkit `OpenDevelop.Extensibility`-rajapinnalle, jolla kirjoitetaan apuohjelmia [OpenDevelopiin](https://github.com/lextudio/OpenDevelop).

Rajapinta on kauttaaltaan asynkroninen, ja oletuksena laajennus toimii omassa prosessissaan, joten se ei voi kaataa eikä jumittaa IDE:tä. Sen rakenne noudattaa Microsoftin VisualStudio.Extensibility -mallia, mutta se on erillinen rajapinta: [Siirtyminen Visual Studiosta](from-visual-studio.md) selittää erot.

Rajapinta on saatavilla OpenDevelop 6.0.0:sta alkaen. Sama versio myös merkitsee vanhentuneeksi SharpDevelopilta perityn AddIn-puun rajapinnan (`AbstractMenuCommand`, `IConditionEvaluator`, `IDoozer` ja muut). Jos sinulla on tällainen apuohjelma, lue [Siirtyminen AddIn-puun rajapinnasta](from-addin-tree.md).

## Oppaat {#guides}

### Opetusohjelma {#tutorial}

- [Alkuun pääseminen](getting-started.md): luo ensimmäinen laajennuksesi, suorita se ja tee sille virheenkorjaus.

### Ohjeet {#how-to-guides}

- [Komennot](commands.md): valikot, työkalurivit, pikanäppäimet ja konteksti.
- [Ratkaisu ja sen projektit](projects.md): lue ja muuta ratkaisua, koosta ja suorita.
- [Editori ja asiakirjat](editor.md): lue ja muuta tekstiä.
- [Työkaluikkunat ja valintaikkunat](tool-windows.md): näytä oma käyttöliittymäsi.
- [Asetukset](settings.md): valinnat, jotka OpenDevelop tallentaa ja näyttää puolestasi.
- [Pakkaaminen ja julkaiseminen](publishing.md): julkaise `.odaddin`-paketti.
- [Siirtyminen AddIn-puun rajapinnasta](from-addin-tree.md): siirrä olemassa oleva SharpDevelopin tai OpenDevelopin apuohjelma.
- [Siirtyminen Visual Studiosta](from-visual-studio.md): nimet ja erot.

### Taustatietoa {#explanation}

- [Miten laajennukset toimivat](concepts.md): lisäykset, prosessit, tilannevedokset ja rajoitteet.

### Viite {#reference}

[API-viite](../../extensibility/reference/README.md) luettelee kaikki julkiset tyypit. Se kattaa myös alueet, joista ei vielä ole opasta, kuten kielipalvelimet, virheenkorjaimen visualisoijat, editorin marginaalit, CodeLens-vihjeet, mukautetut editorit ja projektikyselyt.

## Esimerkit {#samples}

| Esimerkki | Näyttää |
|---|---|
| [HelloCommand](../../extensibility/samples/HelloCommand) | Komennon Työkalut-valikossa, kehotteen ja asetuksen |
| [InsertGuid](../../extensibility/samples/InsertGuid) | Aktiivisen asiakirjan muokkaamisen, pikanäppäimen ja käyttöön ottavan rajoitteen |
| [WordCount](../../extensibility/samples/WordCount) | Työkaluikkunan, jossa on tietokonteksti ja painike |

Koosta ne asennettua OpenDevelopia vastaan .NET 11 SDK:lla:

```bash
dotnet build extensibility/samples/Samples.slnx
```

Jos OpenDevelop ei ole oletussijainnissaan, aseta ensin `OPENDEVELOP_APP_PATH` osoittamaan sen suoritustiedostoon.
