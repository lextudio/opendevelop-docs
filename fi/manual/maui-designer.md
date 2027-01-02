# .NET MAUI -suunnittelija

.NET MAUI -suunnittelija näyttää MAUI-sivun kuvana, jota voit muuttaa, macOS:ssä, Windowsissa ja Linuxissa.

> **Uusi ja esiversio.** Apuohjelma kuuluu [opendevelop-addins](https://github.com/lextudio/opendevelop-addins)-säilön julkaisuun `v6.0.2` ja toimii OpenDevelop 6.0.0:ssa ja uudemmissa. Asenna se **Apuohjelmien hallinnasta**, kuten [Ylimääräiset apuohjelmat](extra-addins.md) kuvaa. Sivut piirtävät ohjelmat ovat erillisiä GPL 3.0 -lisensoituja ohjelmia; paketti ilmoittaa niiden lähdekoodin.

## Mitä tarvitset {#what-you-need}

- **macOS:** ei mitään muuta.
- **Windows:** [Windows App Runtime](https://learn.microsoft.com/windows/apps/windows-app-sdk/downloads) 1.8.
- **Linux:** GTK 4.12 tai uudempi.

Ilman Windows App Runtimea tai GTK:ta voit muokata sivun XAMLia, mutta sivua ei piirretä.

## Suunnittele sivu {#design-a-page}

Avaa MAUI-sivun `.xaml`-tiedosto ja valitse **Suunnittelu**-näkymä.

- Valitse elementti napsauttamalla sitä. **Ominaisuudet**-paneeli ja **Document Outline** seuraavat valintaa.
- Vedä elementti **Työkalupakki**-paneelista sivulle.
- Siirrä elementtiä vetämällä sitä. Muuta sen kokoa vetämällä kahvasta. Pinoasettelussa siirtäminen muuttaa järjestystä.
- Poistaminen, leikkaaminen, kopioiminen, liittäminen ja kumoaminen toimivat näppäimillä ja pikavalikosta.
- Muuta tekstiä paikallaan kaksoisnapsauttamalla sitä.
- Kuvan yläpuolella olevassa luettelossa ovat puhelimen, tabletin ja tietokoneen koot sekä vaalea ja tumma teema.

Jokainen muutos kirjoitetaan sivun XAMLiin.

## Tunnetut ongelmat {#known-issues}

- Kun kuva ja XAML ovat vierekkäin, XAML näyttää muutoksen vasta, kun napsautat sitä. Muutos ei katoa.
- MAUI XAMLissa ei ole koodin täydennystä.
- Esikatseluja Android-emulaattorissa ja iOS Simulatorissa ei ole mukana.
- Kahdella näytöllä, joiden skaalaus on erilainen, kuva voi näyttää toisella pehmeältä.

## Mitä kokeiltiin {#what-was-tried}

Kehittäjät asensivat apuohjelman Apuohjelmien hallinnalla OpenDevelop 6.0.2:een Ubuntussa (ARM64). Sivu piirrettiin GTK:lla, painike valittiin, sen tekstiä muutettiin ja tiedosto tallennettiin. Windowsissa he valitsivat, siirsivät ja muuttivat painikkeen kokoa hiirellä sekä kumosivat muutoksen juuri ennen julkaisua tehdyllä koonnilla. macOS:ssä he kokeilivat aiempaa koontia OpenDevelop 6.0.1:ssä. En ole kokeillut tätä apuohjelmaa.
