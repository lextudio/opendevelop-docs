---
description: Scarica e installa OpenDevelop su Windows, macOS o Ubuntu e scegli il runtime .NET e l'SDK necessari.
---

# Installare OpenDevelop

Per provare OpenDevelop senza installare nulla, apri la [versione web](web.md) in Chrome o Edge. È un'anteprima e non è stabile come la versione che installi.

## Che cosa serve {#what-you-need}

- Un computer con Windows, macOS o Ubuntu. Vedi [Sistemi supportati](#supported-systems). Le versioni per [tablet Android](../features/mobile-and-web.md#on-an-android-tablet) e [iPad](../features/mobile-and-web.md#on-the-ipad) arriveranno presto.
- Il [runtime .NET 11](https://dotnet.microsoft.com/download/dotnet/11.0), che esegue OpenDevelop stesso.
- Un .NET SDK, che compila i tuoi progetti. Il programma di installazione dell'SDK include il runtime corrispondente, quindi il .NET 11 SDK copre entrambi. I nuovi progetti hanno come destinazione .NET 10 se è installato anche il suo runtime, altrimenti la versione più recente disponibile.
- Per i progetti che hai già: devono essere [in stile SDK](projects.md#sdk-style). I file di progetto più vecchi non sono supportati.

## Sistemi supportati {#supported-systems}

| Sistema | Processore | Supporto |
|---|---|---|
| Windows | x64, ARM64 | Ufficiale |
| macOS | Apple silicon | Ufficiale |
| Ubuntu 26.04 o versione successiva | x64, ARM64 | Ufficiale |
| Altre distribuzioni Linux | x64, ARM64 | Senza garanzie |

**Ufficiale** significa che compiliamo e testiamo OpenDevelop per questo sistema e lavoriamo sugli errori che vi si verificano.

**Senza garanzie** significa che OpenDevelop può funzionare, ma non lo testiamo su questi sistemi. La distribuzione deve avere glibc 2.43 o versione successiva. Puoi segnalare un errore, ma non promettiamo una correzione. Se l'errore si verifica anche su Ubuntu, indicalo nella segnalazione.

Quello che questo manuale dice sull'IDE su Linux vale per Ubuntu.

## Scaricare e avviare {#download-and-start}

Scarica il file per il tuo sistema dalla [pagina delle versioni](https://github.com/lextudio/OpenDevelop/releases) e leggi i problemi noti nelle note sulla versione.

**Windows.** Estrai `OpenDevelop-win.7z`. Windows 11 apre da solo i file `.7z`; le versioni precedenti richiedono 7-Zip. Esegui `OpenDevelop.exe`, oppure `OpenDevelopARM64.exe` su un computer ARM64.

Nella pagina delle versioni si trova anche `OpenDevelop-setup.exe` per Windows 11. Scarica OpenDevelop, chiede una cartella e lo installa lì. Usa la versione più recente. Una cartella nel tuo profilo utente non richiede diritti di amministratore. Il programma di installazione non installa .NET: avvisa quando il runtime manca. Se l'IDE non si avvia, vedi [Avviare OpenDevelop su Windows](https://github.com/lextudio/OpenDevelop/blob/master/WINDOWS.md).

**macOS.** Apri `OpenDevelop-macos.dmg` e copia OpenDevelop nella cartella Applicazioni. La prima volta macOS chiede se aprire un programma scaricato da Internet: scegli **Apri**. Dalla versione 6.0.0 OpenDevelop è firmato e Apple lo ha controllato.

Se macOS rifiuta di aprire una versione precedente, rimuovi il contrassegno di quarantena e avviala di nuovo:

```bash
xattr -d com.apple.quarantine /Applications/OpenDevelop.app
```

**Ubuntu e altre distribuzioni Linux.** Estrai `OpenDevelop-linux-x64.tar.xz` o `OpenDevelop-linux-arm64.tar.xz` ed esegui il file `OpenDevelop` al suo interno. Se non si avvia, vedi [Avviare OpenDevelop su Linux](https://github.com/lextudio/OpenDevelop/blob/master/LINUX.md) per le librerie necessarie.

Dalla versione 6.0.1, lo script di avvio `OpenDevelop` trova anche un SDK .NET che non è nel `PATH`, per esempio in `~/.dotnet`. Se non trova alcun runtime .NET 11, indica che cosa installare.

Le finestre di dialogo che aprono o salvano file e cartelle usano `zenity` o `kdialog`. Se nessuno dei due è installato, queste finestre non compaiono. Su Ubuntu, installane uno con `sudo apt install zenity`.

## Scegliere il .NET SDK {#choose-the-net-sdk}

OpenDevelop compila i tuoi progetti, ne esegue il debug e i test con l'SDK selezionato in **Strumenti > Opzioni > Generale > .NET SDK**. Il valore predefinito è l'SDK installato per l'intero sistema.

La pagina elenca gli SDK trovati da OpenDevelop, fino a .NET SDK 11. Per usarne un altro, ad esempio un SDK più recente o uno che hai estratto in una cartella, scegli **Aggiungi percorso personalizzato...**.

### Strumenti di compilazione in Windows {#build-tools}

In Windows, la stessa pagina ha il gruppo **Strumenti di compilazione**. Stabilisce quale programma compila i progetti .NET:

- **Compila i progetti .NET con l'interfaccia della riga di comando di .NET**, l'impostazione predefinita.
- **Compila i progetti .NET con MSBuild di Visual Studio**. Ripristino, compilazione, ricompilazione, pulizia e pubblicazione vengono quindi eseguiti con quel programma, con l'SDK scelto sopra. La pubblicazione non è stata provata con questa scelta.

Sotto si sceglie il Visual Studio o i Build Tools da usare: **Automatico**, che prende il più recente, uno dell'elenco o una cartella selezionata. I [progetti C++](cpp-projects.md), e i progetti che ne referenziano uno, ne hanno sempre bisogno, qualunque sia la scelta sopra. Se quello selezionato non c'è più, compare un messaggio. OpenDevelop non ne usa un altro al suo posto. La modifica vale subito, senza riavvio.

Con MSBuild, tenere presente quanto segue:

- I progetti F# richiedono il compilatore F#, che si aggiunge con Visual Studio Installer. Senza, usare l'interfaccia della riga di comando di .NET.
- Se il Visual Studio è troppo vecchio per l'SDK scelto, OpenDevelop prende dalla stessa cartella il più recente degli SDK precedenti che quel Visual Studio può usare e che è abbastanza nuovo per i progetti. Se non ce n'è, o se `global.json` fissa l'SDK, un messaggio lo segnala. Questo caso non è stato provato.
- Un progetto che usa OpenAvalon richiede la versione di OpenAvalon fornita con OpenDevelop 6.0.1, o una successiva. Le versioni precedenti non si compilano con MSBuild.
- Un progetto con risorse in una seconda lingua può fermarsi con `MSB3086`. Vedere [Risoluzione dei problemi](troubleshooting.md#al-exe).

## Aggiornamenti {#updates}

**Aiuto > Controlla aggiornamenti** cerca una versione più recente. Per aggiornare, scarica la nuova versione e sostituisci quella vecchia. Le tue impostazioni sono conservate in una cartella del tuo account utente, non nella cartella del programma.

::: tip Se hai una versione candidata della 6.0.0
**Controlla aggiornamenti** offre la versione più recente in RC9 e versioni successive. In RC8 e versioni precedenti indica che hai la versione più recente: scaricala tu dalla [pagina delle versioni](https://github.com/lextudio/OpenDevelop/releases).
:::

Se hai installato OpenDevelop su Windows con `OpenDevelop-setup.exe`, eseguilo di nuovo per aggiornare. Puoi rimuovere OpenDevelop in **Impostazioni > App** di Windows.

## Lingua dell'IDE {#language-of-the-ide}

Scegli la lingua dei menu e delle finestre in **Strumenti > Opzioni > Generale > Lingua dell'interfaccia utente**. Oltre all'inglese ce ne sono 21: ceco, cinese (semplificato e tradizionale), coreano, finlandese, francese, giapponese, italiano, norvegese, olandese, polacco, portoghese (Portogallo e Brasile), rumeno, russo, spagnolo (Spagna e Messico), svedese, tedesco, turco e ungherese.

A partire da OpenDevelop 6.0.2 puoi usare anche il pulsante della lingua all'estremità destra della riga dei menu, a sinistra di **Accedi** o del tuo account GitHub. Elenca le lingue con il loro nome, con un segno di spunta su quella attuale, e la scelta ha effetto subito. Il pulsante è pensato per il mouse. Con la tastiera, usa la pagina delle opzioni.

Molti testi sono traduzioni dell'IA che nessun madrelingua ha ancora letto. Segnalaci gli errori nella [issue della tua lingua](https://github.com/lextudio/OpenDevelop/issues?q=is%3Aissue+label%3Afeature%3Alocalization+%22Translation+feedback%22).

Passaggio successivo: [Il tuo primo progetto](first-project.md).
