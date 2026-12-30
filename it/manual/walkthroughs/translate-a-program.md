<!-- Generato da OpenDevelop con scripts/generate-walkthroughs.mjs. Non modificare: cambia il testo nell’IDE. -->

# Traduci un programma

Tieni i testi di un programma in un file a sé e traducili nel Traduttore.

Questa è la guida passo passo **Traduci un programma** dell’IDE. Lì **Aiuto > Guide passo passo** mostra gli stessi passaggi e segna quelli che hai già completato. Non è disponibile nella versione web.

## 1. Crea un programma {#create}

Scegli File > Nuovo > Soluzione. Nella finestra, scegli "App console" (Console App), inserisci un nome e crea la soluzione.

## 2. Metti i testi in un file {#texts}

Fai clic con il pulsante destro sul progetto, scegli Aggiungi > Nuovo elemento e crea un file di risorse vuoto chiamato Text.resx. Aprilo come testo e aggiungi queste righe sopra \</root>:

```xml
<data name="Greeting" xml:space="preserve">
  <value>Hello, {0}!</value>
</data>
```

Poi segna questo passaggio come completato.

## 3. Aggiungi una lingua {#language}

Crea un secondo file di risorse vuoto chiamato Text.fr.resx. Le lettere prima di .resx indicano la lingua; fr è il francese.

Poi segna questo passaggio come completato.

## 4. Traduci {#translate}

Apri Text.fr.resx e scegli la sua scheda "Traduttore". Greeting è elencato come "Non tradotto". Selezionalo, scrivi la traduzione e salva il file:

```text
Bonjour, {0} !
```

Se ometti la parte tra parentesi graffe, il Traduttore segnala un problema.

Poi segna questo passaggio come completato.

## 5. Usa la traduzione {#run}

Sostituisci il testo di Program.cs (Program.vb) con queste righe e premi F5. Il programma saluta in francese:

C#:

```csharp
using System.Globalization;
using System.Resources;

var assembly = typeof(Program).Assembly;
var texts = new ResourceManager(assembly.GetName().Name + ".Text", assembly);
CultureInfo.CurrentUICulture = new CultureInfo("fr");
Console.WriteLine(texts.GetString("Greeting")!, "Ada");
```

Visual Basic:

```vb
Imports System.Globalization
Imports System.Resources

Module Program
    Sub Main()
        Dim assembly = GetType(Program).Assembly
        Dim texts As New ResourceManager(assembly.GetName().Name & ".Text", assembly)
        CultureInfo.CurrentUICulture = New CultureInfo("fr")
        Console.WriteLine(texts.GetString("Greeting"), "Ada")
    End Sub
End Module
```

Senza la riga con CurrentUICulture, un programma segue la lingua del sistema.

## 6. Continua a imparare {#more}

Un progetto di traduzione mostra i testi di molti file in un unico elenco, mantiene uguali i termini e registra chi ha controllato un testo.

[Apri il manuale](../../../manual/translation-projects.md)

## Altre informazioni {#read-more}

- [Translate .resx files](../../../manual/translator.md)
