# Tradurre molti file insieme

Un progetto di traduzione riunisce tutti i file con testi in un'unica area di lavoro. Vedi tutti i testi di una lingua in un solo elenco, con il file in cui si trovano, e ovunque vengono usati gli stessi termini. OpenDevelop stesso viene tradotto con un progetto di questo tipo. Per modificare un singolo file, vedi [Tradurre file .resx](translator.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Per seguire i passaggi nell’IDE, usa una guida passo passo: [Traduci un programma](walkthroughs/translate-a-program.md).
<!-- /walkthroughs -->

## Tradurre OpenDevelop {#translate-opendevelop}

1. Ottieni il codice sorgente: clona `https://github.com/lextudio/OpenDevelop`.
2. Scegli **File > Apri > Progetto/soluzione** e apri `translations/OpenDevelop.transproj` al suo interno. Non è necessario compilare OpenDevelop.
3. Una scheda elenca le lingue e i file, e a che punto è ciascuno. Se non si apre da sola, fai clic con il pulsante destro sul progetto nel riquadro **Progetti** e scegli **Traduci**.
4. Scegli **Apri** accanto alla tua lingua.
5. Controlla il tuo nome sopra l'elenco, nella casella con l'immagine di una persona. Viene dal tuo account GitHub quando hai effettuato l'accesso, altrimenti dalle impostazioni di Git, e puoi digitarne un altro. Viene scritto nei file di traduzione insieme a ciò che traduci o revisioni, quindi tutti possono leggerlo.
6. Seleziona un testo e leggi l'originale e la traduzione nelle due caselle grandi sotto l'elenco. Correggi la traduzione se è sbagliata. Poi premi Ctrl+Invio, oppure scegli **Revisionato, avanti**: segna il testo come revisionato e passa al successivo. Per lasciare un testo a qualcun altro, premi Ctrl+Maiusc+Invio o scegli **Ignora**.
7. Salva con **File > Salva tutto**. In questo modo viene scritto il file di traduzione della tua lingua, come `translations/xliff/fr.xlf`.
8. Esegui il commit di questo file con Git, e di `translations/OpenDevelop.tbx` se hai cambiato dei termini, e apri una pull request.

I file letti da OpenDevelop vengono creati dai file di traduzione quando viene compilato, quindi non c'è altro da modificare. I testi inglesi sono in `StringResources.resx` e nei file `string-resources.json` dei componenti aggiuntivi.

Non è necessario completare una lingua. Aiuta anche una pull request con pochi testi revisionati. Quando apri di nuovo il progetto, Traduttore mostra la lingua, i filtri e il testo dove ti eri fermato.

### Se non usi Git {#if-you-do-not-use-git}

*Non ancora provato: aprire nell'IDE il progetto da un file ZIP estratto. La compilazione in questo modo ha funzionato.*

Git e una pull request sono il modo che consigliamo: vediamo esattamente che cosa hai cambiato e il tuo nome resta nella cronologia. Se non usi Git, puoi invece inviare il file:

