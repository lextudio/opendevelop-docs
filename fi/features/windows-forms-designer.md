---
title: 'Windows Forms -suunnittelija Windowsille, macOS:lle ja Linuxille'
description: Ilmainen, avoimen lähdekoodin visuaalinen Windows Forms -suunnittelija, joka toimii myös macOS:ssä ja Linuxissa. Vedä ohjausobjekteja lomakkeelle ja pidä koodi Designer.cs-tiedostossa.
---

# Windows Forms -suunnittelija Windowsille, macOS:lle ja Linuxille

OpenDevelopissa on visuaalinen suunnittelija Windows Formsille. Se lukee ja kirjoittaa lomakkeen `.Designer.cs`-tiedostoa, joten omaa tiedostomuotoa ei ole.

![Lomake suunnittelijassa: uusi painike valittuna ominaisuuksineen](../../manual/images/designer-properties.png)

## Mitä voit tehdä {#what-you-can-do}

- Vedä ohjausobjekteja **Työkalupakki**-paneelista lomakkeelle.
- Muuta niitä **Ominaisuudet**-paneelissa; jokaisesta muutoksesta tulee koodirivi metodiin `InitializeComponent`.
- Lisää tapahtumankäsittelijöitä tapahtumaluettelosta.
- Aseta fontti, sen koko ja tyylit yhdessä paikassa.
- Valitse kuva projektin resursseista. Lomake näyttää sen ilman koontia.
- Siirrä ja liitä ohjausobjekteja säilöjen ja lomakkeiden välillä.
- Aseta teksti, jonka `ToolTip` tai `ErrorProvider` antaa ohjausobjektille.

Käyttöohjeen kohta [Visuaaliset suunnittelijat](../manual/designers.md#windows-forms) sisältää vaiheet ja kertoo, mitä kokeiltiin missäkin järjestelmässä.

## macOS:ssä ja Linuxissa {#on-macos-and-linux}

Microsoftin Windows Forms toimii vain Windowsissa. macOS:ssä ja Linuxissa suunnittelija tarvitsee projektin, joka käyttää OpenAvalonia, avoimen lähdekoodin kehystä, joka suorittaa Windows Formsia niissä. Monissa ohjelmissa se on yksi rivi projektitiedostossa. Katso [Windows Forms -ohjelman siirtäminen](../ui-framework/migrating.md#windows-forms), jossa luetellaan myös, mikä vaatii lisätyötä.

![Esimerkkiohjelman lomake suunnittelunäkymässä macOS:ssä](../../ui-framework/images/winforms-after.png)

## Hyvä tietää {#good-to-know}

Muutos koskee vain omia lauseitaan, siinä järjestyksessä, jossa Visual Studio kirjoittaa ne. Tee työstäsi commit ennen kuin kokeilet sitä olemassa olevaan lomakkeeseen.

Seuraavaksi: [asenna OpenDevelop](../manual/installation.md).
