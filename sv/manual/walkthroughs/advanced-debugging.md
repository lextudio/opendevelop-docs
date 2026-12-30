<!-- Skapad från OpenDevelop av scripts/generate-walkthroughs.mjs. Redigera inte: ändra texten i IDE:n. -->

# Avancerad felsökning

Villkor, loggpunkter, undantag, trådar, Hot Reload och mer.

Det här är genomgången **Avancerad felsökning** i IDE:n. Där visar **Hjälp > Genomgångar** samma steg och bockar av det du har gjort. Den finns inte i webbversionen.

## 1. Förbered ett program {#prepare}

Skapa ett konsolprogram i C# och ersätt texten i Program.cs med dessa rader:

```csharp
int total = 0;
for (int i = 1; i <= 100; i++)
    total += Square(i);
Console.WriteLine(total);

static int Square(int n)
{
    return n * n;
}
```

## 2. Stanna bara när det behövs {#condition}

Klicka i marginalen till vänster om raden med total += Square(i) för att sätta en brytpunkt och högerklicka sedan på den. Välj "Villkorlig", skriv i == 50 och tryck på F5. Programmet stannar bara i det 50:e varvet.

## 3. Granska och ändra värden {#inspect}

Sätt markören på total och tryck på Skift+F9. Snabbövervakning visar värdet och beräknar även uttryck som total / i. I panelen "Lokala variabler" (Visa > Felsök > Lokala variabler) kan du ge i ett annat värde; programmet fortsätter med det.

## 4. Stega dit du vill {#step}

F11 går in i Square, Skift+F11 går ut igen, F10 går förbi ett anrop. Högerklicka på en rad och välj "Kör till markören" för att gå dit direkt, eller "Ange aktuell instruktion" för att fortsätta därifrån utan att köra raderna däremellan.

## 5. Skriv till utdata i stället för att stanna {#log}

Högerklicka på brytpunkten, ta bort villkoret, välj "Logg" och ange den här texten:

```text
{i}: {total}
```

Tryck på F5. Programmet stannar inte, och panelen "Utdata" visar värdena för varje varv.

## 6. Stanna vid undantag {#exceptions}

Felsökaren stannar vid ett undantag som ingen hanterar och visar ett kort med dess typ och meddelande. Om den även ska stanna vid hanterade undantag slår du på "Pausa vid hanterade undantag" i "Verktyg > Inställningar > Felsökning". Med "Välj undantag" väljer du vilka.

## 7. Titta på trådar och uppgifter {#threads}

När ett program är pausat finns det paneler för detta under "Visa > Felsök": "Parallella stackar" ritar alla trådars anrop i en bild, "Uppgifter" listar asynkront arbete som inte är klart och "Trådar" låter dig byta till en tråd eller frysa den.

## 8. Ändra koden medan programmet körs {#hot-reload}

Stoppa programmet och ersätt raderna ovanför Square med dessa:

```csharp
while (true)
{
    Console.WriteLine(Square(3));
    Thread.Sleep(1000);
}
```

Tryck på F5. Ändra sedan n \* n till n + n och välj "Felsök > Tillämpa Hot Reload-ändringar". Programmet som körs skriver ut det nya resultatet.

## 9. Felsök ett program som redan körs {#attach}

"Felsök > Anslut till process" ansluter till ett .NET-program som körs, och "Koppla från" låter det köra vidare. "Felsök > Spara dump som" sparar tillståndet för ett pausat program i en fil, som du senare öppnar med "Felsök minnesdump".

## 10. Gå vidare {#more}

Handboken beskriver felsökarens alla fönster och kommandon.

[Öppna handboken](../debugging.md)
