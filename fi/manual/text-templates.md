# Tekstimallit (T4)

T4-malli on `.tt`-päätteinen tiedosto, joka kirjoittaa toisen tiedoston: luokan, vakioluettelon, tekstitiedoston. **Text Templating** -apuohjelma suorittaa tällaisia malleja OpenDevelopissa. Suorita ratkaisun kaikki mallit komennolla **Työkalut > Käsittele T4-mallit...**

Näitä vaiheita kokeiltiin macOS:ssä (Apple-siru) Console App -projektilla version 6.0.0 testiversiossa. En kokeillut versiota 5.9.8.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Jos haluat seurata vaiheita IDE:ssä, käytä opastusta: [Luo koodia mallilla](walkthroughs/text-templates.md).
<!-- /walkthroughs -->

## Määritä malli {#set-up-a-template}

Komento suorittaa vain mallit, joiden projektikohde nimeää generaattorin. Saat tällaisen mallin napsauttamalla projektia **Projektit**-paneelissa hiiren kakkospainikkeella, valitsemalla **Lisää > Uusi kohde** ja sitten **Text Template (.tt)**. OpenDevelop kirjoittaa silloin generaattorin projektitiedostoon. Ohjelmakoodin mukaan **Lisää > Uusi tiedosto** ei tee niin. En ole kokeillut kumpaakaan.

Kirjoitin rivit itse, kuten Visual Studio ne kirjoittaa:

```xml
<ItemGroup>
  <None Update="Hello.tt">
    <Generator>TextTemplatingFileGenerator</Generator>
    <LastGenOutput>Hello.txt</LastGenOutput>
  </None>
</ItemGroup>
```

Ilman `Generator`-elementtiä komento ohittaa mallin, ja **Tuloste**-paneeli ilmoittaa, ettei mallilla ole mukautettua työkalua. Generaattorit ovat `TextTemplatingFileGenerator`, joka suorittaa mallin, ja `TextTemplatingFilePreprocessor`, joka kirjoittaa luokan (katso alla).

Testissä `.tt`- ja `.ttinclude`-tiedostoja ei lueteltu Projektit-paneelissa, joten avaa ne komennolla **Tiedosto > Avaa**.

Versiosta 6.0.1 alkaen mallin `$(TargetDir)` ja `$(TargetPath)` osoittavat projektin koontitulokseen.

## Suorita malli {#run-a-template}

Malli `Hello.tt` oli:

```
<#@ template language="C#" #>
<#@ output extension=".txt" #>
<# for (int i = 1; i <= 3; i++) { #>
Line <#= i #>
<# } #>
```

Koostin projektin kerran ja valitsin sitten **Työkalut > Käsittele T4-mallit...** Tiedosto `Hello.txt` ilmestyi mallin viereen riveinä `Line 1`, `Line 2` ja `Line 3`. Lokitekstissä, jonka OpenDevelop kirjoittaa konsoliinsa, ei ollut virhettä. Tulostiedosto alkaa tavujärjestysmerkillä (BOM).

Huomioita testistä:

- Tulostiedoston pääte tulee `output`-direktiivistä. Malli ilman tätä direktiiviä kirjoitti `.cs`-tiedoston, C#-projektin kooditiedoston päätteellä.
- Kun malli kirjoitti `.cs`-tiedoston, OpenDevelop lisäsi sen projektitiedostoon `Compile`-kohteena, jonka `DependentUpon` on malli ja jonka `AutoGen` on `True`, ja tiedosto näkyi Projektit-paneelissa.
- `.ttinclude`-tiedosto luettiin direktiivillä `<#@ include file="Common.ttinclude" #>`, ja siinä oleva luokkaominaisuuslohko (`<#+ ... #>`) toimi: sisällytetystä tiedostosta tullut arvo näkyi tulosteessa.
- Mallin rungossa oleva teksti `$(ProjectName)` kirjoitettiin sellaisenaan. Ohjelmakoodin mukaan projektin ja ratkaisun paikkamerkit, kuten `$(ProjectDir)`, korvataan direktiivien poluissa; kokeilin vain tekstitapausta.

## Mallin tallentaminen {#saving-a-template}

Avasin `Hello.tt`:n, muutin `v1`:n muotoon `v2` ja tallensin tiedoston. `Hello.txt` sisälsi sen jälkeen `v2`:n ilman, että suoritin komennon uudelleen.

## Luo ajon aikana toimiva luokka {#generate-a-class-that-runs-at-run-time}

Generaattorilla `TextTemplatingFilePreprocessor` tulos ei ole teksti vaan C#-luokka. Mallista `Pre.tt` se kirjoitti tiedoston `Pre.cs`, jossa ovat nimiavaruus `T4Demo` ja luokka `Pre`, metodi `TransformText()` ja kantaluokka `PreBase`. En kääntänyt ohjelmaa, joka kutsuu sitä.

## Virheet mallissa {#errors-in-a-template}

Malli, jossa on syntaksivirhe (`<# int x = ; #>` rivillä 2), ei kirjoita tulostiedostoa. Mallin tallentaminen lisäsi **Virheluetteloon** merkinnän: "Invalid expression term ';'", tiedosto `Broken.tt`, rivi 2 ja sarake 10. **Tuloste**-paneelin **Mukautettu työkalu** -luokassa oli sama viesti rivin "Custom tool 'TextTemplatingFileGenerator' failed for" ja mallin polun jälkeen.

Kun virhe oli sisällytetyssä tiedostossa (`<#@ include file="Common.ttinclude" #>`), merkintä nimesi tiedoston `Common.ttinclude` ja sen rivin. Kun korjasin virheen ja tallensin mallin uudelleen, merkintä katosi ja tulostiedosto kirjoitettiin.

## Ei kokeiltu {#not-tried}

- Windows ja Linux.
- Uusi kohde -ikkunan malli **Text Template (.tt)** sekä Projektit-paneelin hiiren kakkospainikkeen komennot mallille.
- Visual Basicin mallit sekä direktiivit `assembly` ja `parameter`.
- Malli muussa projektissa kuin Console Appissa.
