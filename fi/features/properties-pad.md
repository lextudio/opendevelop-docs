---
title: 'Ominaisuuseditorit WPF:lle ja Windows Formsille Windowsissa, macOS:ssä ja Linuxissa'
description: Aseta fontit, värit, liukuvärit, koot ja reunukset ilmaisessa OpenDevelop IDE:ssä kirjoittamatta arvoja käsin, WPF-ikkunoille ja Windows Forms -lomakkeille.
---

# Ominaisuuseditorit WPF:lle ja Windows Formsille

OpenDevelopin **Ominaisuudet**-paneeli näyttää, mitä voit muuttaa suunnittelunäkymässä valitsemassasi elementissä. Versiosta 6.0.0 alkaen fonteilla, väreillä ja asettelulla on siellä omat editorinsa. Ne näyttävät samalta WPF-ikkunassa ja Windows Forms -lomakkeessa.

## Mitä voit tehdä {#what-you-can-do}

- **Fontti:** valitse perhe, koko ja tyylit [yhdessä paikassa](../manual/designers.md#font-area).
- **Väri:** valitse väri tai kirjoita sen lukuarvot [ominaisuuden alla](../manual/designers.md#brush-area). Suunnittelunäkymä näyttää sen heti.
- **Liukuväri:** anna WPF-elementille monivärinen sivellin ja siirrä värejä palkissa.
- **Koko ja sijainti:** kirjoita molemmat luvut [yhdelle riville](../manual/designers.md#layout-area). WPF:ssä on sijainnin sijasta painikkeet tasaukselle.
- **Reunus ja täyte:** käytä kullekin sivulle omaa ruutua tai kirjoita yhteen ruutuun `8,4` kaikkien neljän asettamiseksi.
- **Tapahtumat:** kirjoita käsittelijän nimi tapahtuman viereen, niin suunnittelija [kirjoittaa metodin](../manual/designers.md#event-names).

Yksi **Kumoa** peruuttaa yhden muutoksen.

## Mitä koodillesi tapahtuu {#what-becomes-of-your-code}

Paneelilla ei ole omaa tiedostomuotoa. Muutos WPF-ikkunassa on XAML:n määrite tai elementti. Muutos lomakkeessa on rivi `InitializeComponent`-metodissa, kuten tämä nimetyllä värillä:

```csharp
ok.BackColor = System.Drawing.SystemColors.Highlight;
```

## Hyvä tietää {#good-to-know}

- Windows Formsissa tässä editorissa ei ole liukuvärejä eikä kuvia, koska sen värit ovat yksivärisiä.
- Microsoftin WPF:llä ja Windows Formsilla suunnittelunäkymä toimii vain Windowsissa. macOS:ssä ja Linuxissa projekti tarvitsee [OpenAvalonin](../ui-framework/migrating.md).
- Kokeilin näitä editoreita macOS:ssä Apple-sirulla version 6.0.0 testiversiolla. Käyttöohje kertoo, [mitä kokeiltiin ja mitä ei](../manual/designers.md#brush-area).

Katso myös [WPF-suunnittelija](wpf-designer.md) ja [Windows Forms -suunnittelija](windows-forms-designer.md). Seuraavaksi: [asenna OpenDevelop](../manual/installation.md).
