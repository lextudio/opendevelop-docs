<!-- Generato da OpenDevelop con scripts/generate-walkthroughs.mjs. Non modificare: cambia il testo nell’IDE. -->

# Pubblica un componente aggiuntivo

Crea il pacchetto del tuo componente aggiuntivo, testalo e permetti agli altri di installarlo da GitHub.

Questa è la guida passo passo **Pubblica un componente aggiuntivo** dell’IDE. Lì **Aiuto > Guide passo passo** mostra gli stessi passaggi e segna quelli che hai già completato. Non è disponibile nella versione web.

## 1. Apri il tuo componente aggiuntivo {#open}

Apri la soluzione di un componente aggiuntivo che funziona. La guida "Scrivi un semplice componente aggiuntivo" mostra come scriverne uno.

## 2. Crea il pacchetto {#pack}

Fai clic con il pulsante destro sul progetto, scegli "Apri nel terminale" e inserisci questo comando:

```bash
dotnet build -c Release -t:PackOdAddin -p:OpenDevelopDistributionBuild=true -p:OpenDevelopAddinReleaseVersion=1.0.0
```

La cartella bin/odaddin contiene ora un file con il nome del progetto che termina con .odaddin.

Poi segna questo passaggio come completato.

## 3. Testa il pacchetto {#test}

Apri Strumenti > Gestione componenti aggiuntivi, scegli "Installa da archivio" e seleziona il file. Riavvia OpenDevelop e prova il tuo componente aggiuntivo come faranno i tuoi utenti.

Poi segna questo passaggio come completato.

## 4. Pubblicalo su GitHub {#release}

Metti il codice in un repository GitHub pubblico. Crea lì una release con il tag v1.0.0 e allega il file, sul sito web o con la CLI di GitHub:

```bash
gh release create v1.0.0 bin/odaddin/MyExtension.odaddin
```

Il tag deve corrispondere alla versione del pacchetto.

Poi segna questo passaggio come completato.

## 5. Spiega agli altri come installarlo {#users}

Gli utenti inseriscono il tuo repository come owner/name in Strumenti > Opzioni > Componenti aggiuntivi > Repository attendibili. Gestione componenti aggiuntivi offre allora il tuo componente aggiuntivo e i suoi aggiornamenti. Un componente aggiuntivo ha tutti i diritti del suo utente, quindi di' chi sei.

Poi segna questo passaggio come completato.

## 6. Continua a imparare {#more}

La guida elenca le regole per le versioni e gli altri modi di pubblicare.

[Apri la guida](../../../extensibility/publishing.md)

## Altre informazioni {#read-more}

- [AddIns](../../../manual/addins.md)
