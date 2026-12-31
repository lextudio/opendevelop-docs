# Pubblicare un programma

Quando il tuo programma è pronto per gli altri, OpenDevelop può creare ciò che installeranno: un'immagine disco per macOS, un pacchetto per Windows o Linux, un'app Android o una cartella per un server web.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Per seguire i passaggi nell’IDE, usa una guida passo passo: [Pubblica un'app OpenAvalon](walkthroughs/publish-program.md).
<!-- /walkthroughs -->

## Che cosa puoi creare {#formats}

| Risultato | Per | Creato su |
|---|---|---|
| Immagine disco (`.dmg`) o applicazione (`.app`, anche come `.zip`) | macOS | macOS |
| Pacchetto (`.msix`) | Windows, e il Microsoft Store | Windows |
| Pacchetto (`.deb`) | Debian e Ubuntu | Linux o macOS |
| Bundle (`.aab`) o file per installazione diretta (`.apk`) | Android, e Google Play | Qualsiasi sistema |
| Cartella per un server web | Browser | Qualsiasi sistema |

Il comando è disponibile per i programmi che usano OpenAvalon, per i programmi Uno Platform per desktop e per i progetti Android e browser. I pacchetti per Windows e Linux richiedono `OpenAvalon.Sdk` 12.0.0-preview.236 o più recente.

Gli altri programmi con finestre ottengono solo i formati per macOS, e solo se sono destinati a un framework semplice come `net10.0`. Un progetto per WPF o Windows Forms di Microsoft, con una destinazione come `net10.0-windows`, non ha il comando: usa `dotnet publish` nel [Terminale](terminal.md). Un progetto ASP.NET Core ha [**Pubblica in cartella**](web-projects.md#publish).

## Pubblicare {#publish}

1. Nel riquadro **Progetti**, fai clic con il pulsante destro sul progetto e scegli **Pubblica**.
2. **Che cosa creare:** scegli il risultato. Ciò che non può essere creato sul tuo computer è in grigio, con il motivo.
3. **Informazioni sull'applicazione:** inserisci il nome, l'ID applicazione, come `com.example.notes`, e la versione. Per un `.deb`, inserisci anche il **Manutentore**, nella forma `Name <name@example.com>`. Chiunque riceva il pacchetto può leggerlo. Questi valori vengono salvati nel file di progetto.
4. **Opzioni:** scegli il processore e [la firma](#signing). Queste scelte sono tue e non modificano il progetto.
5. Scegli la **Cartella per il risultato** e avvia. Un risultato precedente in quella cartella viene conservato.
6. L'ultima pagina elenca i passaggi, con un segno di spunta e il tempo di ciascuno. Al termine, **Mostra nella cartella** apre la cartella.

Se non riesce, il riquadro **Output** mostra il perché.

L'ultima pagina mostra anche il comando: è un unico `dotnet publish` con proprietà. Copialo per fare lo stesso in uno script o in CI. Le password non sono incluse.

Su macOS, **Personalizza** crea file nel progetto, come `Platforms/macOS/Info.plist`, in cui puoi aggiungere altre informazioni. Da quel momento vengono usati.

## Serve una firma? {#signing}

Una firma dice al sistema chi ha creato il programma. Per una prima prova puoi fare a meno di una tua:

| Per | Senza una tua firma | Con la firma |
|---|---|---|
| macOS | macOS inizialmente blocca il file scaricato. Gli utenti lo consentono in **System Settings > Privacy & Security** | Si apre normalmente, dopo che Apple l'ha controllato |
| Windows | Il Microsoft Store accetta il pacchetto e lo firma da sé. Fuori dallo Store, Windows non lo installa | Windows lo installa dove il certificato è attendibile |
| Linux | Un `.deb` non viene firmato | |
| Android | Una chiave di test, solo per le prove | Google Play lo accetta |

Chiavi e certificati appartengono a te e non al progetto. Si trovano in **Strumenti > Opzioni > Strumenti**, in una pagina per ciascun tipo. Le password sono conservate nell'archivio dei segreti del tuo sistema. Un computer Linux senza un archivio di questo tipo chiede la password ogni volta.

### macOS {#macos}

Serve un'iscrizione a pagamento all'Apple Developer Program e una chiave di App Store Connect. Scegli **Aggiungi team** accanto a **Firma** e segui i passaggi. La chiave richiede l'accesso **Admin**, e Apple offre il suo file una sola volta, quindi conservalo in un posto sicuro. OpenDevelop lo conserva nel portachiavi del Mac. Non è l'accesso con Xcode usato dalle [app iOS](ios-apps.md#sign-the-app).

Se il tuo Mac non ha ancora un certificato **Developer ID Application**, OpenDevelop ti guida nella richiesta. Poi firma il programma, lo invia ad Apple per il controllo e allega la risposta al risultato.

I passaggi nell'ultima pagina sono la firma, la creazione dell'immagine disco, l'invio ad Apple, l'attesa del controllo di Apple e l'allegare la risposta. Durante la firma conta i file, ad esempio "60 / 87". Il controllo di Apple richiede di solito pochi minuti, a volte di più.

- Se macOS chiede la password del portachiavi, seleziona **Always Allow**. Altrimenti la chiede di nuovo per ogni file.
- macOS non può firmare un'applicazione che ha accanto al programma, in `Contents/MacOS`, una cartella con un punto nel nome. OpenDevelop lo dice all'inizio. Queste cartelle vanno in `Contents/Resources`.

Per un'applicazione che hai già compilato, usa **Strumenti > Firma applicazione Mac**. Lavora su una copia e non modifica l'applicazione stessa.

### Windows {#windows}

**Firma Windows** elenca i tuoi certificati per la firma del codice. Se la chiave si trova su un token di firma, una finestra del token potrebbe chiederne il PIN.

**Crea certificato di test** crea un certificato valido per un anno. OpenDevelop lo conserva in un file, non nell'archivio certificati di Windows. Windows installa un pacchetto firmato con esso solo sui computer in cui il certificato è attendibile: scegli **Salva certificato**, porta lì il file e consideralo attendibile tu. OpenDevelop non lo fa.

Per il Microsoft Store, scegli **Non firmato, per il Microsoft Store** e inserisci l'**Autore** indicato da Partner Center.

### Android {#android}

**Firma Android** contiene le tue chiavi. **Aggiungi chiave Android** ne crea una nuova o ne prende una da un file.

::: warning Conservare una copia della chiave
Ogni aggiornamento di un'app richiede la stessa chiave di prima. Se perdi la chiave o la sua password, potresti non riuscire più ad aggiornare l'app. Usa **Salva una copia**.
:::

Rimuovere una chiave dall'elenco non ne elimina il file.

## Che cosa è stato provato {#what-was-tried}

Gli sviluppatori hanno provato quanto segue prima della release della 6.0.0:

| Risultato | Che cosa è stato provato |
|---|---|
| `.msix` | Creato con la procedura guidata su Windows x64, non firmato. Il programma al suo interno si avvia; il pacchetto non è stato installato |
| `.deb` | Creato con la procedura guidata su Ubuntu 26.04 su ARM64, con il contenuto verificato. Il programma si avvia. L'installazione con `apt` non è stata provata |
| `.app` e `.zip` | Creati su macOS con lo stesso comando, senza certificato. Il programma non è stato avviato |
| `.apk` | Firmato con una chiave creata da OpenDevelop e verificato con `apksigner` di Google. Non installato |
| `.dmg`, `.aab`, cartella per un server web | Non provati |
| Pagine per le chiavi Android e Windows | Aggiunta, salvataggio e rimozione di una chiave Android, su Windows e Ubuntu |

La firma con un vero certificato di Apple è stata provata una volta in **Firma applicazione Mac**. Il certificato ha funzionato, ma macOS ha rifiutato l'applicazione, perché aveva accanto al programma una cartella con un punto nel nome. Il controllo di Apple non è stato provato da questa finestra né da **Pubblica**.
