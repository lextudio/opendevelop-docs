# Aspire

Az [Aspire](https://aspire.dev/) szolgáltatások egy csoportját indítja el egyetlen C#-projektből, az **AppHostból**. Az Aspire-kiegészítő ilyen alkalmazásokat hoz létre, és az Ön saját `aspire` parancssori eszközével futtatja őket az OpenDevelopból.

> **Új és előzetes.** A kiegészítő az [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) `v6.0.2` kiadásának része, és az OpenDevelop 6.0.0-s és újabb verzióival működik. Telepítse a **Kiegészítőkezelőből**, az [Extra kiegészítők](extra-addins.md) leírása szerint.

## Amire szüksége van {#what-you-need}

- Az **Aspire CLI**. Lásd: [hogyan telepítse](https://aspire.dev/get-started/install-cli/). Én a 17.0.2-es verziót használtam.
- A .NET SDK.
- Docker vagy Podman csak a tárolókban futó erőforrásokhoz, például egy Redis gyorsítótárhoz.

Az OpenDevelop az `aspire` eszközt az **Eszközök > Beállítások > Eszközök > Aspire** lapon megadott útvonalon, majd az `OD_ASPIRE` változóban, végül a `PATH` változóban és a szokásos telepítési mappákban keresi. A CLI az **Eszközök > Beállítások > .NET SDK** lapon kiválasztott .NET SDK-t használja. Olyan mappában, amelyben nem bízik meg, az **Add Aspire Support**, a **Futtatás** és az **Add an Integration** nem fut le.

## Kezdés az Aspire-rel {#start-with-aspire}

**Új alkalmazás.** Válassza a **Fájl > New Aspire App...** parancsot, vagy az Aspire ablak ugyanilyen gombját. Adjon meg egy mappát és egy nevet. Az OpenDevelop létrehozza az Aspire kezdőmegoldást (egy AppHostot, szolgáltatás-alapértelmezéseket, egy webes előtérrendszert és egy API-t), megnyitja, és az AppHostot teszi indítási projektté. Az első alkalommal a sablonokat is letölti.

**Meglévő megoldás.** Válassza az **Add Aspire Support...** parancsot a megoldás vagy egy webprojekt helyi menüjében, és jelölje ki az Aspire által indítandó projekteket. Új AppHost projekt kerül a megoldásba, és az lesz az indítási projekt. Ha a megoldásban már van AppHost, a projekteket ahhoz adja hozzá. A szolgáltatásprojektjeit nem módosítja. Ha egy szolgáltatást egy másikkal szeretne összekötni, használja saját maga a `WithReference` hívást az AppHost forráskódjában.

## Futtatás F5-tel {#run-with-f5}

Ha az AppHost az indítási projekt, az **F5** az IDE-ből indítja el az AppHostot és a .NET-szolgáltatásait, az `aspire` parancs nélkül. A tárolókat és más programokat továbbra is az Aspire indítja.

- A hibakereső a program indulásától csatlakozik minden olyan szolgáltatáshoz, amelyben töréspont van, vagy amely töréspontot tartalmazó kódtárat használ. Az AppHostban akkor végez hibakeresést, ha az AppHostban van töréspont. Töréspont nélkül semmiben sem végez hibakeresést, és ezt az Aspire ablak jelzi.
- Ha csak egy projektben szeretne hibakeresést végezni, kattintson rá a jobb gombbal az Aspire ablakban, és válassza a **Debug This Project on F5** parancsot.
- Ha több programban végez hibakeresést, lásd: [Hibakeresés több programban](debugging.md#debug-several-programs).
- A **Ctrl+F5** mindent hibakereső nélkül futtat. A **Shift+F5** leállítja az AppHostot és minden szolgáltatást.
- A megoldáson kívüli szolgáltatás vagy egyetlen C#-fájl fut, de nem végezhető benne hibakeresés.
- A böngésző nem nyílik meg magától. Használja az **Open the Aspire Dashboard** parancsot az Aspire ablakban.
- Az AppHost kimenete a Kimenet panelen, az **Aspire** kategóriában látható. Ha az AppHostban hibakeresést végez, a Hibakeresés kimenetben is megjelenik, a vezérlőpult bejelentkezési tokenjével együtt. Mielőtt megosztaná ezt a kimenetet, távolítsa el a tokent.

## Az Aspire ablak {#the-aspire-window}

Az **Eszközök > Aspire...** paranccsal nyitható meg. Az eszköztár alatti sor mutatja a CLI verzióját, az AppHostot és azt, hogy fut-e.

| Gomb vagy menüelem | Mit tesz |
|---|---|
| **Futtatás** | Az `aspire run` parancsot futtatja a Terminálban. A lista ezután az erőforrásokat az állapotukkal, egészségi állapotukkal és végpontjaikkal mutatja. |
| **Leállítás** | Leállítja az AppHostot és az erőforrásait. |
| **Attach the Debugger** | Csatlakozik a kijelölt .NET-projekthez. A töréspontok ettől kezdve működnek, nem a program indulásától. |
| **Follow the Selected Resource's Logs** | Megnyit egy Terminál fület a naplókkal. |
| **Add an Integration** | Az `aspire add` parancsot futtatja a Terminálban. |
| **Check Environment** | Az `aspire doctor` parancsot futtatja, és az eredményt üzenetben mutatja. |
| **Open the Aspire Dashboard** | Megnyitja a vezérlőpultot a böngészőben. |

Egy erőforrás helyi menüje meg is nyithatja a böngészőben, valamint elindíthatja, leállíthatja, újraindíthatja vagy újraépítheti.

## A HTTPS fejlesztői tanúsítvány {#the-https-development-certificate}

A **Futtatás** sosem változtatja meg, hogy a számítógépe miben bízik meg. Ha a Terminál azt írja, hogy a HTTPS fejlesztői tanúsítvány nem megbízható, és meg szeretne bízni benne, futtassa ezt saját maga. A rendszer a jelszavát kéri.

```bash
aspire certs trust
```

## Titkos adatok {#secrets}

Az `aspire describe` parancs minden erőforrás teljes környezetét kiírja, a titkos adatokkal együtt. Olvassa át a kimenetét, mielőtt hibajelentésbe másolná.

## Mit próbáltunk ki {#what-was-tried}

Apple-chipes macOS-en, a 6.0.0 egyik tesztverziójával és az Aspire CLI 17.0.2-vel, tárolófuttató környezet nélkül, az IDE automatizálásán keresztül. Az ellenőrzések a `tests/check-aspire.py` fájlban találhatók.

- Az **Add Aspire Support** parancsot két webprojektet tartalmazó megoldáson, a **Futtatás** parancsot, a hibakereső csatlakoztatását és a megállást egy töréspontnál, valamint a **Leállítás** parancsot.
- A **Fájl > New Aspire App** parancsot, parancsként futtatva, nem egérrel kattintva.
- A **Follow Logs** és az **Add an Integration** megnyitotta a Terminál fülét. A naplókat nem olvastam el, és nem adtam hozzá integrációt.

Egy későbbi tesztverzióval az F5-öt is kipróbáltuk két szolgáltatásban egy-egy törésponttal: mindkettőben működött a hibakeresés, mindkettő megállt a saját soránál, és a **Leállítás** befejezte őket. A [Futtatás F5-tel](#run-with-f5) többi részét nem próbáltuk ki.

Nem próbáltuk ki: az új alkalmazás gombját, egyetlen projekt menüjét, a vezérlőpult és a végpont gombjait, a **Check Environment** eredményét, az egyes erőforrások elindítását és leállítását, a beállítási lapot, a tárolókban lévő erőforrásokat, a Windowst és a Linuxot.
