# Git

OpenDevelop näyttää tiedostojesi Git-tilan. Siinä on myös kaksi näkymää säilöön:

- **[Git-muutokset](#stage-and-commit)** lisää muutoksesi indeksiin ja tekee niistä commitin.
- **[Git Workbench](#git-workbench)** näyttää kaikkien commitien kaavion ja käsittelee haaroja, tageja ja stash-kohteita.

Ne käyttävät tietokoneesi `git`-ohjelmaa asetuksineen, kirjautumisineen ja koukkuineen. Jos OpenDevelop ei löydä sitä, [aseta sen polku](#options).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Jos haluat seurata vaiheita IDE:ssä, käytä opastusta: [Säilytä versiot Gitillä](walkthroughs/use-git.md), [Yhdistä haaroja Gitissä](walkthroughs/git-branches.md), [Käytä GitHubia](walkthroughs/use-github.md).
<!-- /walkthroughs -->

## Mitä Projektit-paneeli näyttää {#what-the-projects-pad-shows}

Kun ratkaisun kansio on Git-säilö, muuttamasi tiedoston kuvakkeessa on pieni merkki **Projektit**-paneelissa.

![Muutettu tiedosto merkittynä Projektit-paneelissa](../../manual/images/git.png)

## Muutetut rivit editorissa {#changed-lines-in-the-editor}

Gitin seuraamassa tiedostossa koodin vasemmalla puolella olevassa marginaalissa oleva palkki merkitsee rivit, jotka poikkeavat viimeisimmästä commitista:

| Väri | Merkitys |
|---|---|
| Vihreä | Lisäämäsi rivit |
| Sininen | Muuttamasi rivit sekä poistamiesi rivien yläpuolinen rivi |
| Keltainen | Rivit, joita muutit tiedoston viimeisen tallennuksen jälkeen |

Muutetun rivin viereen lisätty rivi merkitään sinisellä osana muutosta. Palkit näkyvät myös tiedostossa, joka ei kuulu avoimeen ratkaisuun.

Palkin osoittamisen on tarkoitus näyttää näiden rivien viimeisin commitoitu versio ponnahdusikkunassa; tätä ei kokeiltu.

## Komennot {#commands}

Napsauta ratkaisua, projektia, kansiota tai tiedostoa **Projektit**-paneelissa hiiren kakkospainikkeella. Nämä komennot ovat valikon lopussa:

| Mitä haluat tehdä | Komento | Mitä avautuu |
|---|---|---|
| Tehdä muutoksistasi commitin | **Git-commit** | **Git-muutokset** |
| Nähdä, mikä muuttui | **Git-diff** | Tiedoston [vertailu](#compare-a-file) tai kansion osalta **Git-muutokset** |
| Lukea historiaa | **Näytä Git-loki** | Loki **Tuloste**-paneelissa |
| Nähdä säilön kaavion | **Näytä ikkunassa Git Workbench** | **Git Workbench** |

## Lisää indeksiin ja tee commit {#stage-and-commit}

Avaa **Näytä > Git-muutokset**. Paneeli on oikealla.

Versiosta 6.0.1 alkaen, jos ratkaisu tai avoin kansio ei ole Git-säilössä, valitse paneelista **Luo Git-säilö**. Se luo säilön kyseiseen kansioon, lisää .NET-projekteille tarkoitetun `.gitignore`-tiedoston, jos sellaista ei ole, eikä tee yhtään committia. Ensimmäinen haara nimetään Git-asetuksesi `init.defaultBranch` mukaan. Työtilan on oltava [luotettu](first-project.md#open-a-project-you-already-have).

1. Osoita tiedostoa ryhmässä **Not staged** ja valitse **Lisää indeksiin** tai luettelon yläpuolelta **Lisää kaikki indeksiin**.
2. Kirjoita commit-viesti.
3. Valitse **Tee commit** tai paina viestissä Ctrl+Enter.

Korjaa viimeisin commit valitsemalla ensin **Täydennä**. Jos viesti on tyhjä, OpenDevelop täyttää siihen viimeisimmän commitin viestin.

**Hylkää muutokset** heittää pois sen, mitä ei ole lisätty indeksiin. OpenDevelop kysyy kahdesti. Uudet tiedostot poistetaan. Tätä ei voi kumota.

Yläosan painikkeet tekevät fetch-, pull-, push- ja stash-toiminnot. **Pull**- tai **Push**-painikkeen numero kertoo, montako commitia odottaa.

Versiosta 6.0.1 alkaen paneeli näyttää commitin jälkeen sen tiivisteen ja aiheen. Säilössä, jolla ei ole etäsäilöä, **Fetch**, **Pull** ja **Push** näkyvät harmaina.

Tiedosto ilmestyy luetteloon heti, kun tallennat, luot, poistat tai nimeät sen uudelleen OpenDevelopissa.

## Vertaa tiedostoa {#compare-a-file}

Kaksoisnapsauta tiedostoa **Git-muutokset**-paneelissa tai commitin tiedoissa. Välilehti näyttää koko tiedoston ennen ja jälkeen vierekkäin. Alt+alanuoli ja Alt+ylänuoli siirtyvät seuraavaan ja edelliseen muutokseen.

![Git-muutokset oikealla ja Program.cs-tiedoston vertailu](../../manual/images/git-changes.png)

Commitoimattomista muutoksista ei tarvitse ottaa koko tiedostoa:

- **Yksi muutos:** käytä puolten välissä olevia painikkeita sen lisäämiseen indeksiin, poistamiseen indeksistä tai hylkäämiseen.
- **Joitakin rivejä:** valitse ne, napsauta hiiren kakkospainikkeella ja valitse **Lisää valitut rivit indeksiin**, **Poista valitut rivit indeksistä** tai **Hylkää valitut rivit**.

Tiedoston, joka ei ole UTF-8-tekstiä, voi lisätä indeksiin vain kokonaan.

## Git Workbench {#git-workbench}

Avaa **Näytä > Git Workbench**. Välilehti näyttää 300 uusinta commitia haaroineen, tageineen ja stash-kohteineen. **Lataa lisää** hakee vanhempia.

![Pienen säilön kaavio Git Workbenchissä](../../manual/images/git-workbench.png)

| Mitä haluat tehdä | Miten |
|---|---|
| Nähdä commitin ja sen tiedostot | Valitse se |
| Verrata kahta commitia | Valitse molemmat |
| Etsiä commitin | Kirjoita viesti, tekijä, haara, tagi tai tiiviste kohtaan **Etsi committeja** ja paina Enter. Haku katsoo vain ladattuja commiteja |
| Näyttää yhden haaran tai piilottaa etähaarat | Käytä työkalurivin haaraluetteloa ja asetusta **Näytä etähaarat** |
| Luoda haaran tai tagin, cherry-pickata, kumota, vaihtaa (check out) tai nollata (reset) | Napsauta commitia hiiren kakkospainikkeella |
| Vaihtaa haaraan, yhdistää, rebasata, pushata, nimetä uudelleen tai poistaa haaran | Napsauta sen nimeä kaaviossa hiiren kakkospainikkeella. Kaksoisnapsautus vaihtaa siihen |
| Käyttää tai pudottaa stash-kohteen | Napsauta sitä hiiren kakkospainikkeella |

OpenDevelop kysyy ennen kuin komento hävittää työtä, kirjoittaa commiteja uudelleen tai muuttaa etäsäilöä.

Jos avoimessa tiedostossa on tallentamatonta tekstiä, checkout ja hard reset kysyvät ensin. **Peruuta** säilyttää tekstin.

Jos säilössä on alimoduuleja, valitse jokin niistä säilöluettelosta.

### Näe, mitkä tagit on pushattu {#see-which-tags-are-pushed}

| Kaaviossa näkyy | Tagi |
|---|---|
| `v1.0 \| origin` | On etäsäilössä `origin` |
| `v1.0 \| ↑` | Ei ole missään etäsäilössä |
| `v1.0 \| origin ≠` | On `origin`-säilössä eri commitissa |
| `v1.0` | Ei tiedossa. Kysy etäsäilöltä valitsemalla **Päivitä** |

Kun pushaat haaran, OpenDevelop tarjoaa tageja, joita etäsäilössä ei ole, mutta ei valitse niitä: tagi voi käynnistää julkaisun. Pushaa tai poista yksittäinen tagi napsauttamalla sitä hiiren kakkospainikkeella.

## Ratkaise konflikteja {#resolve-conflicts}

Kun merge, rebase, cherry-pick tai revert pysähtyy konfliktiin, **Git-muutokset** avautuu ja näyttää painikkeet **Jatka** ja **Keskeytä**.

1. Kaksoisnapsauta tiedostoa, jossa on konflikti. Kaksi puolta ovat ylhäällä ja tulos alhaalla.
2. Valitse kullekin konfliktille tuloksen vasemmasta laidasta **Vasen**, **Oikea** tai **Molemmat** tai muokkaa tulosta. Alt+alanuoli siirtyy seuraavaan konfliktiin, Alt+ylänuoli edelliseen.
3. Kun **Konflikteja jäljellä** on 0, valitse **Merkitse ratkaistuksi**. Tämä tallentaa tiedoston, lisää sen indeksiin ja sulkee välilehden.
4. Kun kaikki tiedostot on ratkaistu, valitse **Jatka** kohdassa **Git-muutokset**. Mergen jälkeen tämä tekee merge-commitin.

![Kolme konfliktia tiedostossa Plant.cs, kunkin vieressä Vasen, Oikea ja Molemmat](../../manual/images/git-merge.png)

Ota koko tiedostosta toinen puoli napsauttamalla sitä **Git-muutokset**-paneelissa hiiren kakkospainikkeella ja valitsemalla **Käytä toista puolta**. Tämä on tapa myös kuville ja tiedostolle, jonka toinen puoli poisti.

**Keskeytä** palaa edeltävään tilaan. Ratkaisemasi konfliktit häviävät.

## Asetukset {#options}

Kohdassa **Työkalut > Asetukset > Git AddIn**:

| Asetus | Oletus |
|---|---|
| **Lisää uudet tiedostot Gitiin automaattisesti** | Päällä |
| **Poista poistetut tiedostot Gitistä automaattisesti** | Päällä |
| **Gitin polku (tyhjä: etsi se)** | Tyhjä |
| **Git Workbench: kerralla ladattavien commitien määrä** | 300 |
| **Git Workbench: ask the remotes for their tags when a repository is opened, to show which are pushed** | Päällä |

## Rajoitukset {#limits}

- Kansiossa, johon et [luota](workspace-trust.md), voit katsoa säilöä mutta et muuttaa sitä: `git` voi käynnistää ohjelmia, jotka säilö nimeää.
- Vuorovaikutteista rebasea ei ole, eikä etäsäilöjä voi lisätä tai muokata.
- [Verkkoversiossa](web.md) on myös nämä näkymät GitHubin säilöille. Siinä [ei ole koukkuja, SSH:ta eikä Git LFS:ää](web.md#git).

Kehittäjät kokeilivat näitä näkymiä Windowsissa ja macOS:ssä ja [konflikteja ratkaisevaa](#resolve-conflicts) välilehteä vain Windowsissa. En ole kokeillut niitä.

## Muu Git-työ {#other-git-work}

Kaikkeen muuhun avaa **Terminaali**-paneeli ja käytä siinä `git`-komentoa. **Git Workbench** näyttää tuloksen itsestään. Terminaali käynnistyy sen projektin kansiossa, jota napsautat hiiren kakkospainikkeella ja jolle valitset **Avaa terminaalissa**.

GitHubin säilön kloonaamisesta kerrotaan sivulla [GitHub](github.md).