1. Al posto del passaggio 1, scarica il [codice sorgente come file ZIP](https://github.com/lextudio/OpenDevelop/archive/refs/heads/master.zip) ed estrailo.
2. Esegui i passaggi da 2 a 7.
3. Metti il file di traduzione della tua lingua in un file ZIP. GitHub non accetta i file `.xlf` così come sono.
4. Allega il file ZIP a un commento nell'[issue della tua lingua](https://github.com/lextudio/OpenDevelop/issues?q=is%3Aissue+label%3Afeature%3Alocalization+%22Translation+feedback%22) e indica in quale giorno hai scaricato il codice sorgente. Aggiungeremo noi le tue modifiche.

Invia il file poco dopo aver scaricato il codice sorgente. Più aspetti, più testi saranno cambiati nel frattempo.

## Trovare su che cosa lavorare {#find-what-to-work-on}

- **Inizia da qui** mostra solo i testi che gli utenti vedono di più, come il menu principale e la Pagina iniziale. È un buon primo giro.
- **Nascondi voci revisionate** esclude ciò che è già fatto. Funziona insieme agli altri filtri.
- La prima casella mostra solo alcuni testi, come quelli senza traduzione o con un problema.
- **Non revisionato** nella prima casella mostra le traduzioni che nessuno ha ancora controllato.
- La seconda casella mostra solo i testi di un file.
- **Lingua di riferimento** mostra un'altra lingua accanto all'originale.

## Capire se una traduzione è adatta {#see-whether-a-translation-fits}

Un testo breve può spesso essere tradotto in diversi modi. Sotto l'elenco vedi ciò che aiuta a decidere:

- **Dove appare** indica i punti del programma in cui si trova il testo, fino a tre.
- Un testo di un menu viene mostrato nel suo menu, con le traduzioni delle voci vicine. Un tasto di scelta che il menu ha più di una volta è segnalato. Fai clic su una voce per passare al suo testo.
- Un diagramma mostra i testi correlati: quelli con un originale uguale o simile, con lo stesso termine o della stessa area. Posiziona il puntatore su una scheda per vedere in che modo è correlata e fai clic per andarci. La freccia nella barra degli strumenti torna indietro. Il pulsante **Mostra come diagramma** passa dal diagramma a un elenco e viceversa.

Una parte che non ha nulla da mostrare per un testo è nascosta. Il pulsante **Dettagli della voce selezionata** nella barra degli strumenti la nasconde tutta e la mostra di nuovo.

Alcuni testi hanno un tasto di scelta, come `&Open`, o un segnaposto, come `{0}`. Lascia il mouse sulla casella dell'originale o della traduzione per leggere che cosa farne.

## Vedere chi ha tradotto un testo e chi lo ha controllato {#see-who-translated-a-text-and-who-checked-it}

La colonna **Stato** mostra a che punto è ciascun testo, e quindi che cosa resta da fare:

| Stato | Che cosa fare |
|---|---|
| **Non tradotto** | Scrivi la traduzione. |
| **Da verificare** | Confronta la traduzione con l'originale e correggila, ad esempio perché il testo originale è cambiato. |
| **Da revisionare** | Leggi la traduzione e, se necessario, correggila. |
| **Revisionato in parte** | Lo stesso. Il testo è arrivato con una pull request di cui una persona ha controllato solo una parte. |
| **Revisionato** | Niente. Se cambi la traduzione, va revisionata di nuovo. |

Dopo ciascuno dei primi quattro, premi Ctrl+Invio. Fai clic sull'intestazione **Stato** per ordinare l'elenco, con in cima i testi che richiedono lavoro.

Lascia il mouse su uno stato per vedere questi passaggi come un piccolo diagramma. Segna il passaggio attuale e indica chi ha tradotto e chi ha revisionato il testo, per quanto è noto, e che cosa fare dopo.

**Mostra tutte le colonne** nella barra degli strumenti mostra in colonne separate ciò che registra il file di traduzione. Due di esse dicono quanto puoi fidarti di una traduzione:

| Colonna | Che cosa dice |
|---|---|
| **Provenienza** | Chi ha fatto la traduzione: il nome di una persona o di uno strumento di IA. **Sconosciuta** significa che nulla indica chi l'ha fatta. Uno strumento di IA il cui modello non è noto viene indicato come tale. |
| **Revisione** | Se una persona l'ha controllata: **Non revisionato**, **Revisionato in parte** o **Revisionato**, con il nome del revisore. |

Una traduzione fatta dall'IA è sempre indicata come tale. Di norma resta **Da revisionare** finché una persona non l'ha letta e contrassegnata.

L'eccezione: alcuni testi sono **Revisionato** senza il nome di un revisore. Coincidono con la traduzione di Microsoft della stessa opzione, comando o proprietà, e la nota del testo selezionato contiene il relativo link.

Quando il testo originale cambia, la sua traduzione va controllata di nuovo.

## Lavorare con i file di traduzione {#work-with-the-translation-files}

I traduttori lavorano su un file per ogni lingua, come `xliff/fr.xlf` nella cartella del progetto. Contiene i testi di tutti i file del programma, e anche ciò che quei file non possono contenere: la provenienza, la revisione e le note. Il programma non lo legge. Legge i propri file `.resx` e `string-resources.json`, scritti a partire dal file di traduzione.

Nel progetto di OpenDevelop li scrive la compilazione, e nel repository ci sono solo i file di traduzione. Se aggiungi un testo inglese a OpenDevelop, fai clic con il pulsante destro sul progetto nel riquadro **Progetti**, scegli **Aggiorna file di traduzione** ed esegui il commit anche dei file `.xlf` modificati.

I file di traduzione sono XLIFF 2.1, un formato standard, quindi anche uno strumento di traduzione che legge XLIFF 2.1 può modificarli. La provenienza di un testo modificato in questo modo è **Sconosciuta**, e conta come **Non revisionato** finché qualcuno non lo contrassegna in Traduttore.

## Usare gli stessi termini {#use-the-same-terms}

I termini sono a destra. Ognuno ha una traduzione preferita e può avere altre traduzioni ammesse, forme della parola e traduzioni da non usare.

- Seleziona un testo per vedere i termini che contiene.
- Seleziona un termine e scegli il pulsante del filtro per vedere tutti i testi che lo usano. L'elenco dice anche quanti di essi non seguono il termine.
- Cambia la traduzione preferita di un termine e Traduttore elenca i testi che hanno quella vecchia, con accanto il nuovo testo. Deseleziona la casella di quelli da lasciare stare e scegli **Sostituisci selezionati**.
- Per una lingua con desinenze, come il russo o il finlandese, inserisci come forma della parola la parte che non cambia mai.

I termini sono in un file TBX, un formato standard letto anche da altri strumenti di traduzione. Il pulsante di importazione acquisisce i termini di un altro file TBX usati dai tuoi testi.

## Creare un progetto per la tua app {#make-a-project-for-your-own-app}

Scegli **File > Nuovo > Soluzione** e seleziona **Translation Project**. Il file `.transproj` indica i file da tradurre:

```xml
<ItemGroup>
  <TranslationSource Include="**/*.resx" Exclude="**/bin/**;**/obj/**" />
</ItemGroup>
```

Indica i file con i testi originali. Le traduzioni, come `Text.fr.resx` per `Text.resx`, vengono trovate in base ai nomi, e un file mancante viene creato con la sua prima traduzione. `<Languages>` elenca le lingue, come `de;fr`. Quando è vuoto, il progetto ha le lingue presenti nei suoi file.

`<XliffFolder>` indica la cartella dei file di traduzione. Un nuovo progetto lo contiene. Aggiungi questa riga a un `<PropertyGroup>` di un progetto più vecchio:

```xml
<XliffFolder>xliff</XliffFolder>
```

Senza, il progetto non ha file di traduzione e Traduttore non mostra chi ha tradotto e chi ha controllato un testo.

### Mantenere allineati i due tipi di file {#keep-both-kinds-of-files-the-same}

In un progetto creato dal modello, metti nel repository i file di traduzione e i file del programma. Il salvataggio di una lingua in Traduttore scrive entrambi. Per farlo a mano, fai clic con il pulsante destro sul progetto nel riquadro **Progetti**:

- **Aggiorna file di traduzione** acquisisce i testi aggiunti, modificati o rimossi nei file del programma, ad esempio dopo aver eseguito il pull di nuovi commit.
- **Scrivi file del programma** scrive i file del programma a partire dai file di traduzione, ad esempio dopo aver modificato un file `.xlf` con un altro strumento.

Se una traduzione è stata modificata in entrambi i posti, viene mantenuto il testo del file del programma, che va controllato di nuovo. L'altro è nella nota del testo.

### Conservare solo i file di traduzione {#keep-only-the-translation-files}

Con il pacchetto [LeXtudio.Translation.Sdk](https://www.nuget.org/packages/LeXtudio.Translation.Sdk), la compilazione crea i file `.resx` delle altre lingue, come nel progetto di OpenDevelop. Nel repository restano allora solo i file `.xlf`. Il pacchetto è una versione preliminare. Il modello **Translation Project** non lo usa, quindi modifica il progetto a mano:

1. Se il programma ha già delle traduzioni, scegli prima **Aggiorna file di traduzione**, così i file `.xlf` le contengono tutte. Esegui il commit dei file `.xlf`, poi elimina i vecchi file delle altre lingue, come `Texts.fr.resx`. Se restano, la compilazione del programma si ferma con l'errore MSB3577, perché ogni lingua è presente due volte.
2. Indica l'SDK e la sua versione nella prima riga del file `.transproj` ed elenca le lingue. Questo esempio si trova in una cartella `translations` accanto alla cartella `App` del programma:

   ```xml
   <Project Sdk="LeXtudio.Translation.Sdk/0.1.0-preview.12.1">
     <PropertyGroup>
       <Languages>de;fr</Languages>
       <TranslationRoot>..</TranslationRoot>
     </PropertyGroup>
     <ItemGroup>
       <TranslationSource Include="../App/Resources/*.resx" />
     </ItemGroup>
   </Project>
   ```

   `<TranslationRoot>` è una cartella che contiene sotto di sé tutti i file con i testi originali.
3. Aggiungi questa destinazione al file di progetto del programma. La cartella in `Link` è quella che contiene il file `.resx` originale:

   ```xml
   <Target Name="AddTranslations" BeforeTargets="AssignTargetPaths">
     <MSBuild Projects="../translations/App.transproj" RemoveProperties="TargetFramework;RuntimeIdentifier;OutputPath">
       <Output TaskParameter="TargetOutputs" ItemName="Translation" />
     </MSBuild>
     <ItemGroup>
       <EmbeddedResource Include="@(Translation)" Link="Resources\%(Filename)%(Extension)" />
     </ItemGroup>
   </Target>
   ```

4. Compila il programma e controlla che mostri le traduzioni. La compilazione scrive i file delle altre lingue sotto `obj/culture` nella cartella del progetto di traduzione.

OpenDevelop include l'SDK. `dotnet build` lo prende da nuget.org e richiede .NET 10 o successivo.

### Usare i termini di un altro progetto {#use-the-terms-of-another-project}

Un'estensione dovrebbe usare le stesse parole del programma che estende. Con l'SDK, il suo progetto di traduzione può fare riferimento a quello del programma:

```xml
<ItemGroup>
  <ProjectReference Include="../../App/translations/App.transproj" />
</ItemGroup>
```

- Anche qui valgono i termini dell'altro progetto. Si possono modificare solo là.
- Un termine appartiene a un solo progetto. Se una parola è in entrambi gli elenchi, la compilazione si ferma con l'errore LXTR005, che la indica. Rimuovila dal tuo elenco.
- Senza `<Languages>`, il progetto ha le lingue dell'altro.
- I testi dell'altro progetto restano là. Qui non vengono né compilati né contati.

Serve la versione 0.1.0-preview.12.1 dell'SDK o una successiva.
