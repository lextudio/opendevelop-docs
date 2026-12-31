---
title: 'OpenDevelop-hulpprogramma’s: zelfstandige apps op basis van de IDE'
description: OpenWharf, OpenDecompile en OpenProbe zijn apps met één doel die één OpenDevelop-extensie zonder de IDE uitvoeren. Deze pagina vertelt wat elk is en in welke staat het verkeert.
---

# Zelfstandige hulpprogramma’s {#standalone-tools}

OpenWharf, OpenDecompile en OpenProbe zijn kleine apps voor elk één taak. Elk is een OpenDevelop-invoegtoepassing die ook in de IDE wordt geladen, zelfstandig gestart, met een eigen naam en pictogram en alleen de vensters die ze nodig heeft. U hebt de IDE niet nodig, en de apps delen er geen instellingen mee.

| App | Wat ze doet |
|---|---|
| [OpenWharf](openwharf.md) | Containers, images, volumes en netwerken beheren en Dockerfile- en Compose-bestanden bewerken |
| [OpenDecompile](opendecompile.md) | .NET-assembly’s openen en als C# lezen, zoals in ILSpy |
| [OpenProbe](openprobe.md) | Een .NET-programma profileren, heapmomentopnamen en geheugendumps maken en opnamen openen |

## Staat van deze apps {#state-of-these-apps}

Deze apps zijn nieuw, en ik heb ze alleen lokaal uitgevoerd:

- Ze zijn alleen op macOS met Apple silicon gebouwd en uitgeprobeerd. Windows en Linux zijn niet uitgeprobeerd.
- Nog geen release bouwt ze, en er is niets te downloaden. Deze pagina zal het vermelden wanneer dat verandert.
- Een build is uitgepakt ongeveer 180 tot 200 MB, omdat elke app een eigen .NET-runtime meedraagt. Ingepakt is dat ongeveer 50 MB.

Dezelfde functies zitten in OpenDevelop 6.0, als invoegtoepassingen. De pagina’s [Markering en aanvulling voor Dockerfile](../manual/dockerfile.md), [OpenDevelop gebruiken als vervanging van ILSpy](../manual/ilspy.md) en [Extra AddIns](../manual/extra-addins.md) beschrijven ze daar.

## Hoe ze worden gemaakt {#how-they-are-made}

Een app van dit soort is het venster en de invoegtoepassingslader van OpenDevelop met een productbestand, dat de app, het pictogram ervan en de delen van de IDE die ze toont noemt. De functies komen van de extensie, dezelfde die de IDE laadt. Het ontwerp staat in [keystone-shell.md](https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/keystone-shell.md) en is experimenteel. Het vak Info van elke app noemt OpenDevelop als host.
