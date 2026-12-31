# Modelli di testo (T4)

Un modello T4 è un file con estensione `.tt` che scrive un altro file: una classe, un elenco di costanti, un file di testo. Il componente aggiuntivo **Text Templating** esegue questi modelli in OpenDevelop. Esegui tutti i modelli della soluzione con **Strumenti > Elabora modelli T4**

Questi passaggi sono stati provati su macOS (Apple silicon) con un progetto Console App in una versione di prova della 6.0.0. Non ho provato la 5.9.8.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Per seguire i passaggi nell’IDE, usa una guida passo passo: [Genera codice con un modello](walkthroughs/text-templates.md).
<!-- /walkthroughs -->

## Configurare un modello {#set-up-a-template}

Il comando esegue solo i modelli il cui elemento di progetto indica un generatore. Per ottenere un modello di questo tipo, fai clic con il pulsante destro sul progetto nel riquadro **Progetti**, scegli **Aggiungi > Nuovo elemento** e seleziona **Text Template (.tt)**. OpenDevelop scrive quindi il generatore nel file di progetto. Secondo il codice del programma, **Aggiungi > Nuovo file** non lo fa. Non ho provato nessuno dei due.

Ho scritto le righe io stesso, come le scrive Visual Studio:

```xml
<ItemGroup>
  <None Update="Hello.tt">
    <Generator>TextTemplatingFileGenerator</Generator>
    <LastGenOutput>Hello.txt</LastGenOutput>
  </None>
</ItemGroup>
```

Senza l'elemento `Generator` il comando salta il modello, e il riquadro **Output** segnala che non ha uno strumento personalizzato. I generatori sono `TextTemplatingFileGenerator`, che esegue il modello, e `TextTemplatingFilePreprocessor`, che scrive una classe (vedi sotto).

Nella prova i file `.tt` e `.ttinclude` non erano elencati nel riquadro Progetti, quindi aprili con **File > Apri**.

Dalla versione 6.0.1, `$(TargetDir)` e `$(TargetPath)` in un modello puntano all'output di compilazione del progetto.

## Eseguire un modello {#run-a-template}

Il modello `Hello.tt` era:

```
<#@ template language="C#" #>
<#@ output extension=".txt" #>
<# for (int i = 1; i <= 3; i++) { #>
Line <#= i #>
<# } #>
```

Ho compilato il progetto una volta, poi ho scelto **Strumenti > Elabora modelli T4** Il file `Hello.txt` è comparso accanto al modello con le righe `Line 1`, `Line 2` e `Line 3`. Il testo di log che OpenDevelop scrive nella sua console non conteneva errori. Il file di output inizia con un byte order mark.

Note dalla prova:

- Il file di output prende l'estensione dalla direttiva `output`. Un modello senza quella direttiva ha scritto un file `.cs`, l'estensione dei file di codice del progetto C#.
- Quando il modello ha scritto un file `.cs`, OpenDevelop lo ha aggiunto al file di progetto come elemento `Compile` con `DependentUpon` il modello e `AutoGen` impostato su `True`, e il file è comparso nel riquadro Progetti.
- Un file `.ttinclude` è stato letto con `<#@ include file="Common.ttinclude" #>`, e un blocco di funzionalità di classe (`<#+ ... #>`) al suo interno ha funzionato: un valore del file incluso è comparso nell'output.
- Il testo `$(ProjectName)` nel corpo del modello è stato scritto così com'è. Secondo il codice del programma, i segnaposto di progetto e soluzione come `$(ProjectDir)` vengono sostituiti nei percorsi delle direttive; ho provato solo il caso del testo.

## Salvare un modello {#saving-a-template}

Ho aperto `Hello.tt`, cambiato `v1` in `v2` e salvato il file. `Hello.txt` conteneva poi `v2` senza che avessi eseguito di nuovo il comando.

## Generare una classe che viene eseguita in fase di esecuzione {#generate-a-class-that-runs-at-run-time}

Con il generatore `TextTemplatingFilePreprocessor` l'output non è il testo ma una classe C#. Per un modello `Pre.tt` ha scritto `Pre.cs` con lo spazio dei nomi `T4Demo` e una classe `Pre`, con un metodo `TransformText()` e una classe base `PreBase`. Non ho compilato un programma che la chiami.

## Errori in un modello {#errors-in-a-template}

Un modello con un errore di sintassi (`<# int x = ; #>` alla riga 2) non scrive alcun file di output. Il salvataggio del modello ha inserito una voce nell'**Elenco errori**: "Invalid expression term ';'", con il file `Broken.tt`, riga 2 e colonna 10. La categoria **Strumento personalizzato** del riquadro **Output** conteneva lo stesso messaggio, dopo la riga "Custom tool 'TextTemplatingFileGenerator' failed for" e il percorso del modello.

Quando l'errore era in un file incluso (`<#@ include file="Common.ttinclude" #>`), la voce indicava `Common.ttinclude` e la riga in quel file. Dopo aver corretto l'errore e salvato di nuovo il modello, la voce è sparita e il file di output è stato scritto.

## Non provato {#not-tried}

- Windows e Linux.
- Il modello **Text Template (.tt)** della finestra Nuovo elemento e i comandi del pulsante destro del riquadro Progetti per un modello.
- Modelli in Visual Basic e le direttive `assembly` e `parameter`.
- Un modello in un progetto diverso da una Console App.
