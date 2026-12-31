# DevFlow

Mit DevFlow kann ein Programm oder ein Skript eine laufende Desktopanwendung ansehen und bedienen: den Baum ihrer Steuerelemente lesen, einen Screenshot aufnehmen, klicken, tippen und Funktionen aufrufen, die die Anwendung zu diesem Zweck anbietet. OpenDevelop testet sich damit selbst, und es kann dasselbe für Ihre eigene Anwendung tun.

## So funktioniert es {#how-it-works}

Eine Anwendung, die einen DevFlow-**Agent** enthält, startet einen kleinen Webserver auf dem lokalen Rechner. Der Server beantwortet HTTP-Anfragen mit JSON. Alles, was HTTP-Anfragen senden kann, kann ihn dann verwenden: ein Shellskript, ein Test oder ein KI-Programmierassistent. Der Server lauscht auf `localhost`; er ist nicht dafür gedacht, von anderen Computern aus erreichbar zu sein.

Die Bestandteile sind:

| Bestandteil | Was er tut |
|---|---|
| Agent | Ein NuGet-Paket, das Sie Ihrer Anwendung hinzufügen. Er enthält den Webserver und kennt Ihr UI-Framework. |
| HTTP-API | Die Anfragen, die ein Agent beantwortet. Siehe [Die HTTP-API](http-api.md). |
| Benutzerdefinierte Aktionen | Funktionen in Ihrem eigenen Code, die Sie markieren, damit ein Aufrufer sie über ihren Namen aufrufen kann. |
| Treiber | Eine .NET-Clientbibliothek für die HTTP-API. |
| Befehlszeilentools | Ein Befehl `devflow`, der die API kapselt. Jedes UI-Framework hat sein eigenes Tool. |
| Inspektor und Broker | Eine Browseransicht einer laufenden Anwendung und ein Hintergrunddienst, der die Agents auf einem Rechner findet. |

Die Seiten geben für jede Anfrage an, ob sie dafür ausgeführt wurde. Die Befehlszeilentools, der Inspektor und der Broker wurden gar nicht ausprobiert.

## Die Agents {#the-agents}

Für jedes UI-Framework gibt es ein Agent-Paket. Die Quellen liegen im [Repository ui-labs](https://github.com/lextudio/ui-labs).

| Paket | Für |
|---|---|
| `LeXtudio.DevFlow.Agent.WPF` | Microsoft WPF |
| `LeXtudio.DevFlow.Agent.WinForms` | Microsoft Windows Forms |
| `LeXtudio.DevFlow.Agent.Wpf.OpenAvalon` | OpenAvalon (WPF) |
| `LeXtudio.DevFlow.Agent.WinForms.OpenAvalon` | OpenAvalon (Windows Forms) |
| `LeXtudio.DevFlow.Agent.Uno` | Uno Platform und WinUI 3 |
| `LeXtudio.DevFlow.Agent.MewUI` | MewUI |
| `LeXtudio.DevFlow.Agent.Jalium` | Jalium |

Alle beantworten dieselben Anfragen, sodass ein Skript, das mit einem funktioniert, auch mit den anderen funktioniert.

## Wie es weitergeht {#where-to-go-next}

- [DevFlow zu Ihrer Anwendung hinzufügen](add-to-your-app.md): das Paket, drei Zeilen Code und eine erste Anfrage.
- [Die HTTP-API](http-api.md): jede Anfrage und der Lease, den ein Aufrufer braucht, bevor er etwas ändert.
- [OpenDevelop automatisieren](opendevelop.md): die IDE für ein Skript starten und die Aktionen verwenden, die sie anbietet.
