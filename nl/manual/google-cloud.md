# Google Cloud

De invoegtoepassing Google Cloud toont de status van het opdrachtregelprogramma van Google Cloud (`gcloud`), geeft een lijst van uw Cloud Run-services en hun logboeken en implementeert een project in Cloud Run. Het is een front-end voor `gcloud`: het bevat het niet en vraagt nooit om een wachtwoord of token en slaat die ook niet op.

> **Nieuw en preview.** De invoegtoepassing is onderdeel van release `v6.0.2` van [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) en werkt met OpenDevelop 6.0.0 en later. Installeer haar via **Beheer van invoegtoepassingen**, zoals [Extra invoegtoepassingen](extra-addins.md) beschrijft.

## Wat u eerst nodig hebt {#what-you-need-first}

- De [Google Cloud CLI](https://cloud.google.com/sdk/docs/install). De invoegtoepassing zoekt `gcloud` in `PATH` en in de gebruikelijke installatiemappen.
- Een Google Cloud-project waarvoor facturering is ingeschakeld, om services weer te geven of te implementeren. Cloud Run is een betaalde service, ook wanneer het gebruik binnen het gratis quotum blijft.
- Voor het implementeren: de **Cloud Run Admin API** ingeschakeld in dat project, en een project dat u als vertrouwde map hebt geopend.

## OpenDevelop vertellen waar gcloud staat {#tell-opendevelop-where-gcloud-is}

Als `gcloud` is geïnstalleerd op een plek waar de invoegtoepassing niet zoekt, kiest u het onder **Extra > Opties > Hulpprogramma's > Google Cloud**. De pagina toont wat de automatische zoekopdracht vindt. Laat het vak leeg om dat te gebruiken. Een bestand dat u kiest, wordt als enige gebruikt: als het niet bestaat, zegt het venster Google Cloud dat in plaats van een andere `gcloud` te gebruiken.

## Uw services bekijken {#look-at-your-services}

Met OpenDevelop 6.0.2 en eerder kan het venster een oude aanwijzing tonen wanneer u het voor het eerst opent. OpenDevelop 6.0.3 corrigeert dit.

1. Kies **Extra > Google Cloud...**. Het venster toont de versie van `gcloud`, het account, het project, de regio en of Application Default Credentials bestaan.
2. Als er geen account is, kiest u **Sign In (gcloud)...**. Dit voert `gcloud auth login` uit in het venster **Terminal**, en u meldt zich in de browser aan zoals `gcloud` vraagt.
3. De lijst toont de Cloud Run-services van het project. Selecteer er een om de URL, gereedheid en laatste revisie te zien, en gebruik **Logs** om de nieuwste logboekregels in het venster **Uitvoer** af te drukken, of **Copy URL**.

Wanneer `gcloud` een fout meldt, zoals een ontbrekende machtiging of een API die niet is ingeschakeld, toont het venster het bericht onderaan.

## Een project implementeren {#deploy-a-project}

Selecteer een project in het venster **Projecten** en kies **Extra > Deploy to Cloud Run...**. De invoegtoepassing vraagt om een servicenaam en een regio, toont de exacte opdracht `gcloud run deploy` en voert deze na uw bevestiging uit in het venster **Terminal**. Beantwoord daar de eigen vragen van `gcloud`, zoals of niet-geverifieerde aanvragen zijn toegestaan. De invoegtoepassing ziet het resultaat niet: kies daarna **Vernieuwen** in het venster Google Cloud.

Er is ook een projectsjabloon **Cloud Run Web** voor een minimale ASP.NET Core-API die luistert op de poort die Cloud Run opgeeft.

## Wat is uitgeprobeerd {#what-was-tried}

Het venster, de lijst met services, de logboeken en de foutregel zijn uitgeprobeerd in OpenDevelop 6.0 op macOS met een vervanging voor `gcloud` die vaste antwoorden geeft. Het ontleden van de echte uitvoer van `gcloud` 596.0.0 is gecontroleerd tegen een echte `gcloud`, aangemeld bij een project, en een echte Cloud Run-service is vermeld en de logboeken ervan zijn gelezen met dezelfde opdrachten. **Deploy to Cloud Run...** is niet vanuit de IDE tegen Google Cloud uitgevoerd. Windows en Linux zijn niet uitgeprobeerd.
