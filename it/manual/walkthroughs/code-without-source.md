<!-- Generato da OpenDevelop con scripts/generate-walkthroughs.mjs. Non modificare: cambia il testo nell’IDE. -->

# Guarda dentro il codice senza sorgente

Leggi come funziona una libreria ed entraci con il debugger.

Questa è la guida passo passo **Guarda dentro il codice senza sorgente** dell’IDE. Lì **Aiuto > Guide passo passo** mostra gli stessi passaggi e segna quelli che hai già completato. Non è disponibile nella versione web.

## 1. Crea un programma {#create}

Crea un programma console e sostituisci il testo di Program.cs (Program.vb) con queste righe:

C#:

```csharp
string[] names = ["Ada", "Grace"];
string text = string.Join(", ", names);
Console.WriteLine(text);
```

Visual Basic:

```vb
Module Program
    Sub Main()
        Dim names = {"Ada", "Grace"}
        Dim text = String.Join(", ", names)
        Console.WriteLine(text)
    End Sub
End Module
```

## 2. Apri il codice di una libreria {#open}

Tieni premuto Ctrl e fai clic su Join. OpenDevelop ritrasforma in C# la libreria compilata di .NET e apre il metodo. La scheda ha un lucchetto: puoi leggere questo codice, ma non modificarlo. La libreria è grande, quindi la prima volta ci vuole un po'.

Poi segna questo passaggio come completato.

## 3. Dai un'occhiata in giro {#browse}

Il riquadro "Progetti" mostra la libreria come un progetto di sola lettura, con i suoi spazi dei nomi e i suoi tipi. "Vai alla definizione" e "Trova riferimenti" vi funzionano come nel tuo codice. Fai clic con il pulsante destro su un metodo e scegli "Mostra IL" per vedere che cosa esegue il computer.

Poi segna questo passaggio come completato.

## 4. Consenti i passaggi nelle librerie {#justmycode}

Apri Strumenti > Opzioni > Debug e disattiva "Usa 'Just My Code' per il debug passo passo". Questa opzione mantiene il debugger nel tuo codice, quindi riattivala dopo.

Poi segna questo passaggio come completato.

## 5. Entra nella libreria {#step}

Fai clic nel margine a sinistra della riga con Join per impostare un punto di interruzione e premi F5. Quando il programma si ferma, F11 entra nella libreria e Maiusc+F11 ne esce. Il primo ingresso in una libreria può richiedere un minuto o più.

## 6. Apri qualsiasi file .NET {#assembly}

Scegli un .dll, un .exe o un pacchetto NuGet. Non serve una soluzione. "Salva come progetto C#", nel suo menu di scelta rapida, scrive tutto il codice in una cartella.

Pulsante nell’IDE: **Apri un assembly**

## Altre informazioni {#read-more}

- [Read an assembly without its source](../../../manual/assemblies.md)
- [Debug](../debugging.md#decompiled-code)
- [Use OpenDevelop as an ILSpy replacement](../../../manual/ilspy.md)
