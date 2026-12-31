# C# och F# Interactive

Ett interaktivt fönster kör kod när du matar in den, utan projekt. Använd det för att prova ett uttryck eller några rader ur en fil. OpenDevelop har **C# Interactive** och **F# Interactive**, båda i panelen [**Terminal**](terminal.md).

Båda ingår i OpenDevelop från 6.0.0. Äldre versioner har inget C# Interactive, och deras F# Interactive kräver `fsi.exe` från .NET Framework, så det fungerar inte på macOS och Linux.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Använd en genomgång för att följa stegen i IDE:n: [Prova C# direkt](walkthroughs/csharp-interactive.md), [Lär dig F#](walkthroughs/learn-fsharp.md).
<!-- /walkthroughs -->

## Öppna ett {#open}

Välj **Visa > C# Interactive** eller **Visa > F# Interactive**. Det körs med det .NET SDK som är valt under **Verktyg > Inställningar > .NET SDK**, se [.NET SDK](dotnet-sdks.md). Det arbetar i den öppna lösningens mapp, eller i den öppna mappen.

Detta kör kod, så det startar inte så länge mappen är i Begränsat läge. Se [Förtroende för arbetsyta](workspace-trust.md).

## Mata in kod {#enter-code}

```text
C# Interactive (.NET 11.0.1). #help lists the commands.
> var a = 20;
> a + 1
21
> int F(int x)
. { return x * 2; }
> F(a)
40
```

- I C# utelämnar du det sista semikolonet för att se värdet av ett uttryck. En rad med semikolon visar ingenting.
- Det du definierar finns kvar för nästa inmatningar.
- En inmatning som inte är fullständig fortsätter på nästa rad, som börjar med en punkt. Den körs när den är fullständig.
- C# Interactive känner till namnrymderna i ett nytt konsolprojekt, så `List<int>` eller `File` behöver inget `using`.
- I F# avslutar du en inmatning med `;;`.

## Skicka kod från redigeraren {#send-code}

Markera kod i en C#- eller F#-fil och tryck på **Alt+Enter**, eller välj **Skicka till C# Interactive** eller **Skicka till F# Interactive** på redigerarens högerklicksmeny eller på menyn **Redigera**. På en Mac är Alt Option-tangenten.

Utan markering skickar OpenDevelop raden med insättningspunkten och flyttar insättningspunkten till nästa rad, så du kan trycka på tangenten upprepade gånger för att gå igenom en fil. Fönstret öppnas om det inte redan är öppet, och tangentbordet stannar kvar i redigeraren. För F# lägger OpenDevelop till `;;`.

C# Interactive känner inte till ditt projekt: det har inga referenser till projektets egna typer eller dess paket.

## Kommandon i C# Interactive {#commands}

| Kommando eller tangent | Vad det gör |
|---|---|
| `#help` | Listar kommandona och visar mappen och .NET-versionen |
| `#reset` | Glömmer allt och börjar om |
| `#clear` | Tömmer skärmen |
| `#r "path.dll"` | Lägger till en referens |
| `#load "file.csx"` | Kör en fil i fönstret |
| `#exit` | Avslutar det |
| Tab | Kompletterar ett namn |
| Alt+uppil, Alt+nedpil | Tidigare och senare inmatningar |
| Ctrl+C | Stoppar koden som körs |

Om koden inte stannar inom två sekunder efter Ctrl+C startar C# Interactive om och dess variabler går förlorade. En oändlig slinga gör detta.

F# Interactive är `dotnet fsi` från SDK:t. `#help;;` listar dess kommandon och `#quit;;` avslutar det. Skicka kod igen för att starta ett nytt.

För att stanna vid brytpunkter felsöker du filen i stället: se [filbaserade C#-appar](projects.md#file-based-apps).

## Vad jag har provat {#what-i-tried}

På macOS med Apple silicon och .NET SDK 11, med en testversion av 6.0.0: båda fönstren, Alt+Enter rad för rad i båda språken, ett C#-fel och ett undantag, `#help`, Ctrl+C i en oändlig slinga, och att starta F# Interactive igen efter `#quit;;`. Jag har inte provat `#r`, `#load`, `#reset`, komplettering eller Windows och Linux.
