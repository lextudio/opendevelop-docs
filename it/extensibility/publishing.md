# Creazione dei pacchetti e pubblicazione

Le estensioni vengono pubblicate come file `.odaddin` su GitHub Releases. Non c'è alcuna registrazione né approvazione centralizzata.

Le estensioni richiedono OpenDevelop 6.0.0 o successivo, quindi indicalo nel README e nelle note di rilascio.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Per seguire i passaggi nell’IDE, usa una guida passo passo: [Pubblica un componente aggiuntivo](../manual/walkthroughs/publish-extension.md).
<!-- /walkthroughs -->

## Creare il pacchetto {#create-the-package}

```bash
dotnet build -c Release -t:PackOdAddin \
  -p:OpenDevelopDistributionBuild=true \
  -p:OpenDevelopAddinReleaseVersion=1.2.3
```

Il risultato è `bin/odaddin/<project name>.odaddin`. La versione viene scritta automaticamente nel manifesto. Deve essere una [versione semantica](https://semver.org/) come `1.2.3` o `1.2.3-rc.1`.

Per provare il pacchetto, scegli **Installa da archivio** in Gestione componenti aggiuntivi.

## Pubblicarlo {#publish-it}

Crea una release in un repository GitHub **pubblico**. Il suo tag è `v` seguito dalla versione del pacchetto:

```bash
gh release create v1.2.3 bin/odaddin/MyExtension.odaddin
```

- Il tag e la versione nel pacchetto devono corrispondere. Altrimenti OpenDevelop non lo installa.
- Mantieni lo stesso nome del file in ogni release. OpenDevelop lo usa per riconoscere l'estensione.
- Una release può contenere più estensioni, che in tal caso ne condividono la versione.
- Contrassegna le versioni di prova come versioni preliminari. Una versione finale di OpenDevelop le mostra solo quando in Gestione componenti aggiuntivi è selezionata **Mostra versioni preliminari**.

## Come la installano gli utenti {#how-users-install-it}

Gli utenti aggiungono il tuo repository, nella forma `owner/repo`, in **Strumenti > Opzioni > Componenti aggiuntivi > Repository attendibili**. Dopodiché Gestione componenti aggiuntivi propone le tue estensioni e i relativi aggiornamenti. Spiega agli utenti perché possono fidarsi di te, perché un'estensione viene eseguita con tutti i loro diritti, anche in un processo proprio.

## Altri modi di pubblicare {#other-ways-to-publish}

Le estensioni utili con licenza MIT possono essere proposte per [opendevelop-addins](https://github.com/lextudio/opendevelop-addins), considerato attendibile per impostazione predefinita. Proponine una con una issue "New add-in proposal" in [lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose). L'approvazione non è garantita. La [guida per i contributi di OpenDevelop](https://github.com/lextudio/OpenDevelop/blob/master/CONTRIBUTING.md) confronta le opzioni.
