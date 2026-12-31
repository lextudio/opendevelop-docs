---
title: 'WPF-suunnittelija Windowsille, macOS:lle ja Linuxille'
description: Ilmainen, avoimen lähdekoodin visuaalinen WPF-suunnittelija, joka toimii myös macOS:ssä ja Linuxissa. Vedä ohjausobjekteja, aseta ominaisuudet ja tapahtumat ja pidä XAML siistinä.
---

# WPF-suunnittelija Windowsille, macOS:lle ja Linuxille

OpenDevelopissa on visuaalinen suunnittelija WPF-ikkunoille. Kuva ja XAML ovat vierekkäin, ja muutos suunnittelijassa on muutos XAML-tiedostoon.

![WPF-ikkuna suunnittelijassa, vieressä Työkalupakki-paneeli](../../manual/images/designer-tools.png)

## Mitä voit tehdä {#what-you-can-do}

- Vedä ohjausobjekteja **Työkalupakki**-paneelista ikkunaan.
- Kirjoita XAML:ää ja näe, miten suunnittelunäkymä [seuraa kirjoittaessasi](../manual/designers.md#live-design).
- Valitse elementti kuvasta tai **Jäsennys**-paneelista ja muuta sitä **Ominaisuudet**-paneelissa.
- Lisää tapahtumankäsittelijä: suunnittelija kirjoittaa määritteen XAML:ään ja tyhjän metodin koodiin. Tämä toimii C#:ssa, Visual Basicissa ja F#:ssa.
- Näe muutos käynnissä olevassa ohjelmassa XAML Hot Reload -toiminnolla.

Käyttöohjeen kohta [Visuaaliset suunnittelijat](../manual/designers.md) sisältää vaiheet.

## Mitkä projektit toimivat missäkin {#which-projects-work-where}

| Projektisi käyttää | Windows | macOS ja Linux |
|---|---|---|
| Microsoftin WPF:ää | Microsoftin WPF piirtää sen itse | Ei piirretä: Microsoftin WPF toimii vain Windowsissa |
| [OpenAvalonia](../ui-framework/README.md) | Kyllä | Kyllä |

OpenAvalon on avoimen lähdekoodin kehys, joka suorittaa WPF-ohjelmia kaikissa kolmessa järjestelmässä. Monissa ohjelmissa muutos on projektitiedoston ensimmäinen rivi, ja XAML- ja C#-tiedostot pysyvät ennallaan. [WPF-ohjelman siirtäminen](../ui-framework/migrating.md) näyttää sen esimerkin avulla ja luettelee, mikä vaatii lisätyötä.

![Sama ikkuna suunnittelunäkymässä macOS:ssä muutoksen jälkeen](../../ui-framework/images/wpf-after.png)

## Kysymyksiä {#questions}

### Onko suunnittelija ilmainen? {#is-the-designer-free}

Kyllä. OpenDevelopilla on MIT-lisenssi, joka koskee myös kaupallista työtä.

### Voinko suunnitella WPF-ikkunan Macilla? {#can-i-design-a-wpf-window-on-a-mac}

Kyllä, jos projekti käyttää OpenAvalonia. [Ensimmäinen OpenAvalon-ohjelmasi](../ui-framework/first-program.md) alkaa tyhjästä.

Seuraavaksi: [asenna OpenDevelop](../manual/installation.md).
