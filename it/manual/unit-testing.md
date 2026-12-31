# Unit test

Il riquadro **Unit test** trova i test nella soluzione, li esegue e mostra quali sono riusciti. Si trova a sinistra, accanto al riquadro **Progetti**. Se non è visibile, aprilo dal menu **Visualizza**.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Per seguire i passaggi nell’IDE, usa una guida passo passo: [Testa il tuo codice](walkthroughs/unit-tests.md).
<!-- /walkthroughs -->

## Usare Microsoft.Testing.Platform {#microsoft-testing-platform}

Il riquadro esegue i test tramite [Microsoft.Testing.Platform](https://learn.microsoft.com/dotnet/core/testing/microsoft-testing-platform-intro), l'esecutore di test integrato nel progetto di test stesso. Il vecchio esecutore VSTest non è supportato. Questo ha una conseguenza per i modelli di progetto: i modelli **xUnit Test Project**, **MSTest Test Project** e **NUnit Test Project** del .NET 10 SDK creano progetti VSTest. Il riquadro elenca i loro test dal codice sorgente, ma non può eseguirli e lo dice, con un link a questa sezione.

### Un nuovo progetto {#a-new-project}

I modelli dei .NET SDK più recenti possono offrire l'esecutore giusto come opzione nella finestra Nuovo progetto, ad esempio una scelta xUnit v3 o un'opzione per l'esecutore dei test per MSTest e NUnit. Sceglilo lì. I modelli di .NET 10 non hanno un'opzione di questo tipo per xUnit e NUnit, quindi modifica il file di progetto dopo aver creato il progetto.

### Un progetto VSTest esistente {#an-existing-vstest-project}

Modifica il file di progetto come segue e imposta `OutputType` su `Exe` in tutti e tre i casi:

- **xUnit:** fai riferimento a `xunit.v3` invece che a `xunit` e imposta `UseMicrosoftTestingPlatformRunner` su `true`. Rimuovi i riferimenti a `Microsoft.NET.Test.Sdk` e `xunit.runner.visualstudio`.
- **MSTest:** imposta `EnableMSTestRunner` su `true`.
- **NUnit:** imposta `EnableNUnitRunner` su `true`.

Poi compila la soluzione. Il riquadro rileva il progetto dopo la compilazione.

In OpenDevelop 6.0.0 e versioni precedenti, il riquadro non vede la modifica finché non chiudi la soluzione e la riapri.

## Eseguire i test {#run-tests}

![Il riquadro Unit test dopo un'esecuzione riuscita](../../manual/images/unit-tests.png)

Compila prima la soluzione, perché il riquadro elenca i test dell'ultima compilazione. Poi usa il menu **Analisi > Test**:

| Per fare questo | Comando |
|---|---|
| Eseguire tutti i test della soluzione | **Analisi > Test > Esegui tutti i test** |
| Eseguire i test di un progetto | **Analisi > Test > Esegui i test nel progetto corrente** |
| Arrestare un'esecuzione | **Analisi > Test > Interrompi i test** |

Gli stessi comandi sono nella barra degli strumenti del riquadro. Per eseguire solo alcuni test, fai clic con il pulsante destro su un progetto, una classe o un test nel riquadro e scegli **Esegui test**.

Un cerchio verde è un test riuscito, uno rosso un test non riuscito. La riga in fondo al riquadro li conta. Il riquadro **Output**, nella categoria **Unit test**, contiene il testo dell'esecuzione, con una riga per ogni test.

## Fare il debug di un test {#debug-a-test}

Fai clic con il pulsante destro su un test nel riquadro e scegli **Esegui con debugger**. Il debugger si ferma ai punti di interruzione che hai impostato, come per un programma, e alla riga del test in cui un'asserzione non riesce. Vedi [Debug](debugging.md).

## Andare a un test {#go-to-a-test}

Fai clic con il pulsante destro su un test nel riquadro e scegli **Vai alla definizione** per aprirne il codice sorgente.

## Opzioni {#options}

**Strumenti > Opzioni > Strumenti > Unit test** contiene le opzioni del riquadro.
