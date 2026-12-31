---
title: 'OpenDevelop-verktyg: fristående appar byggda på utvecklingsmiljön'
description: OpenWharf, OpenDecompile och OpenProbe är appar för ett enda ändamål som kör ett OpenDevelop-tillägg utan utvecklingsmiljön. Den här sidan säger vad var och en är och vilket skick den är i.
---

# Fristående verktyg {#standalone-tools}

OpenWharf, OpenDecompile och OpenProbe är små appar för en uppgift var. Var och en är ett OpenDevelop-tillägg som även läses in i utvecklingsmiljön, startat för sig, med eget namn och egen ikon och bara de fönster den behöver. Du behöver inte utvecklingsmiljön, och apparna delar inga inställningar med den.

| App | Vad den gör |
|---|---|
| [OpenWharf](openwharf.md) | Hanterar behållare, avbildningar, volymer och nätverk och redigerar Dockerfile- och Compose-filer |
| [OpenDecompile](opendecompile.md) | Öppnar .NET-sammansättningar och läser dem som C#, som i ILSpy |
| [OpenProbe](openprobe.md) | Profilerar ett .NET-program, tar ögonblicksbilder av heapen och minnesdumpar och öppnar inspelningar |

## Dessa appars skick {#state-of-these-apps}

Apparna är nya, och jag har bara kört dem lokalt:

- De har byggts och provats endast på macOS med Apple silicon. Windows och Linux har inte provats.
- Ingen utgåva bygger dem ännu, och det finns inget att ladda ned. Den här sidan kommer att säga till när det ändras.
- Ett bygge är ungefär 180 till 200 MB uppackat, eftersom varje app har med sig sin egen .NET-körmiljö. Packat är det ungefär 50 MB.

Samma funktioner finns i OpenDevelop 6.0, som tillägg. Sidorna [Dockerfile-markering och komplettering](../manual/dockerfile.md), [Använd OpenDevelop som ersättning för ILSpy](../manual/ilspy.md) och [Extra tillägg](../manual/extra-addins.md) beskriver dem där.

## Hur de är gjorda {#how-they-are-made}

En app av det här slaget är OpenDevelops fönster och tilläggsinläsare med en produktfil, som namnger appen, dess ikon och de delar av utvecklingsmiljön som den visar. Funktionerna kommer från tillägget, samma som utvecklingsmiljön läser in. Utformningen beskrivs i [keystone-shell.md](https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/keystone-shell.md), och den är experimentell. Rutan Om i varje app anger OpenDevelop som dess värd.
