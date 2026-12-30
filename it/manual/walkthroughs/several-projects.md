<!-- Generato da OpenDevelop con scripts/generate-walkthroughs.mjs. Non modificare: cambia il testo nell’IDE. -->

# Lavora con più progetti

Metti del codice in una libreria a sé e usalo dal tuo programma.

Questa è la guida passo passo **Lavora con più progetti** dell’IDE. Lì **Aiuto > Guide passo passo** mostra gli stessi passaggi e segna quelli che hai già completato. Non è disponibile nella versione web.

## 1. Crea un programma {#create}

Scegli "App console" (Console App), inserisci un nome e crea la soluzione.

Pulsante nell’IDE: **Nuova soluzione**

## 2. Aggiungi una libreria di classi {#library}

Fai clic con il pulsante destro sulla soluzione nel riquadro "Progetti" e scegli Aggiungi > Nuovo progetto. Scegli "Libreria di classi" (Class Library) e chiamala Greetings. La sua versione di .NET non deve essere più recente di quella del programma.

Poi segna questo passaggio come completato.

## 3. Scrivi una classe al suo interno {#class}

Apri il file Class1.cs (Class1.vb) di Greetings e sostituisci il testo con queste righe:

C#:

```csharp
public static class Greeter
{
    public static string Hello(string name) => $"Hello, {name}!";
}
```

Visual Basic:

```vb
Public Module Greeter
    Public Function Hello(name As String) As String
        Return $"Hello, {name}!"
    End Function
End Module
```

public la rende visibile agli altri progetti.

Poi segna questo passaggio come completato.

## 4. Aggiungi un riferimento {#reference}

Fai clic con il pulsante destro sul progetto del tuo programma e scegli "Aggiungi riferimento". Nella scheda "Progetti", seleziona la casella di Greetings e scegli "Aggiungi".

Poi segna questo passaggio come completato.

## 5. Usa la libreria {#use}

Sostituisci il testo di Program.cs (Program.vb) con queste righe:

C#:

```csharp
Console.WriteLine(Greeter.Hello("OpenDevelop"));
```

Visual Basic:

```vb
Module Program
    Sub Main()
        Console.WriteLine(Greetings.Greeter.Hello("OpenDevelop"))
    End Sub
End Module
```

Poi segna questo passaggio come completato.

## 6. Esegui il programma {#run}

Premi F5. OpenDevelop compila prima Greetings, perché il programma vi fa riferimento, e poi avvia il programma. Per avviare un altro progetto, fai clic con il pulsante destro su di esso e scegli "Imposta come Progetto Iniziale".

Pulsante nell’IDE: **Avvia debug**

## Altre informazioni {#read-more}

- [Several projects in one solution](../../../manual/several-projects.md)
- [Progetti e soluzioni](../projects.md)
