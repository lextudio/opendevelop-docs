---
title: 'OpenDevelop-verktøy: frittstående apper bygget på IDE-en'
description: OpenWharf, OpenDecompile og OpenProbe er apper med ett formål som kjører én OpenDevelop-utvidelse uten IDE-en. Denne siden sier hva hver av dem er, og hvilken tilstand den er i.
---

# Frittstående verktøy {#standalone-tools}

OpenWharf, OpenDecompile og OpenProbe er små apper for én oppgave hver. Hver av dem er et OpenDevelop-tillegg som også lastes i IDE-en, startet for seg selv, med eget navn og ikon og bare vinduene det trenger. Du trenger ikke IDE-en, og appene deler ikke innstillinger med den.

| App | Hva den gjør |
|---|---|
| [OpenWharf](openwharf.md) | Administrere beholdere, avbilder, volumer og nettverk og redigere Dockerfile- og Compose-filer |
| [OpenDecompile](opendecompile.md) | Åpne .NET-assemblyer og lese dem som C#, som i ILSpy |
| [OpenProbe](openprobe.md) | Profilere et .NET-program, ta øyeblikksbilder av heapen og minnedumper og åpne opptak |

## Tilstanden til disse appene {#state-of-these-apps}

Disse appene er nye, og jeg har bare kjørt dem lokalt:

- De ble bygget og prøvd bare på macOS med Apple silicon. Windows og Linux ble ikke prøvd.
- Ingen utgivelse bygger dem ennå, og det er ingenting å laste ned. Denne siden sier fra når det endrer seg.
- Et bygg er omtrent 180 til 200 MB utpakket, fordi hver app har med seg sin egen .NET-kjøretid. Pakket er det omtrent 50 MB.

De samme funksjonene finnes i OpenDevelop 6.0, som tillegg. Sidene [Utheving og fullføring for Dockerfile](../manual/dockerfile.md), [Bruke OpenDevelop som erstatning for ILSpy](../manual/ilspy.md) og [Ekstra tillegg](../manual/extra-addins.md) beskriver dem der.

## Hvordan de lages {#how-they-are-made}

En app av denne typen er OpenDevelop-vinduet og tilleggslasteren med en produktfil, som navngir appen, ikonet og de delene av IDE-en den viser. Funksjonene kommer fra utvidelsen, den samme som IDE-en laster. Designet står i [keystone-shell.md](https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/keystone-shell.md), og det er eksperimentelt. Om-boksen i hver app navngir OpenDevelop som verten sin.
