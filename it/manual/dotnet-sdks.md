# Il runtime .NET e il .NET SDK

OpenDevelop usa .NET in due ruoli distinti. Questa pagina li spiega, così sai da quale installazione proviene un problema. Per scegliere un SDK, vedi [Installare OpenDevelop](installation.md#choose-the-net-sdk).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Per seguire i passaggi nell’IDE, usa una guida passo passo: [Apri un progetto che hai già](walkthroughs/open-existing-project.md).
<!-- /walkthroughs -->

## Il runtime esegue l'IDE {#the-runtime-runs-the-ide}

OpenDevelop stesso è un programma .NET. Richiede il runtime .NET 11 e lo sceglie all'avvio. Questa scelta determina solo come viene eseguito l'IDE. Non determina come vengono compilati i tuoi progetti.

## L'SDK compila i tuoi progetti {#the-sdk-builds-your-projects}

Ripristino, compilazione, esecuzione, debug e test usano l'SDK selezionato in **Strumenti > Opzioni > Generale > .NET SDK**. Se non ne hai selezionato nessuno, OpenDevelop usa l'SDK dell'installazione .NET con cui è stato avviato.

OpenDevelop non va a cercare un altro SDK quando una compilazione non riesce. Se un progetto richiede un SDK più recente, selezionane uno nelle opzioni; è l'unico posto in cui si fa la scelta. Nemmeno variabili di ambiente come `DOTNET_ROOT` la sostituiscono.

## Perché i due sono tenuti separati {#why-the-two-are-kept-apart}

Una compilazione usa un solo SDK dall'inizio alla fine. Quando in una compilazione si mescolano parti di due installazioni, MSBuild può fallire con errori che non indicano affatto la causa, come `MSB4018` o `MSB4216`. Limitare la compilazione all'SDK selezionato lo evita, e fa sì che una compilazione in OpenDevelop si comporti come `dotnet build` con lo stesso SDK.
