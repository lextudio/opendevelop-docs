---
layout: home
pageClass: openavalon-page
title: 'OpenAvalon: tuttu WPF, lisää mahdollisuuksia'
titleTemplate: false
description: Rakenna .NET-sovelluksia tutulla WPF-ohjelmointimallilla työpöydälle, mobiililaitteille ja verkkoon.
hero:
  name: OpenAvalon
  text: Tuttu WPF. Lisää mahdollisuuksia.
  tagline: Yksi tuttu ohjelmointimalli työpöydällä, mobiililaitteissa ja verkossa. LeXtudion ylläpitämä avoimen lähdekoodin WPF- ja Windows Forms -jakelu.
  image:
    src: /openavalon/mark.svg
    alt: OpenAvalon-tunnus
  actions:
    - theme: brand
      text: Hae paketit
      link: /fi/ui-framework/use-openavalon
    - theme: alt
      text: Tutustu lähdekoodiin
      link: https://github.com/lextudio/openavalon
    - theme: alt
      text: Tutustu OpenAvaloniin
      link: /fi/openavalon/introducing
features:
  - title: Tuttu WPF
    details: Työskentele XAML:n, ohjausobjektien, asettelujen, tyylien ja tietojen sidonnan kanssa tutussa .NET-sovellusmallissa.
  - title: Alustojen yli
    details: Tutustu Windowsiin, macOS:ään, Linuxiin, iOS:ään, Androidiin ja WebAssemblyyn yhteensovitetulla pakettijoukolla.
  - title: XAML koontiaikana
    details: XAML-lähdekoodigeneraattori luo koodin koontiaikana ja tarjoaa tyypitetyt sidontapolut.
  - title: NativeAOT
    details: Käännä tuetut sovelluspolut etukäteen ja tutki natiivia käyttöönottoa.
  - title: Tehty oikeisiin sovelluksiin
    details: OpenDevelop käyttää OpenAvalonia tuodakseen WPF-pohjaisen IDE:nsä Windowsille, macOS:lle ja Linuxille.
    link: /fi/openavalon/showcase
    linkText: Katso esittelysivu
  - title: Avoin kehitys
    details: OpenAvalon rakentuu Microsoftin avoimen lähdekoodin WPF:n ja Windows Formsin sekä LibreWPF:n, LibreWinFormsin ja ProGPU:n varaan. LeXtudio ylläpitää sitä ja lisää omaa suunnittelutyötään ja korjauksiaan.
---

## Esittely {#showcase}

**OpenDevelop** on kokonainen IDE C#:lle ja .NETille, ja siinä on visuaaliset suunnittelijat, virheenkorjain ja terminaali. Se kasvoi SharpDevelopista, joka toimi vain Windowsissa. OpenAvalonin kanssa se toimii Windowsissa, macOS:ssä ja Linuxissa.

[![OpenDevelop ja sen WPF-suunnittelija](../../manual/images/designer.png)](/fi/openavalon/showcase#opendevelop)

**Rehosted Workflow Designer**, vuodelta 2014 oleva .NET Frameworkin WPF-ohjelma, toimii nyt myös Linuxissa ja macOS:ssä.

[![Rehosted Workflow Designer pysäytettynä keskeytyskohtaan vuokaaviossa](/openavalon/showcase/rehosted-workflow-designer.png)](/fi/openavalon/showcase#rehosted-workflow-designer)

*Kuva: Andrei Oros.*

[Lisää näistä sovelluksista](/fi/openavalon/showcase)

## Aloita tutustuminen {#start-exploring}

OpenAvalon-paketit ovat esiversiojulkaisuja nuget.orgissa. Ominaisuudet ja sovellusten yhteensopivuus vaihtelevat alustoittain. Aloita [paketti-oppaasta](/fi/ui-framework/use-openavalon), lue [esittely](/fi/openavalon/introducing), selaa [esimerkkejä](https://github.com/lextudio/openavalon/tree/main/samples) ja katso [alustojen yksityiskohdat](/fi/ui-framework/openavalon) ennen kuin valitset käyttöönoton kohteen.

## Yksi näkymä, monta paikkaa {#one-view-many-places}

OpenAvalon vie WPF:n sovellusmallin yhtä työpöytää pidemmälle. Sen SDK kokoaa kehyksen, natiivit alustaisännät ja grafiikkakomponentit yhteensovitetuksi julkaisuksi. [Tutustu esimerkkisovelluksiin](https://github.com/lextudio/openavalon/tree/main/samples).

![OpenAvalonin hyvinvointiesittely käynnissä macOS:ssä, iOS:ssä, Androidissa ja verkossa](/openavalon/poster-preview184.png)

Nämä ovat kaappauksia samasta hyvinvointiesittelystä aiemmasta OpenAvalonin esiversiosta. Selainkuva käyttää WebGPU:ta. Koontinäyttö käyttää esittelytietoja eikä anna lääketieteellisiä neuvoja. Se on mukautettu monialustaisesta XsgApp-esimerkistä.

OpenAvalon ei ole sidoksissa Microsoftiin eikä Microsoftin hyväksymä.
