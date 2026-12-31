# DevFlow

DevFlow antaa ohjelman tai komentosarjan tarkastella käynnissä olevaa työpöytäsovellusta ja käyttää sitä: lukea sen ohjausobjektien puun, ottaa näyttökuvan, napsauttaa, kirjoittaa ja kutsua funktioita, joita sovellus tarjoaa tätä varten. OpenDevelop testaa sillä itseään, ja se voi tehdä saman omalle sovelluksellesi.

## Miten se toimii {#how-it-works}

Sovellus, jossa on DevFlow-**agentti**, käynnistää pienen verkkopalvelimen paikallisella koneella. Palvelin vastaa HTTP-pyyntöihin JSON-muodossa. Sitä voi sitten käyttää mikä tahansa, joka osaa lähettää HTTP-pyyntöjä: komentotulkin komentosarja, testi tai tekoälyä käyttävä koodausavustaja. Palvelin kuuntelee osoitetta `localhost`; sitä ei ole tarkoitettu tavoitettavaksi muilta tietokoneilta.

Osat ovat:

| Osa | Mitä se tekee |
|---|---|
| Agentti | NuGet-paketti, jonka lisäät sovellukseesi. Se sisältää verkkopalvelimen ja tuntee käyttöliittymäkehyksesi. |
| HTTP-rajapinta | Pyynnöt, joihin agentti vastaa. Katso [HTTP-rajapinta](http-api.md). |
| Mukautetut toiminnot | Oman koodisi funktiot, jotka merkitset niin, että kutsuja voi kutsua niitä nimellä. |
| Ajuri | HTTP-rajapinnan .NET-asiakaskirjasto. |
| Komentorivityökalut | `devflow`-komento, joka käärii rajapinnan. Jokaisella käyttöliittymäkehyksellä on oma työkalunsa. |
| Tarkastin ja välittäjä | Selainnäkymä käynnissä olevaan sovellukseen sekä taustapalvelu, joka etsii koneella olevat agentit. |

Sivut kertovat jokaisesta pyynnöstä, suoritettiinko se niitä varten. Komentorivityökaluja, tarkastinta ja välittäjää ei kokeiltu lainkaan.

## Agentit {#the-agents}

Jokaiselle käyttöliittymäkehykselle on yksi agenttipaketti. Lähdekoodi on [ui-labs-säilössä](https://github.com/lextudio/ui-labs).

| Paketti | Mihin |
|---|---|
| `LeXtudio.DevFlow.Agent.WPF` | Microsoft WPF |
| `LeXtudio.DevFlow.Agent.WinForms` | Microsoft Windows Forms |
| `LeXtudio.DevFlow.Agent.Wpf.OpenAvalon` | OpenAvalon (WPF) |
| `LeXtudio.DevFlow.Agent.WinForms.OpenAvalon` | OpenAvalon (Windows Forms) |
| `LeXtudio.DevFlow.Agent.Uno` | Uno Platform ja WinUI 3 |
| `LeXtudio.DevFlow.Agent.MewUI` | MewUI |
| `LeXtudio.DevFlow.Agent.Jalium` | Jalium |

Ne kaikki vastaavat samoihin pyyntöihin, joten yhden kanssa toimiva komentosarja toimii muidenkin kanssa.

## Mistä jatkaa {#where-to-go-next}

- [Lisää DevFlow sovellukseesi](add-to-your-app.md): paketti, kolme koodiriviä ja ensimmäinen pyyntö.
- [HTTP-rajapinta](http-api.md): kaikki pyynnöt ja varaus, jonka kutsuja tarvitsee ennen kuin se muuttaa mitään.
- [Automatisoi OpenDevelopia](opendevelop.md): käynnistä IDE komentosarjaa varten ja käytä sen tarjoamia toimintoja.
