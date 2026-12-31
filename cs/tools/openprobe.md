# OpenProbe {#openprobe}

OpenProbe profiluje programy .NET. Je to doplněk Profiler z OpenDevelopu samostatně, bez IDE. Nejdřív si přečtěte, v jakém je stavu, na stránce [Samostatné nástroje](README.md): byl sestaven a vyzkoušen jen v macOS na čipu Apple a zatím nic nelze stáhnout.

## Co můžete dělat {#what-you-can-do}

- **Profilovat program:** spustit program s jeho argumenty a pracovním adresářem a zaznamenávat ho od první instrukce. Program je spustitelný soubor, hostitel aplikace nebo `.dll` pro .NET. Zvolte profilování **CPU** nebo **alokací**. Tento příkaz má nyní také IDE, v nabídce **Analýza > Profiler**.
- **Připojit se k běžícímu procesu** pro profilování CPU nebo alokací.
- Použít **diagnostický port** a čekat na program, který spustíte sami.
- Pořídit **snímek haldy** nebo **výpis paměti** procesu.
- Otevírat soubory `.nettrace`, `.gcdump` a soubory výpisů a číst je pomocí Postřehů.

## Co nemá {#what-it-does-not-have}

Příkazy, které potřebují projekt nebo ladicí program, jsou v OpenProbe skryté. Příkladem v IDE je **Profile Selected Tests**.

## Nevyzkoušeno {#not-tried}

- Windows a Linux.
- Tato stránka neříká, které programy a moduly runtime umí profilovat. Pro tuto stránku jsem to netestoval.

## Viz také {#see-also}

- [Další doplňky](../manual/extra-addins.md): Profiler v IDE a co v něm funguje.
