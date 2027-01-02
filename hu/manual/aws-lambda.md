# AWS Lambda

Az AWS Lambda kiegészítő megmutatja az AWS parancssori eszköz (`aws`) állapotát, felsorolja a Lambda-függvényeit és azok naplóit, és Lambdára telepít egy projektet. Az `aws` és a `dotnet lambda` előtérrendszere: egyiket sem tartalmazza, és sosem kér vagy tárol jelszót, kulcsot vagy tokent.

> **Új és előzetes.** A kiegészítő az [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) `v6.0.2` kiadásának része, és az OpenDevelop 6.0.0-s és újabb verzióival működik. Telepítse a **Kiegészítőkezelőből**, az [Extra kiegészítők](extra-addins.md) leírása szerint.

## Amire előbb szüksége lesz {#what-you-need-first}

- Az [AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html), bejelentkezve (például az `aws sso login` paranccsal) és alapértelmezett régióval. A kiegészítő az `aws` eszközt a `PATH` változóban és a szokásos telepítési mappákban keresi.
- A telepítéshez az **Amazon.Lambda.Tools** globális eszköz (`dotnet tool install -g Amazon.Lambda.Tools`), egy meglévő IAM-szerepkör a függvényhez, és egy megbízható mappaként megnyitott projekt. A Lambda díjköteles szolgáltatás, akkor is, ha a használat az ingyenes kereten belül marad.

## Adja meg az OpenDevelopnak, hol van az aws {#tell-opendevelop-where-aws-is}

Ha az `aws` olyan helyre van telepítve, ahol a kiegészítő nem keresi, válassza ki az **Eszközök > Beállítások > Eszközök > AWS Lambda** lapon. A lap megmutatja, mit talál az automatikus keresés. A kiválasztott fájlt kizárólagosan használja: ha nem létezik, az ablak jelzi.

## A függvények megtekintése {#look-at-your-functions}

1. Válassza az **Eszközök > AWS Lambda...** parancsot. Az ablak megmutatja az `aws` verzióját, a fiókot, a régiót és azt, hogy kiként jelentkezett be.
2. Ha nincs identitás, válassza a **Sign In (SSO)...** parancsot. Ez az `aws sso login` parancsot futtatja a **Terminál** panelen.
3. A lista a régió Lambda-függvényeit mutatja. Jelöljön ki egyet a futtatókörnyezete, állapota, memóriája és ARN-je megtekintéséhez, a **Logs** gombbal írassa ki a naplója utolsó óráját a **Kimenet** ablakba, vagy használja a **Copy ARN** gombot.

Ha az `aws` hibát jelez, például hiányzó jogosultságot, az ablak az üzenetét alul jeleníti meg.

## Projekt telepítése {#deploy-a-project}

Jelöljön ki egy projektet a **Projektek** panelen, és válassza az **Eszközök > Deploy to Lambda...** parancsot. A kiegészítő megkérdezi a függvény nevét, a régiót és az IAM-szerepkör **nevét** (nem az ARN-jét), megmutatja a pontos `dotnet lambda deploy-function` parancsot és a használandó fiókot, majd a megerősítése után lefuttatja a **Terminál** panelen. A kiegészítő nem hozza létre a szerepkört, és nem látja az eredményt: utána válassza a **Frissítés** gombot.

## Mit próbáltunk ki {#what-was-tried}

Az ablakot, a függvénylistát, a naplókat és a hibasort az OpenDevelop 6.0-ban, macOS-en próbáltuk ki egy az `aws` helyett rögzített válaszokat adó helyettesítővel. A valódi `aws` és `dotnet lambda` kimenetét **nem** ellenőriztük: nem voltak telepítve a gépre, ezért az elemzés az AWS dokumentációját követi. A **Deploy to Lambda...** parancsot nem futtattuk az AWS-en. A Windowst és a Linuxot nem próbáltuk ki.
