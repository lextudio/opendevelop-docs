# DevFlow

DevFlow lar et program eller et skript se på et kjørende skrivebordsprogram og betjene det: lese treet av kontrollene, ta skjermbilde, klikke, skrive og kalle funksjoner som programmet tilbyr til dette formålet. OpenDevelop bruker det til å teste seg selv, og det kan gjøre det samme for ditt eget program.

## Slik virker det {#how-it-works}

Et program som inneholder en DevFlow-**agent**, starter en liten webserver på den lokale maskinen. Serveren besvarer HTTP-forespørsler med JSON. Alt som kan sende HTTP-forespørsler, kan deretter bruke den: et skallskript, en test eller en KI-kodeassistent. Serveren lytter på `localhost`; den er ikke ment å kunne nås fra andre datamaskiner.

Delene er:

| Del | Hva den gjør |
|---|---|
| Agent | En NuGet-pakke som du legger til i programmet ditt. Den har webserveren og kjenner UI-rammeverket ditt. |
| HTTP-API | Forespørslene som en agent besvarer. Se [HTTP-API-et](http-api.md). |
| Egendefinerte handlinger | Funksjoner i din egen kode som du merker, slik at den som kaller, kan starte dem med navn. |
| Driver | Et .NET-klientbibliotek for HTTP-API-et. |
| Kommandolinjeverktøy | En `devflow`-kommando som pakker inn API-et. Hvert UI-rammeverk har sitt eget verktøy. |
| Inspektør og megler | En visning i nettleseren av et kjørende program, og en bakgrunnstjeneste som finner agentene på en maskin. |

Sidene sier for hver forespørsel om den ble kjørt for dem. Kommandolinjeverktøyene, inspektøren og megleren ble ikke prøvd i det hele tatt.

## Agentene {#the-agents}

Det finnes én agentpakke for hvert UI-rammeverk. Kildekoden ligger i [ui-labs-repositoriet](https://github.com/lextudio/ui-labs).

| Pakke | For |
|---|---|
| `LeXtudio.DevFlow.Agent.WPF` | Microsoft WPF |
| `LeXtudio.DevFlow.Agent.WinForms` | Microsoft Windows Forms |
| `LeXtudio.DevFlow.Agent.Wpf.OpenAvalon` | OpenAvalon (WPF) |
| `LeXtudio.DevFlow.Agent.WinForms.OpenAvalon` | OpenAvalon (Windows Forms) |
| `LeXtudio.DevFlow.Agent.Uno` | Uno Platform og WinUI 3 |
| `LeXtudio.DevFlow.Agent.MewUI` | MewUI |
| `LeXtudio.DevFlow.Agent.Jalium` | Jalium |

Alle besvarer de samme forespørslene, så et skript som virker med én, virker med de andre.

## Veien videre {#where-to-go-next}

- [Legg til DevFlow i programmet ditt](add-to-your-app.md): pakken, tre linjer med kode og en første forespørsel.
- [HTTP-API-et](http-api.md): alle forespørsler, og leien som den som kaller, trenger før noe endres.
- [Automatisere OpenDevelop](opendevelop.md): start IDE-en for et skript og bruk handlingene den tilbyr.
