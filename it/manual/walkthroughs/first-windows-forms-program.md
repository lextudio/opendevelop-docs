<!-- Generato da OpenDevelop con scripts/generate-walkthroughs.mjs. Non modificare: cambia il testo nell’IDE. -->

# Il tuo primo programma Windows Forms

Progetta una finestra, fai fare qualcosa a un pulsante ed esegui il debug.

Questa è la guida passo passo **Il tuo primo programma Windows Forms** dell’IDE. Lì **Aiuto > Guide passo passo** mostra gli stessi passaggi e segna quelli che hai già completato.

## 1. Crea un progetto Windows Forms {#create}

Scegli un'applicazione Windows Forms, inserisci un nome e crea la soluzione. "OpenAvalon Windows Forms App" funziona su Windows, macOS e Linux.

Pulsante nell’IDE: **Nuova soluzione**

## 2. Progetta la finestra {#design}

Apri Form1.cs. Trascina un Button dal riquadro "Casella degli strumenti" sul form e cambia il suo Text nel riquadro "Proprietà".

## 3. Fai fare qualcosa al pulsante {#code}

Fai doppio clic sul pulsante nella finestra di progettazione. L'editor apre il gestore Click. Scrivici questa riga:

C#:

```csharp
MessageBox.Show("Hello!");
```

Visual Basic:

```vb
MessageBox.Show("Hello!")
```

Premi F5 e fai clic sul tuo pulsante nella finestra che si apre.

Pulsante nell’IDE: **Avvia debug**

## 4. Fermati a un punto di interruzione {#breakpoint}

Fai clic nel margine a sinistra della riga con MessageBox.Show per impostare un punto di interruzione. Premi F5 e fai di nuovo clic sul pulsante: il programma si ferma su questa riga. F5 continua, F10 passa alla riga successiva.

## Altre informazioni {#read-more}

- [Visual designers](../../../manual/designers.md)
- [Visual Basic and F# with WPF and Windows Forms](../../../manual/vb-fsharp-desktop.md)
