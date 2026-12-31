# AWS Lambda

Tillägget AWS Lambda visar tillståndet för AWS-kommandoradsverktyget (`aws`), listar dina Lambda-funktioner och deras loggar och distribuerar ett projekt till Lambda. Det är ett skal för `aws` och för `dotnet lambda`: det innehåller ingetdera, och det frågar aldrig efter eller lagrar något lösenord, någon nyckel eller token.

> **Nytt och i förhandsversion.** Tillägget finns i lagringsplatsen [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) och ingår ännu inte i någon utgåva. Installera det från **Tilläggshanteraren** när det gör det, enligt beskrivningen i [Extra tillägg](extra-addins.md).

## Vad du behöver först {#what-you-need-first}

- [AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html), inloggat (till exempel med `aws sso login`) och med en standardregion. Tillägget letar efter `aws` i `PATH` och i de vanliga installationsmapparna.
- För distribution: det globala verktyget **Amazon.Lambda.Tools** (`dotnet tool install -g Amazon.Lambda.Tools`), en befintlig IAM-roll för funktionen och ett projekt som du har öppnat som en betrodd mapp. Lambda är en avgiftsbelagd tjänst, även när användningen håller sig inom gratiskvoten.

## Tala om för OpenDevelop var aws finns {#tell-opendevelop-where-aws-is}

Om `aws` är installerat någonstans där tillägget inte letar väljer du det under **Verktyg > Inställningar > Verktyg > AWS Lambda**. Sidan visar vad den automatiska sökningen hittar. En fil som du väljer används ensam: om den inte finns säger fönstret det.

## Titta på dina funktioner {#look-at-your-functions}

1. Välj **Verktyg > AWS Lambda...**. Fönstret visar `aws`-versionen, kontot, regionen och vem du är inloggad som.
2. Om det inte finns någon identitet väljer du **Sign In (SSO)...**. Det kör `aws sso login` i panelen **Terminal**.
3. Listan visar regionens Lambda-funktioner. Markera en för att se dess körmiljö, tillstånd, minne och ARN, använd **Logs** för att skriva ut den senaste timmen av dess logg i fönstret **Utdata**, eller **Copy ARN**.

När `aws` rapporterar ett fel, till exempel en saknad behörighet, visar fönstret meddelandet längst ned.

## Distribuera ett projekt {#deploy-a-project}

Markera ett projekt i panelen **Projekt** och välj **Verktyg > Deploy to Lambda...**. Tillägget frågar efter ett funktionsnamn, en region och **namnet** på IAM-rollen (inte dess ARN), visar det exakta kommandot `dotnet lambda deploy-function` och det konto som kommer att användas, och kör det i panelen **Terminal** när du har bekräftat. Tillägget skapar inte rollen och ser inte resultatet: välj **Uppdatera** efteråt.

## Vad som har provats {#what-was-tried}

Fönstret, funktionslistan, loggarna och felraden provades i OpenDevelop 6.0 på macOS med en ersättare för `aws` som ger fasta svar. Utdatan från det riktiga `aws` och `dotnet lambda` kontrollerades **inte**: de var inte installerade på datorn, så tolkningen följer AWS dokumentation. **Deploy to Lambda...** har inte körts mot AWS. Windows och Linux har inte provats.
