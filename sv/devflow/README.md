# DevFlow

Med DevFlow kan ett program eller ett skript titta på ett skrivbordsprogram som körs och styra det: läsa trädet med dess kontroller, ta en skärmbild, klicka, skriva och anropa funktioner som programmet erbjuder för detta ändamål. OpenDevelop använder det för att testa sig självt, och det kan göra detsamma för ditt eget program.

## Så fungerar det {#how-it-works}

Ett program som innehåller en DevFlow-**agent** startar en liten webbserver på den lokala datorn. Servern svarar på HTTP-förfrågningar med JSON. Allt som kan skicka HTTP-förfrågningar kan sedan använda den: ett skalskript, ett test eller en AI-kodassistent. Servern lyssnar på `localhost`; den är inte avsedd att nås från andra datorer.

Delarna är:

| Del | Vad den gör |
|---|---|
| Agent | Ett NuGet-paket som du lägger till i ditt program. Det innehåller webbservern och känner till ditt UI-ramverk. |
| HTTP-API | De förfrågningar som en agent svarar på. Se [HTTP-API:et](http-api.md). |
| Anpassade åtgärder | Funktioner i din egen kod som du markerar så att en anropare kan anropa dem med namn. |
| Drivrutin | Ett .NET-klientbibliotek för HTTP-API:et. |
| Kommandoradsverktyg | Ett `devflow`-kommando som kapslar in API:et. Varje UI-ramverk har sitt eget verktyg. |
| Inspektör och förmedlare | En webbläsarvy över ett program som körs, och en bakgrundstjänst som hittar agenterna på en dator. |

Sidorna anger för varje förfrågan om den har körts för dem. Kommandoradsverktygen, inspektören och förmedlaren har inte provats alls.

## Agenterna {#the-agents}

Det finns ett agentpaket för varje UI-ramverk. Källkoden finns i [lagringsplatsen ui-labs](https://github.com/lextudio/ui-labs).

| Paket | För |
|---|---|
| `LeXtudio.DevFlow.Agent.WPF` | Microsoft WPF |
| `LeXtudio.DevFlow.Agent.WinForms` | Microsoft Windows Forms |
| `LeXtudio.DevFlow.Agent.Wpf.OpenAvalon` | OpenAvalon (WPF) |
| `LeXtudio.DevFlow.Agent.WinForms.OpenAvalon` | OpenAvalon (Windows Forms) |
| `LeXtudio.DevFlow.Agent.Uno` | Uno Platform och WinUI 3 |
| `LeXtudio.DevFlow.Agent.MewUI` | MewUI |
| `LeXtudio.DevFlow.Agent.Jalium` | Jalium |

Alla svarar på samma förfrågningar, så ett skript som fungerar med en fungerar med de andra.

## Vart du går härnäst {#where-to-go-next}

- [Lägg till DevFlow i ditt program](add-to-your-app.md): paketet, tre rader kod och en första förfrågan.
- [HTTP-API:et](http-api.md): alla förfrågningar, och det lån som en anropare behöver innan den ändrar något.
- [Automatisera OpenDevelop](opendevelop.md): starta utvecklingsmiljön för ett skript och använd de åtgärder som den erbjuder.
