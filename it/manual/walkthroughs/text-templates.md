<!-- Generato da OpenDevelop con scripts/generate-walkthroughs.mjs. Non modificare: cambia il testo nell’IDE. -->

# Genera codice con un modello

Lascia che un modello T4 scriva codice che sarebbe noioso scrivere a mano.

Questa è la guida passo passo **Genera codice con un modello** dell’IDE. Lì **Aiuto > Guide passo passo** mostra gli stessi passaggi e segna quelli che hai già completato. Non è disponibile nella versione web.

## 1. Crea un programma {#create}

Scegli File > Nuovo > Soluzione. Nella finestra, scegli "App console" (Console App), inserisci un nome e crea la soluzione.

## 2. Scrivi il modello {#template}

Fai clic con il pulsante destro sul progetto nel riquadro "Progetti" e scegli Aggiungi > Nuovo elemento. Scegli "Text Template (.tt)", chiamalo Planets.tt e sostituisci il testo del file con queste righe:

```text
<#@ template language="C#" #>
<#@ output extension=".cs" #>
static class Planets
{
<# foreach (var name in new[] { "Mercury", "Venus", "Earth" }) { #>
    public const string <#= name #> = "<#= name #>";
<# } #>
}
```

Il testo tra \<# e #> è codice C# che viene eseguito. Tutto il resto va nel risultato.

Salva il file, poi segna questo passaggio come completato.

## 3. Esegui il modello {#process}

Il comando esegue tutti i modelli della soluzione e scrive Planets.cs accanto a Planets.tt. Il salvataggio del modello fa la stessa cosa.

Pulsante nell’IDE: **Elabora modelli T4**

## 4. Usa il codice generato {#use}

Sostituisci il testo di Program.cs con questa riga e premi F5. Il programma stampa Earth:

```csharp
Console.WriteLine(Planets.Earth);
```

Aggiungi un pianeta al modello e salvalo, e anche la classe lo avrà. Non modificare mai Planets.cs a mano.

## Altre informazioni {#read-more}

- [Text templates (T4)](../../../manual/text-templates.md)
