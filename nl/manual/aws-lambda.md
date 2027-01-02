# AWS Lambda

De invoegtoepassing AWS Lambda toont de status van het AWS-opdrachtregelprogramma (`aws`), geeft een lijst van uw Lambda-functies en hun logboeken en implementeert een project in Lambda. Het is een front-end voor `aws` en voor `dotnet lambda`: het bevat geen van beide en vraagt nooit om een wachtwoord, sleutel of token en slaat die ook niet op.

> **Nieuw en preview.** De invoegtoepassing is onderdeel van release `v6.0.2` van [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) en werkt met OpenDevelop 6.0.0 en later. Installeer haar via **Beheer van invoegtoepassingen**, zoals [Extra invoegtoepassingen](extra-addins.md) beschrijft.

## Wat u eerst nodig hebt {#what-you-need-first}

- De [AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html), aangemeld (bijvoorbeeld met `aws sso login`) en met een standaardregio. De invoegtoepassing zoekt `aws` in `PATH` en in de gebruikelijke installatiemappen.
- Voor het implementeren: het globale hulpprogramma **Amazon.Lambda.Tools** (`dotnet tool install -g Amazon.Lambda.Tools`), een bestaande IAM-rol voor de functie en een project dat u als vertrouwde map hebt geopend. Lambda is een betaalde service, ook wanneer het gebruik binnen het gratis quotum blijft.

## OpenDevelop vertellen waar aws staat {#tell-opendevelop-where-aws-is}

Als `aws` is geïnstalleerd op een plek waar de invoegtoepassing niet zoekt, kiest u het onder **Extra > Opties > Hulpprogramma's > AWS Lambda**. De pagina toont wat de automatische zoekopdracht vindt. Een bestand dat u kiest, wordt als enige gebruikt: als het niet bestaat, zegt het venster dat.

## Uw functies bekijken {#look-at-your-functions}

1. Kies **Extra > AWS Lambda...**. Het venster toont de versie van `aws`, het account, de regio en als wie u bent aangemeld.
2. Als er geen identiteit is, kiest u **Sign In (SSO)...**. Dit voert `aws sso login` uit in het venster **Terminal**.
3. De lijst toont de Lambda-functies van de regio. Selecteer er een om de runtime, status, geheugen en ARN te zien, gebruik **Logs** om het laatste uur van het logboek in het venster **Uitvoer** af te drukken, of **Copy ARN**.

Wanneer `aws` een fout meldt, zoals een ontbrekende machtiging, toont het venster het bericht onderaan.

## Een project implementeren {#deploy-a-project}

Selecteer een project in het venster **Projecten** en kies **Extra > Deploy to Lambda...**. De invoegtoepassing vraagt om een functienaam, een regio en de **naam** van de IAM-rol (niet de ARN), toont de exacte opdracht `dotnet lambda deploy-function` en het account dat zal worden gebruikt, en voert deze na uw bevestiging uit in het venster **Terminal**. De invoegtoepassing maakt de rol niet en ziet het resultaat niet: kies daarna **Vernieuwen**.

## Wat is uitgeprobeerd {#what-was-tried}

Het venster, de lijst met functies, de logboeken en de foutregel zijn uitgeprobeerd in OpenDevelop 6.0 op macOS met een vervanging voor `aws` die vaste antwoorden geeft. De uitvoer van de echte `aws` en `dotnet lambda` is **niet** gecontroleerd: ze waren niet op de computer geïnstalleerd, dus het ontleden volgt de documentatie van AWS. **Deploy to Lambda...** is niet tegen AWS uitgevoerd. Windows en Linux zijn niet uitgeprobeerd.
