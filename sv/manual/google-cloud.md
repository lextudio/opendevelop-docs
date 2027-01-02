# Google Cloud

Tillägget Google Cloud visar tillståndet för Google Clouds kommandoradsverktyg (`gcloud`), listar dina Cloud Run-tjänster och deras loggar och distribuerar ett projekt till Cloud Run. Det är ett skal för `gcloud`: det innehåller det inte, och det frågar aldrig efter eller lagrar något lösenord eller token.

> **Nytt och i förhandsversion.** Tillägget ingår i utgåva `v6.0.2` av [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) och fungerar med OpenDevelop 6.0.0 och senare. Installera det från **Tilläggshanteraren**, enligt beskrivningen i [Extra tillägg](extra-addins.md).

## Vad du behöver först {#what-you-need-first}

- [Google Cloud CLI](https://cloud.google.com/sdk/docs/install). Tillägget letar efter `gcloud` i `PATH` och i de vanliga installationsmapparna.
- Ett Google Cloud-projekt med fakturering aktiverad, för att lista eller distribuera tjänster. Cloud Run är en avgiftsbelagd tjänst, även när användningen håller sig inom gratiskvoten.
- För distribution: **Cloud Run Admin API** aktiverat i det projektet, och ett projekt som du har öppnat som en betrodd mapp.

## Tala om för OpenDevelop var gcloud finns {#tell-opendevelop-where-gcloud-is}

Om `gcloud` är installerat någonstans där tillägget inte letar väljer du det under **Verktyg > Inställningar > Verktyg > Google Cloud**. Sidan visar vad den automatiska sökningen hittar. Lämna rutan tom för att använda det. En fil som du väljer används ensam: om den inte finns säger fönstret Google Cloud det i stället för att använda ett annat `gcloud`.

## Titta på dina tjänster {#look-at-your-services}

Med OpenDevelop 6.0.2 och tidigare kan fönstret visa ett gammalt tips när du öppnar det för första gången. OpenDevelop 6.0.3 rättar detta.

1. Välj **Verktyg > Google Cloud...**. Fönstret visar `gcloud`-versionen, kontot, projektet, regionen och om Application Default Credentials finns.
2. Om det inte finns något konto väljer du **Sign In (gcloud)...**. Det kör `gcloud auth login` i panelen **Terminal**, och du loggar in i webbläsaren så som `gcloud` ber om.
3. Listan visar projektets Cloud Run-tjänster. Markera en för att se dess URL, beredskap och senaste revision, och använd **Logs** för att skriva ut de senaste loggraderna i fönstret **Utdata**, eller **Copy URL**.

När `gcloud` rapporterar ett fel, till exempel en saknad behörighet eller ett API som inte är aktiverat, visar fönstret meddelandet längst ned.

## Distribuera ett projekt {#deploy-a-project}

Markera ett projekt i panelen **Projekt** och välj **Verktyg > Deploy to Cloud Run...**. Tillägget frågar efter ett tjänstnamn och en region, visar det exakta kommandot `gcloud run deploy` och kör det i panelen **Terminal** när du har bekräftat. Svara där på `gcloud`:s egna frågor, till exempel om oautentiserade förfrågningar ska tillåtas. Tillägget ser inte resultatet: välj **Uppdatera** i fönstret Google Cloud efteråt.

Det finns också projektmallen **Cloud Run Web** för ett minimalt ASP.NET Core-API som lyssnar på den port som Cloud Run tillhandahåller.

## Vad som har provats {#what-was-tried}

Fönstret, tjänstelistan, loggarna och felraden provades i OpenDevelop 6.0 på macOS med en ersättare för `gcloud` som ger fasta svar. Tolkningen av den riktiga utdatan från `gcloud` 596.0.0 kontrollerades mot ett riktigt `gcloud`, inloggat i ett projekt, och en riktig Cloud Run-tjänst listades och dess loggar lästes med samma kommandon. **Deploy to Cloud Run...** har inte körts mot Google Cloud från utvecklingsmiljön. Windows och Linux har inte provats.
