# AWS Lambda

AWS Lambda-tillegget viser tilstanden til AWS-kommandolinjeverktøyet (`aws`), lister opp Lambda-funksjonene dine og loggene deres, og distribuerer et prosjekt til Lambda. Det er et grensesnitt for `aws` og `dotnet lambda`: Det inneholder ingen av dem, og det spør aldri om og lagrer aldri passord, nøkler eller tokener.

> **Nytt og i forhåndsversjon.** Tillegget er en del av utgivelsen `v6.0.2` av [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) og virker med OpenDevelop 6.0.0 og nyere. Installer det fra **Tilleggsadministrasjon**, slik [Ekstra tillegg](extra-addins.md) beskriver.

## Hva du trenger først {#what-you-need-first}

- [AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html), logget på (for eksempel med `aws sso login`) og med en standardregion. Tillegget leter etter `aws` i `PATH` og i de vanlige installasjonsmappene.
- For distribusjon trenger du det globale verktøyet **Amazon.Lambda.Tools** (`dotnet tool install -g Amazon.Lambda.Tools`), en eksisterende IAM-rolle for funksjonen og et prosjekt du har åpnet som en klarert mappe. Lambda er en tjeneste du betaler for, også når bruken holder seg innenfor gratiskvoten.

## Fortelle OpenDevelop hvor aws ligger {#tell-opendevelop-where-aws-is}

Hvis `aws` er installert et sted tillegget ikke leter, velger du det under **Verktøy > Alternativer > Verktøy > AWS Lambda**. Siden viser hva det automatiske søket finner. En fil du velger, brukes alene: Hvis den ikke finnes, sier vinduet fra.

## Se på funksjonene dine {#look-at-your-functions}

1. Velg **Verktøy > AWS Lambda**. Vinduet viser versjonen av `aws`, kontoen, regionen og hvem du er logget på som.
2. Hvis det ikke finnes noen identitet, velger du **Logg på (SSO)**. Det kjører `aws sso login` i panelet **Terminal**.
3. Listen viser Lambda-funksjonene i regionen. Merk en for å se kjøretiden, tilstanden, minnet og ARN-en, bruk **Logger** til å skrive ut den siste timen av loggen i vinduet **Utdata**, eller **Kopier ARN**.

Når `aws` rapporterer en feil, for eksempel en manglende tillatelse, viser vinduet meldingen nederst.

## Distribuere et prosjekt {#deploy-a-project}

Merk et prosjekt i panelet **Prosjekter** og velg **Verktøy > Distribuer til Lambda**. Tillegget spør om et funksjonsnavn, en region og **navnet** på IAM-rollen (ikke ARN-en), viser den nøyaktige kommandoen `dotnet lambda deploy-function` og kontoen den vil bruke, og kjører den i panelet **Terminal** etter at du har bekreftet. Tillegget oppretter ikke rollen og ser ikke resultatet: Velg **Oppdater** etterpå.

## Hva som ble prøvd {#what-was-tried}

Vinduet, funksjonslisten, loggene og feillinjen ble prøvd i OpenDevelop 6.0 på macOS med en erstatning for `aws` som gir faste svar. Utdataene fra den virkelige `aws` og `dotnet lambda` ble **ikke** kontrollert: De var ikke installert på maskinen, så tolkingen følger dokumentasjonen til AWS. **Distribuer til Lambda** ble ikke kjørt mot AWS. Windows og Linux ble ikke prøvd.
