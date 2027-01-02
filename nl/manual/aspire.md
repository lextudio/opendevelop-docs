# Aspire

[Aspire](https://aspire.dev/) start een reeks services vanuit één C#-project, de **AppHost**. De Aspire-invoegtoepassing maakt zulke apps en voert ze uit vanuit OpenDevelop, met uw eigen opdrachtregelprogramma `aspire`.

> **Nieuw en preview.** De invoegtoepassing is onderdeel van release `v6.0.2` van [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) en werkt met OpenDevelop 6.0.0 en later. Installeer haar via **Beheer van invoegtoepassingen**, zoals [Extra invoegtoepassingen](extra-addins.md) beschrijft.

## Wat u nodig hebt {#what-you-need}

- De **Aspire CLI**. Zie [hoe u deze installeert](https://aspire.dev/get-started/install-cli/). Ik heb versie 17.0.2 gebruikt.
- De .NET SDK.
- Docker of Podman alleen voor resources die in containers draaien, zoals een Redis-cache.

OpenDevelop zoekt `aspire` in het pad van **Extra > Opties > Hulpprogramma's > Aspire**, daarna in de variabele `OD_ASPIRE`, en daarna in `PATH` en de gebruikelijke installatiemappen. De CLI gebruikt de .NET SDK die u in **Extra > Opties > .NET SDK** hebt gekozen. In een map die u niet vertrouwt, worden **Add Aspire Support**, **Uitvoeren** en **Add an Integration** niet uitgevoerd.

## Beginnen met Aspire {#start-with-aspire}

**Een nieuwe app.** Kies **Bestand > New Aspire App...**, of dezelfde knop in het Aspire-venster. Geef een map en een naam op. OpenDevelop maakt de starteroplossing van Aspire (een AppHost, service defaults, een webfront-end en een API), opent deze en maakt de AppHost het startproject. De eerste keer worden ook de sjablonen gedownload.

**Een bestaande oplossing.** Kies **Add Aspire Support...** in het contextmenu van de oplossing of van een webproject en selecteer de projecten die Aspire start. Een nieuw AppHost-project wordt aan de oplossing toegevoegd en wordt het startproject. Als de oplossing al een AppHost heeft, worden de projecten daaraan toegevoegd. Uw serviceprojecten worden niet gewijzigd. Gebruik zelf `WithReference` in de broncode van de AppHost om de ene service met de andere te verbinden.

## Uitvoeren met F5 {#run-with-f5}

Met de AppHost als startproject start **F5** de AppHost en de .NET-services ervan vanuit de IDE, zonder de opdracht `aspire`. Containers en andere programma’s worden nog steeds door Aspire gestart.

- De debugger koppelt vanaf de start van het programma aan elke service met een onderbrekingspunt, of die een bibliotheek met een onderbrekingspunt gebruikt. Hij debugt de AppHost als die een onderbrekingspunt heeft. Zonder onderbrekingspunt wordt niets gedebugd, en het Aspire-venster zegt dat.
- Als u slechts één project wilt debuggen, klikt u er met de rechtermuisknop op in het Aspire-venster en kiest u **Debug This Project on F5**.
- Zie [Meerdere programma’s debuggen](debugging.md#debug-several-programs) wanneer meer dan één programma wordt gedebugd.
- **Ctrl+F5** voert alles uit zonder de debugger. **Shift+F5** stopt de AppHost en elke service.
- Een service buiten de oplossing, of een enkel C#-bestand, wordt uitgevoerd maar niet gedebugd.
- De browser wordt niet vanzelf geopend. Gebruik **Open the Aspire Dashboard** in het Aspire-venster.
- De uitvoer van de AppHost staat in het venster Uitvoer, categorie **Aspire**. Als u de AppHost debugt, bevat de uitvoer Foutopsporing deze ook, met het aanmeldingstoken van het dashboard. Verwijder het token voordat u die uitvoer deelt.

## Het Aspire-venster {#the-aspire-window}

Open het met **Extra > Aspire...**. De regel onder de werkbalk toont de CLI-versie, de AppHost en of deze draait.

| Knop of menu-item | Wat het doet |
|---|---|
| **Uitvoeren** | Voert `aspire run` uit in de Terminal. De lijst toont daarna de resources met hun status, gezondheid en eindpunten. |
| **Stoppen** | Stopt de AppHost en de resources ervan. |
| **Attach the Debugger** | Koppelt aan het geselecteerde .NET-project. Onderbrekingspunten werken vanaf dat moment, niet vanaf de start van het programma. |
| **Follow the Selected Resource's Logs** | Opent een tabblad Terminal met de logboeken. |
| **Add an Integration** | Voert `aspire add` uit in de Terminal. |
| **Check Environment** | Voert `aspire doctor` uit en toont het resultaat in een bericht. |
| **Open the Aspire Dashboard** | Opent het dashboard in uw browser. |

Via het contextmenu van een resource kunt u deze ook in de browser openen en starten, stoppen, opnieuw starten of opnieuw bouwen.

## Het HTTPS-ontwikkelcertificaat {#the-https-development-certificate}

**Uitvoeren** verandert nooit wat uw computer vertrouwt. Als de Terminal meldt dat het HTTPS-ontwikkelcertificaat niet wordt vertrouwd en u het wilt vertrouwen, voert u dit zelf uit. Uw systeem vraagt om uw wachtwoord.

```bash
aspire certs trust
```

## Geheimen {#secrets}

De opdracht `aspire describe` toont de volledige omgeving van elke resource, inclusief geheimen. Lees de uitvoer voordat u die in een foutrapport kopieert.

## Wat is uitgeprobeerd {#what-was-tried}

Op macOS met Apple silicon, een testversie van 6.0.0 en Aspire CLI 17.0.2, zonder containerruntime, via de automatisering van de IDE. De controles staan in `tests/check-aspire.py`.

- **Add Aspire Support** op een oplossing met twee webprojecten, **Uitvoeren**, de debugger koppelen en stoppen op een onderbrekingspunt, en **Stoppen**.
- **Bestand > New Aspire App**, uitgevoerd als opdracht en niet met de muis aangeklikt.
- **Follow Logs** en **Add an Integration** openden hun tabbladen Terminal. Ik heb de logboeken niet gelezen en geen integratie toegevoegd.

Met een latere testversie is ook F5 met een onderbrekingspunt in elk van twee services uitgeprobeerd: beide werden gedebugd en stopten op hun regel, en **Stoppen** beëindigde ze. De rest van [Uitvoeren met F5](#run-with-f5) is niet uitgeprobeerd.

Niet uitgeprobeerd: de knop voor een nieuwe app, het menu van een enkel project, de knoppen voor het dashboard en de eindpunten, het resultaat van **Check Environment**, afzonderlijke resources starten en stoppen, de optiepagina, resources in containers, Windows en Linux.
