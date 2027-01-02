# AWS Lambda

Il componente aggiuntivo AWS Lambda mostra lo stato dello strumento da riga di comando di AWS (`aws`), elenca le tue funzioni Lambda e i relativi log e distribuisce un progetto su Lambda. È un front-end per `aws` e `dotnet lambda`: non contiene nessuno dei due, e non chiede né memorizza mai una password, una chiave o un token.

> **Nuovo e in anteprima.** Il componente aggiuntivo fa parte della release `v6.0.2` di [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) e funziona con OpenDevelop 6.0.0 e versioni successive. Installalo da **Gestione componenti aggiuntivi**, come descritto in [Componenti aggiuntivi extra](extra-addins.md).

## Che cosa serve prima di tutto {#what-you-need-first}

- La [AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html), con accesso effettuato (ad esempio con `aws sso login`) e con una regione predefinita. Il componente aggiuntivo cerca `aws` in `PATH` e nelle cartelle di installazione abituali.
- Per la distribuzione, lo strumento globale **Amazon.Lambda.Tools** (`dotnet tool install -g Amazon.Lambda.Tools`), un ruolo IAM esistente per la funzione e un progetto aperto in una cartella attendibile. Lambda è un servizio a pagamento, anche quando l'uso resta entro la quota gratuita.

## Indicare a OpenDevelop dove si trova aws {#tell-opendevelop-where-aws-is}

Se `aws` è installato in un posto in cui il componente aggiuntivo non cerca, sceglilo in **Strumenti > Opzioni > Strumenti > AWS Lambda**. La pagina mostra che cosa trova la ricerca automatica. Un file che scegli viene usato in via esclusiva: se non esiste, la finestra lo dice.

## Esaminare le funzioni {#look-at-your-functions}

1. Scegli **Strumenti > AWS Lambda**. La finestra mostra la versione di `aws`, l'account, la regione e con quale identità hai effettuato l'accesso.
2. Se non c'è alcuna identità, scegli **Accedi (SSO)**. Esegue `aws sso login` nel riquadro **Terminale**.
3. L'elenco mostra le funzioni Lambda della regione. Selezionane una per vederne runtime, stato, memoria e ARN, usa **Log** per stampare l'ultima ora del suo log nella finestra **Output**, oppure **Copia ARN**.

Quando `aws` segnala un errore, come un'autorizzazione mancante, la finestra mostra il suo messaggio in basso.

## Distribuire un progetto {#deploy-a-project}

Seleziona un progetto nel riquadro **Progetti** e scegli **Strumenti > Distribuisci su Lambda**. Il componente aggiuntivo chiede un nome per la funzione, una regione e il **nome** del ruolo IAM (non il suo ARN), mostra il comando `dotnet lambda deploy-function` esatto e l'account che userà, e lo esegue nel riquadro **Terminale** dopo la tua conferma. Il componente aggiuntivo non crea il ruolo e non vede il risultato: scegli poi **Aggiorna**.

## Che cosa è stato provato {#what-was-tried}

La finestra, l'elenco delle funzioni, i log e la riga di errore sono stati provati in OpenDevelop 6.0 su macOS con un sostituto di `aws` che dà risposte fisse. L'output dei veri `aws` e `dotnet lambda` **non** è stato verificato: non erano installati sul computer, quindi l'interpretazione segue la documentazione di AWS. **Distribuisci su Lambda** non è stato eseguito su AWS. Windows e Linux non sono stati provati.
