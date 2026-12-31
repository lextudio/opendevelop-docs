# OpenProbe {#openprobe}

OpenProbe profilerer .NET-programmer. Det er Profiler-tillegget i OpenDevelop for seg selv, uten IDE-en. Les [Frittstående verktøy](README.md) først for hvilken tilstand det er i: Det ble bygget og prøvd bare på macOS med Apple silicon, og ingenting kan lastes ned ennå.

## Hva du kan gjøre {#what-you-can-do}

- **Profiler program:** start et program, med argumentene og arbeidsmappen, og ta opptak av det fra den første instruksjonen. Programmet er en kjørbar fil, en appvert eller en .NET-`.dll`. Velg profilering av **CPU** eller **allokering**. IDE-en har nå også denne kommandoen, under **Analyse > Profiler**.
- **Koble til en kjørende prosess,** for profilering av CPU eller allokering.
- Bruk en **diagnostikkport** for å vente på et program du starter selv.
- Ta et **øyeblikksbilde av heapen** eller en **minnedump** av en prosess.
- Åpne `.nettrace`-, `.gcdump`- og dumpfiler, og lese dem med Innsikt.

## Hva det ikke har {#what-it-does-not-have}

Kommandoer som trenger et prosjekt eller feilsøkeren, er skjult i OpenProbe. I IDE-en er **Profile Selected Tests** et eksempel.

## Ikke prøvd {#not-tried}

- Windows og Linux.
- Denne siden sier ikke hvilke programmer og kjøretider det kan profilere. Jeg testet ikke det for denne siden.

## Se også {#see-also}

- [Ekstra tillegg](../manual/extra-addins.md): profileren i IDE-en, og hva som virker der.
