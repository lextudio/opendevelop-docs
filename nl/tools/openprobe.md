# OpenProbe {#openprobe}

OpenProbe profileert .NET-programma’s. Het is de Profiler-invoegtoepassing van OpenDevelop op zichzelf, zonder de IDE. Lees eerst [Zelfstandige hulpprogramma’s](README.md) voor de staat waarin het verkeert: het is alleen op macOS met Apple silicon gebouwd en uitgeprobeerd, en er is nog niets te downloaden.

## Wat u kunt doen {#what-you-can-do}

- **Programma profileren:** een programma starten, met de argumenten en werkmap ervan, en het vanaf de eerste instructie opnemen. Het programma is een uitvoerbaar bestand, een apphost of een .NET `.dll`. Kies **CPU**- of **allocation**-profilering. De IDE heeft deze opdracht nu ook, onder **Analyse > Profiler**.
- **Aan een draaiend proces koppelen,** voor CPU- of toewijzingsprofilering.
- Een **diagnostische poort** gebruiken om te wachten op een programma dat u zelf start.
- Een **heapmomentopname** of een **geheugendump** van een proces maken.
- `.nettrace`-, `.gcdump`- en dumpbestanden openen en ze met Insights lezen.

## Wat het niet heeft {#what-it-does-not-have}

Opdrachten die een project of de debugger nodig hebben, zijn in OpenProbe verborgen. In de IDE is **Profile Selected Tests** een voorbeeld.

## Niet uitgeprobeerd {#not-tried}

- Windows en Linux.
- Deze pagina zegt niet welke programma’s en runtimes het kan profileren. Ik heb dat voor deze pagina niet getest.

## Zie ook {#see-also}

- [Extra AddIns](../manual/extra-addins.md): de Profiler in de IDE en wat daar werkt.
