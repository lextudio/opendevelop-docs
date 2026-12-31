---
title: 'Nástroje OpenDevelop: samostatné aplikace postavené na IDE'
description: OpenWharf, OpenDecompile a OpenProbe jsou jednoúčelové aplikace, které spouštějí jedno rozšíření OpenDevelopu bez IDE. Tato stránka říká, co která z nich je a v jakém je stavu.
---

# Samostatné nástroje {#standalone-tools}

OpenWharf, OpenDecompile a OpenProbe jsou malé aplikace, každá pro jeden úkol. Každá je doplněk OpenDevelopu, který se načítá také v IDE, spuštěný samostatně, s vlastním názvem a ikonou a jen s okny, která potřebuje. IDE nepotřebujete a aplikace s ním nesdílejí nastavení.

| Aplikace | Co dělá |
|---|---|
| [OpenWharf](openwharf.md) | Spravuje kontejnery, image, svazky a sítě a upravuje soubory Dockerfile a Compose |
| [OpenDecompile](opendecompile.md) | Otevírá sestavení .NET a čte je jako C#, jako ILSpy |
| [OpenProbe](openprobe.md) | Profiluje program .NET, pořizuje snímky haldy a výpisy paměti a otevírá záznamy |

## Stav těchto aplikací {#state-of-these-apps}

Tyto aplikace jsou nové a spouštěl jsem je jen místně:

- Byly sestaveny a vyzkoušeny jen v macOS na čipu Apple. Windows a Linux vyzkoušeny nebyly.
- Zatím je nesestavuje žádné vydání a nic nelze stáhnout. Až se to změní, tato stránka to uvede.
- Sestavení má po rozbalení asi 180 až 200 MB, protože každá aplikace obsahuje vlastní modul runtime .NET. Zabalené má asi 50 MB.

Stejné funkce jsou v OpenDevelopu 6.0 jako doplňky. Popisují je tam stránky [Zvýrazňování a doplňování v Dockerfile](../manual/dockerfile.md), [OpenDevelop jako náhrada za ILSpy](../manual/ilspy.md) a [Další doplňky](../manual/extra-addins.md).

## Jak jsou vytvořeny {#how-they-are-made}

Aplikace tohoto druhu je okno a zavaděč doplňků OpenDevelopu se souborem produktu, který jmenuje aplikaci, její ikonu a části IDE, které zobrazuje. Funkce pocházejí z rozšíření, téhož, které načítá IDE. Návrh popisuje [keystone-shell.md](https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/keystone-shell.md) a je experimentální. Okno O aplikaci každé z nich uvádí OpenDevelop jako svého hostitele.
