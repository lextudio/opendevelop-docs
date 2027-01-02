# Python

Python-apuohjelma lisää Python-tiedostoille ja -projekteille koodin täydennyksen, tarkistukset, suorittamisen, virheenkorjauksen ja testit.

> **Uusi ja esiversio.** Apuohjelma kuuluu [opendevelop-addins](https://github.com/lextudio/opendevelop-addins)-säilön julkaisuun `v6.0.2` ja toimii OpenDevelop 6.0.0:ssa ja uudemmissa. Asenna se **Apuohjelmien hallinnasta**, kuten [Ylimääräiset apuohjelmat](extra-addins.md) kuvaa.

## Mitä tarvitset {#what-you-need}

Apuohjelma ei sisällä Pythonia eikä sen työkaluja. Asenna ne itse:

- **Python.**
- **ty** täydennystä, tyyppitarkistuksia ja siirtymistä varten: `uv tool install ty`. Ilman sitä Python-tiedosto väritetään ja **Virheluettelo** kertoo, että ty tarvitaan.
- **Ruff** lint-korjauksia ja muotoilua varten. Ilman sitä ty toimii yksin, eikä mikään kerro, että Ruff puuttuu.
- **debugpy** virheenkorjausta varten, asennettuna siihen Pythoniin, joka suorittaa ohjelmasi: `python -m pip install debugpy`.
- **pytest** testejä varten.

OpenDevelop käyttää tiedostosi vieressä tai sen yläpuolella olevaa virtuaaliympäristöä (`.venv` tai `venv`) ja muuten `PATH`-muuttujan `python3`:a. Valitse toinen kohdassa **Työkalut > Asetukset > Python**.

## Suorita tiedosto ja korjaa sen virheitä {#run-and-debug-a-file}

Avaa `.py`-tiedosto ja valitse **Virheenkorjaus > Run Python File** suorittaaksesi sen päätteessä tai **Virheenkorjaus > Debug Python File** korjataksesi sen virheitä keskeytyskohtien, askeltamisen, **Kutsupino**-, **Paikalliset muuttujat**- ja **Tarkkailu**-paneelien avulla. Molemmat ovat myös editorin pikavalikossa.

**Virheenkorjaus > Attach to debugpy...** muodostaa yhteyden ohjelmaan, jonka käynnistit komennolla `python -m debugpy --listen 5678 app.py`.

Sivu **Työkalut > Asetukset > Python** sisältää tulkin, ohjelmasi argumentit, **Just My Code** -asetuksen, tulosteen kohteen sekä sen, asennetaanko projektin paketit, kun projekti avataan.

## Projektit {#projects}

Uusi projekti -ikkunassa on **Python Application** -malli. Se luo `.pyproj`-projektin, jossa on `main.py`. **F5** korjaa sen virheitä ja **Ctrl+F5** suorittaa sen. **Projekti**-valikossa **Create Python Environment** luo virtuaaliympäristön, ja **Select Python Interpreter** valitsee projektin tulkin.

## Testit {#tests}

**Yksikkötestit**-paneeli luettelee Python-projektien pytest-testit sekä kansioiden, joissa on pytest- tai Python-projektitiedosto. Katso [Yksikkötestaus](unit-testing.md).

## Mitä kokeiltiin {#what-was-tried}

Kehittäjät asensivat apuohjelman Apuohjelmien hallinnalla OpenDevelop 6.0.2:een Ubuntussa (ARM64). `.py`-tiedosto avautui väritettynä, ja ilman ty:tä **Virheluettelo** pyysi sitä. Täydennystä, virheenkorjausta, testejä ja `.pyproj`-mallia ei kokeiltu tässä julkaisussa. En ole kokeillut tätä apuohjelmaa.
