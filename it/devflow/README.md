# DevFlow

DevFlow permette a un programma o a uno script di esaminare un'applicazione desktop in esecuzione e di comandarla: leggere l'albero dei suoi controlli, acquisire uno screenshot, fare clic, digitare e chiamare funzioni che l'applicazione offre a questo scopo. OpenDevelop lo usa per testare se stesso, e può fare lo stesso per la tua applicazione.

## Come funziona {#how-it-works}

Un'applicazione che include un **agente** DevFlow avvia un piccolo server web sul computer locale. Il server risponde alle richieste HTTP con JSON. Qualsiasi cosa sappia inviare richieste HTTP può quindi usarlo: uno script di shell, un test o un assistente di programmazione basato su IA. Il server è in ascolto su `localhost`; non è pensato per essere raggiungibile da altri computer.

Le parti sono:

| Parte | Che cosa fa |
|---|---|
| Agente | Un pacchetto NuGet che aggiungi alla tua applicazione. Ospita il server web e conosce il tuo framework UI. |
| API HTTP | Le richieste a cui un agente risponde. Vedi [L'API HTTP](http-api.md). |
| Azioni personalizzate | Funzioni del tuo codice che contrassegni in modo che un chiamante possa invocarle per nome. |
| Driver | Una libreria client .NET per l'API HTTP. |
| Strumenti da riga di comando | Un comando `devflow` che racchiude l'API. Ogni framework UI ha il proprio strumento. |
| Inspector e broker | Una vista nel browser di un'applicazione in esecuzione, e un servizio in background che trova gli agenti su un computer. |

Le pagine indicano per ogni richiesta se è stata eseguita per la loro stesura. Gli strumenti da riga di comando, l'inspector e il broker non sono stati provati affatto.

## Gli agenti {#the-agents}

C'è un pacchetto agente per ogni framework UI. I sorgenti si trovano nel [repository ui-labs](https://github.com/lextudio/ui-labs).

| Pacchetto | Per |
|---|---|
| `LeXtudio.DevFlow.Agent.WPF` | Microsoft WPF |
| `LeXtudio.DevFlow.Agent.WinForms` | Microsoft Windows Forms |
| `LeXtudio.DevFlow.Agent.Wpf.OpenAvalon` | OpenAvalon (WPF) |
| `LeXtudio.DevFlow.Agent.WinForms.OpenAvalon` | OpenAvalon (Windows Forms) |
| `LeXtudio.DevFlow.Agent.Uno` | Uno Platform e WinUI 3 |
| `LeXtudio.DevFlow.Agent.MewUI` | MewUI |
| `LeXtudio.DevFlow.Agent.Jalium` | Jalium |

Tutti rispondono alle stesse richieste, quindi uno script che funziona con uno funziona anche con gli altri.

## Come proseguire {#where-to-go-next}

- [Aggiungere DevFlow alla tua applicazione](add-to-your-app.md): il pacchetto, tre righe di codice e una prima richiesta.
- [L'API HTTP](http-api.md): tutte le richieste, e il lease di cui un chiamante ha bisogno prima di modificare qualcosa.
- [Automatizzare OpenDevelop](opendevelop.md): avvia l'IDE per uno script e usa le azioni che offre.
