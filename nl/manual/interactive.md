# C# en F# Interactive

Een interactief venster voert code uit zodra u die invoert, zonder project. Gebruik het om een expressie of een paar regels van een bestand uit te proberen. OpenDevelop heeft **C# Interactive** en **F# Interactive**, beide in het venster [**Terminal**](terminal.md).

Beide maken vanaf 6.0.0 deel uit van OpenDevelop. Oudere versies hebben geen C# Interactive, en hun F# Interactive heeft `fsi.exe` van het .NET Framework nodig, dus werkt het niet op macOS en Linux.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Gebruik een rondleiding om de stappen in de IDE te volgen: [C# meteen proberen](walkthroughs/csharp-interactive.md), [F# leren](walkthroughs/learn-fsharp.md).
<!-- /walkthroughs -->

## Openen {#open}

Kies **Weergave > C# Interactive** of **Weergave > F# Interactive**. Het draait met de .NET SDK die is geselecteerd in **Extra > Opties > .NET SDK**, zie [.NET SDK’s](dotnet-sdks.md). Het werkt in de map van de geopende oplossing of in de geopende map.

Dit voert code uit, dus start het niet zolang de map in de Beperkte modus is. Zie [Werkruimtevertrouwen](workspace-trust.md).

## Code invoeren {#enter-code}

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

- Laat in C# de laatste puntkomma weg om de waarde van een expressie te zien. Een regel met een puntkomma toont niets.
- Wat u definieert, blijft beschikbaar voor de volgende invoer.
- Een invoer die niet volledig is, gaat verder op de volgende regel, die met een punt begint. Ze wordt uitgevoerd wanneer ze volledig is.
- C# Interactive kent de naamruimten van een nieuw consoleproject, dus `List<int>` of `File` hebben geen `using` nodig.
- Beëindig in F# een invoer met `;;`.

## Code vanuit de editor verzenden {#send-code}

Selecteer code in een C#- of F#-bestand en druk op **Alt+Enter**, of kies **Verzenden naar C# Interactive** of **Verzenden naar F# Interactive** in het snelmenu van de editor of in het menu **Bewerken**. Op een Mac is Alt de Option-toets.

Zonder selectie verzendt OpenDevelop de regel van de cursor en zet de cursor op de volgende regel, zodat u de toets herhaaldelijk kunt indrukken om door een bestand te gaan. Het venster wordt geopend als het nog niet open is, en het toetsenbord blijft in de editor. Voor F# voegt OpenDevelop de `;;` toe.

C# Interactive kent uw project niet: het heeft geen verwijzingen naar de eigen typen van het project of de pakketten ervan.

## Opdrachten van C# Interactive {#commands}

| Opdracht of toets | Wat het doet |
|---|---|
| `#help` | Toont de opdrachten en de map en de .NET-versie |
| `#reset` | Vergeet alles en begint opnieuw |
| `#clear` | Maakt het scherm leeg |
| `#r "path.dll"` | Voegt een verwijzing toe |
| `#load "file.csx"` | Voert een bestand uit in het venster |
| `#exit` | Beëindigt het |
| Tab | Voltooit een naam |
| Alt+Up, Alt+Down | Eerdere en latere invoer |
| Ctrl+C | Stopt de code die wordt uitgevoerd |

Als code niet binnen twee seconden na Ctrl+C stopt, start C# Interactive opnieuw en gaan de variabelen verloren. Een oneindige lus doet dit.

F# Interactive is `dotnet fsi` van de SDK. `#help;;` toont de opdrachten en `#quit;;` beëindigt het. Verzend opnieuw code om een nieuwe te starten.

Debug het bestand als u op onderbrekingspunten wilt stoppen: zie [op C#-bestanden gebaseerde apps](projects.md#file-based-apps).

## Wat ik heb uitgeprobeerd {#what-i-tried}

Op macOS met Apple silicon en .NET SDK 11, met een testversie van 6.0.0: beide vensters, Alt+Enter per regel in beide talen, een C#-fout en een uitzondering, `#help`, Ctrl+C in een oneindige lus en F# Interactive opnieuw starten na `#quit;;`. `#r`, `#load`, `#reset`, voltooiing en Windows en Linux heb ik niet uitgeprobeerd.
