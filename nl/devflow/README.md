# DevFlow

Met DevFlow kan een programma of een script een actieve desktoptoepassing bekijken en bedienen: de boom van de besturingselementen lezen, een schermafbeelding maken, klikken, typen en functies aanroepen die de toepassing hiervoor aanbiedt. OpenDevelop gebruikt het om zichzelf te testen, en het kan hetzelfde doen voor uw eigen toepassing.

## Hoe het werkt {#how-it-works}

Een toepassing die een DevFlow-**agent** bevat, start een kleine webserver op de lokale computer. De server beantwoordt HTTP-aanvragen met JSON. Alles wat HTTP-aanvragen kan verzenden, kan de server daarna gebruiken: een shellscript, een test of een AI-codeerassistent. De server luistert op `localhost`; hij is niet bedoeld om vanaf andere computers bereikbaar te zijn.

De onderdelen zijn:

| Onderdeel | Wat het doet |
|---|---|
| Agent | Een NuGet-pakket dat u aan uw toepassing toevoegt. Het host de webserver en kent uw UI-framework. |
| HTTP-API | De aanvragen die een agent beantwoordt. Zie [De HTTP-API](http-api.md). |
| Aangepaste acties | Functies in uw eigen code die u markeert, zodat een aanroeper ze op naam kan uitvoeren. |
| Stuurprogramma | Een .NET-clientbibliotheek voor de HTTP-API. |
| Opdrachtregelprogramma’s | Een opdracht `devflow` die de API omhult. Elk UI-framework heeft een eigen programma. |
| Inspector en broker | Een browserweergave van een actieve toepassing en een achtergrondservice die de agents op een computer vindt. |

De pagina’s vermelden per aanvraag of deze ervoor is uitgevoerd. De opdrachtregelprogramma’s, de inspector en de broker zijn helemaal niet uitgeprobeerd.

## De agents {#the-agents}

Er is één agentpakket voor elk UI-framework. De broncode staat in de [ui-labs-opslagplaats](https://github.com/lextudio/ui-labs).

| Pakket | Voor |
|---|---|
| `LeXtudio.DevFlow.Agent.WPF` | Microsoft WPF |
| `LeXtudio.DevFlow.Agent.WinForms` | Microsoft Windows Forms |
| `LeXtudio.DevFlow.Agent.Wpf.OpenAvalon` | OpenAvalon (WPF) |
| `LeXtudio.DevFlow.Agent.WinForms.OpenAvalon` | OpenAvalon (Windows Forms) |
| `LeXtudio.DevFlow.Agent.Uno` | Uno Platform en WinUI 3 |
| `LeXtudio.DevFlow.Agent.MewUI` | MewUI |
| `LeXtudio.DevFlow.Agent.Jalium` | Jalium |

Ze beantwoorden allemaal dezelfde aanvragen, dus een script dat met de ene werkt, werkt ook met de andere.

## Waar u verder kunt {#where-to-go-next}

- [DevFlow aan uw toepassing toevoegen](add-to-your-app.md): het pakket, drie regels code en een eerste aanvraag.
- [De HTTP-API](http-api.md): elke aanvraag, en de lease die een aanroeper nodig heeft voordat deze iets wijzigt.
- [OpenDevelop automatiseren](opendevelop.md): de IDE voor een script starten en de acties gebruiken die deze aanbiedt.
