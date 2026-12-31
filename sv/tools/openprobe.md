# OpenProbe {#openprobe}

OpenProbe profilerar .NET-program. Det är OpenDevelops Profilerare-tillägg för sig, utan utvecklingsmiljön. Läs först [Fristående verktyg](README.md) för att se vilket skick det är i: det har byggts och provats endast på macOS med Apple silicon, och inget går att ladda ned ännu.

## Vad du kan göra {#what-you-can-do}

- **Profile Program:** starta ett program, med dess argument och arbetskatalog, och spela in det från dess första instruktion. Programmet är en körbar fil, en programvärd eller en .NET-`.dll`. Välj profilering av **CPU** eller **allokering**. Utvecklingsmiljön har nu också det här kommandot, under **Analys > Profilerare**.
- **Anslut till en process som körs,** för profilering av CPU eller allokering.
- Använd en **diagnostikport** för att vänta på ett program som du startar själv.
- Ta en **ögonblicksbild av heapen** eller en **minnesdump** av en process.
- Öppna `.nettrace`-, `.gcdump`- och dumpfiler och läs dem med Insights.

## Vad det saknar {#what-it-does-not-have}

Kommandon som behöver ett projekt eller felsökaren är dolda i OpenProbe. I utvecklingsmiljön är **Profile Selected Tests** ett exempel.

## Inte provat {#not-tried}

- Windows och Linux.
- Den här sidan säger inte vilka program och körmiljöer det kan profilera. Jag har inte testat det för den här sidan.

## Se även {#see-also}

- [Extra tillägg](../manual/extra-addins.md): Profileraren i utvecklingsmiljön, och vad som fungerar där.
