# OpenWharf {#openwharf}

OpenWharf spravuje kontejnery. Je to doplněk Container Manager z OpenDevelopu samostatně, bez IDE. Nejdřív si přečtěte, v jakém je stavu, na stránce [Samostatné nástroje](README.md): byl sestaven a vyzkoušen jen v macOS na čipu Apple a zatím nic nelze stáhnout.

## Co můžete dělat {#what-you-can-do}

- Zobrazovat a spravovat kontejnery, image, svazky a sítě.
- Zjistit, kolik místa zabírají, a vyčistit, co už nepotřebujete.
- Otevřít složku se soubory Dockerfile a Compose a upravovat je v editoru kódu. Editor přijímá stejné názvy souborů jako [IDE](../manual/dockerfile.md#which-files).
- Přejít z řádků souboru Dockerfile nebo Compose na image a kontejnery, které jmenují. Slouží k tomu CodeLens nad řádky.

## Co nemá {#what-it-does-not-have}

OpenWharf zobrazuje jen okna, která tyto úkoly potřebují: editor, zobrazení složky, terminál, možnosti a motivy. Nejsou tu projekty, sestavování ani ladicí program.

## Nevyzkoušeno {#not-tried}

- Windows a Linux.
- Jak se chová s jiným kontejnerovým enginem než tím, který jsem použil. Tato stránka zatím neuvádí požadavek.

## Viz také {#see-also}

- [Zvýrazňování a doplňování v Dockerfile](../manual/dockerfile.md): stejná podpora editoru uvnitř IDE.
