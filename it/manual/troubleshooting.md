# Risoluzione dei problemi

Trova il sintomo, poi segui il collegamento. Ogni voce descrive qualcosa che accade in OpenDevelop così com'è oggi.

## La compilazione non si avvia o fallisce subito {#the-build-does-not-start-or-it-fails-at-once}

- **La soluzione è in modalità con restrizioni.** Una soluzione che OpenDevelop non considera attendibile può essere letta e modificata, ma non compilata, eseguita, sottoposta a debug o testata. Scegli **Strumenti > Attendibilità area di lavoro** per considerare attendibile la sua cartella. Vedi [Il tuo primo progetto](first-project.md#open-a-project-you-already-have).
- **Il progetto richiede un .NET più recente.** La compilazione usa l'SDK selezionato in **Strumenti > Opzioni > Generale > .NET SDK**. Se il progetto ha come destinazione una versione di .NET che questo SDK non supporta, seleziona un altro SDK, oppure scegli **Aggiungi percorso personalizzato** per un SDK in una cartella. Vedi [Installare OpenDevelop](installation.md#choose-the-net-sdk) e [Compilazione](building.md).
- **Il file di progetto è di vecchio tipo.** OpenDevelop supporta solo i progetti in stile SDK. Vedi [come riconoscere e convertire un vecchio progetto](projects.md#sdk-style).

## La compilazione si ferma con MSB3086 e al.exe {#al-exe}

In Windows, con [MSBuild di Visual Studio](installation.md#build-tools), un progetto con risorse in una seconda lingua, come `Strings.de.resx`, può fermarsi con `MSB3086: Task could not find al.exe`. Lo strumento `al.exe` fa parte degli strumenti di .NET Framework SDK. Succede lo stesso con MSBuild fuori da OpenDevelop. Fare una di queste cose:

- Installare gli strumenti di .NET Framework SDK con Visual Studio Installer.
- Aggiungere quanto segue al file di progetto. .NET SDK scrive quindi questi file da sé, senza `al.exe`:

  ```xml
  <PropertyGroup>
    <GenerateSatelliteAssembliesForCore>true</GenerateSatelliteAssembliesForCore>
  </PropertyGroup>
  ```

## La prima compilazione richiede molto tempo {#the-first-build-takes-a-long-time}

La prima compilazione di un progetto scarica i suoi pacchetti NuGet e può richiedere alcuni minuti. Un progetto che usa OpenAvalon scarica anche quello. Le compilazioni successive sono veloci. Vedi [Compilazione](building.md#packages).

## L'editor segnala errori che la compilazione non ha {#the-editor-marks-errors-that-the-build-does-not-have}

Prima della prima compilazione, l'editor può segnalare tipi e altri nomi che non trova ancora. La compilazione scarica i pacchetti e crea il codice mancante, poi le segnalazioni scompaiono. Compila la soluzione. Vedi [Il tuo primo programma OpenAvalon](../ui-framework/first-program.md).

## La visualizzazione di progettazione è vuota o indica che non può disegnare {#the-design-view-is-empty-or-says-it-cannot-draw}

- **Un programma mai compilato non ha nulla da mostrare.** Compila prima la soluzione. Vedi [Designer visuali](designers.md).
- **Su macOS e Linux non è possibile disegnare un programma che usa WPF di Microsoft.** La visualizzazione di progettazione lo segnala. Passa il progetto a OpenAvalon. Vedi [Migrare un programma WPF o Windows Forms](../ui-framework/migrating.md).
- **Il progetto usa una versione di OpenAvalon più recente di quella dell'IDE.** La visualizzazione di progettazione chiede allora di aggiornare OpenDevelop. La compilazione e l'esecuzione del programma continuano a funzionare. Vedi [Aggiornamenti](installation.md#updates).
- **Un form Windows mostra rettangoli al posto dei suoi controlli.** Su un computer lento, in un progetto che usa OpenAvalon, il primo form che apri dopo l'avvio dell'IDE può restare uno schema a contorni. La progettazione disegna il form da sola quando la sua immagine è pronta. Il tuo codice non cambia.

## Una finestra di messaggio resta sullo schermo in Linux {#message-box-stays}

Con X11, una finestra di messaggio sopra una finestra di dialogo può restare visibile dopo aver scelto **OK**, finché non si apre la finestra successiva. Non fa più nulla e non si perde nulla. È un limite noto di OpenDevelop 6.0.1.

## Le finestre sfarfallano o restano nere su Linux con Wayland {#wayland}

Dalla versione 6.0.1, su Wayland le finestre vengono mostrate in un modo nuovo, provato solo su GNOME con i driver Mesa. Se le finestre sfarfallano, restano nere o smettono di aggiornarsi, avvia OpenDevelop così e [segnalaci](https://github.com/lextudio/OpenDevelop/issues) il driver e l'ambiente desktop:

```bash
PROGPU_WPF_WAYLAND_PRESENT=fifo ./OpenDevelop
```

Con Wayland, il pulsante **Struttura ad albero visuale attiva** del badge Hot Reload non porta OpenDevelop in primo piano. Passa tu alla sua finestra.

## Un menu o un tasto si comporta in modo strano su GNOME {#gnome}

- Un menu aperto resta aperto dopo un clic sul desktop. Premi Esc per chiuderlo.
- GNOME usa per sé Ctrl+Alt+F10. Per **Forza esecuzione fino al cursore**, scegli un altro tasto in **Strumenti > Opzioni > Generale > Tastiera**.

## Il riquadro Unit test non mostra test o non può eseguirli {#the-unit-tests-pad-shows-no-tests-or-cannot-run-them}

Il riquadro esegue i test solo tramite Microsoft.Testing.Platform. Un progetto creato dal modello xUnit, MSTest o NUnit di .NET 10 usa il vecchio strumento di esecuzione VSTest. Vedi [Usare Microsoft.Testing.Platform](unit-testing.md#microsoft-testing-platform).

## Un punto di interruzione non viene mai raggiunto {#a-breakpoint-is-never-hit}

Compila la configurazione Debug, e compila di nuovo se il codice è cambiato dopo l'ultima compilazione. Vedi [Debug](debugging.md#if-a-breakpoint-is-not-hit).

## Nessun suggerimento o nessun colore in un file {#no-suggestions-or-no-colors-in-a-file}

Il linguaggio di un file viene riconosciuto dall'estensione. Controlla prima quella. Una soluzione in modalità con restrizioni ha solo una colorazione di base. Vedi [Tipi di carattere, colori e temi](appearance.md) e [IntelliSense per HTML](html-intellisense.md).

<a id="known-problems-in-60-rc2"></a>

## Il problema persiste {#still-stuck}

Apri una issue su [GitHub](https://github.com/lextudio/OpenDevelop/issues). Indica quale versione usi, da **Aiuto > Informazioni su**, quale sistema operativo e che cosa hai fatto. Anche domande e idee sono benvenute lì.
