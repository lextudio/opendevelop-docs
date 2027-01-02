# Google Cloud

A Google Cloud kiegészítő megmutatja a Google Cloud parancssori eszköz (`gcloud`) állapotát, felsorolja a Cloud Run-szolgáltatásait és azok naplóit, és Cloud Runra telepít egy projektet. A `gcloud` előtérrendszere: nem tartalmazza, és sosem kér vagy tárol jelszót vagy tokent.

> **Új és előzetes.** A kiegészítő az [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) `v6.0.2` kiadásának része, és az OpenDevelop 6.0.0-s és újabb verzióival működik. Telepítse a **Kiegészítőkezelőből**, az [Extra kiegészítők](extra-addins.md) leírása szerint.

## Amire előbb szüksége lesz {#what-you-need-first}

- A [Google Cloud CLI](https://cloud.google.com/sdk/docs/install). A kiegészítő a `gcloud` eszközt a `PATH` változóban és a szokásos telepítési mappákban keresi.
- A szolgáltatások listázásához vagy telepítéséhez egy Google Cloud-projekt bekapcsolt számlázással. A Cloud Run díjköteles szolgáltatás, akkor is, ha a használat az ingyenes kereten belül marad.
- A telepítéshez az abban a projektben engedélyezett **Cloud Run Admin API**, és egy megbízható mappaként megnyitott projekt.

## Adja meg az OpenDevelopnak, hol van a gcloud {#tell-opendevelop-where-gcloud-is}

Ha a `gcloud` olyan helyre van telepítve, ahol a kiegészítő nem keresi, válassza ki az **Eszközök > Beállítások > Eszközök > Google Cloud** lapon. A lap megmutatja, mit talál az automatikus keresés. Hagyja üresen a mezőt, ha azt szeretné használni. A kiválasztott fájlt kizárólagosan használja: ha nem létezik, a Google Cloud ablak ezt jelzi, és nem használ másik `gcloud` programot.

## A szolgáltatások megtekintése {#look-at-your-services}

Az OpenDevelop 6.0.2-es és korábbi verzióiban az ablak az első megnyitáskor elavult tippet mutathat. Az OpenDevelop 6.0.3 ezt kijavítja.

1. Válassza az **Eszközök > Google Cloud...** parancsot. Az ablak megmutatja a `gcloud` verzióját, a fiókot, a projektet, a régiót és azt, hogy léteznek-e Application Default Credentials hitelesítő adatok.
2. Ha nincs fiók, válassza a **Sign In (gcloud)...** parancsot. Ez a `gcloud auth login` parancsot futtatja a **Terminál** panelen, és Ön a böngészőben jelentkezik be, ahogyan a `gcloud` kéri.
3. A lista a projekt Cloud Run-szolgáltatásait mutatja. Jelöljön ki egyet az URL-je, készültsége és legújabb revíziója megtekintéséhez, a **Logs** gombbal írassa ki a legutóbbi naplósorait a **Kimenet** ablakba, vagy használja a **Copy URL** gombot.

Ha a `gcloud` hibát jelez, például hiányzó jogosultságot vagy nem engedélyezett API-t, az ablak az üzenetét alul jeleníti meg.

## Projekt telepítése {#deploy-a-project}

Jelöljön ki egy projektet a **Projektek** panelen, és válassza az **Eszközök > Deploy to Cloud Run...** parancsot. A kiegészítő megkérdezi a szolgáltatás nevét és a régiót, megmutatja a pontos `gcloud run deploy` parancsot, majd a megerősítése után lefuttatja a **Terminál** panelen. Ott válaszoljon a `gcloud` saját kérdéseire, például arra, hogy engedélyezi-e a hitelesítés nélküli kéréseket. A kiegészítő nem látja az eredményt: utána válassza a **Frissítés** gombot a Google Cloud ablakban.

Van egy **Cloud Run Web** projektsablon is egy ASP.NET Core minimális API-hoz, amely a Cloud Run által megadott porton figyel.

## Mit próbáltunk ki {#what-was-tried}

Az ablakot, a szolgáltatáslistát, a naplókat és a hibasort az OpenDevelop 6.0-ban, macOS-en próbáltuk ki egy a `gcloud` helyett rögzített válaszokat adó helyettesítővel. A `gcloud` 596.0.0 valódi kimenetének elemzését egy projektbe bejelentkezett valódi `gcloud` programmal ellenőriztük, és ugyanezekkel a parancsokkal egy valódi Cloud Run-szolgáltatást listáztunk és olvastuk a naplóit. A **Deploy to Cloud Run...** parancsot nem futtattuk az IDE-ből a Google Cloudon. A Windowst és a Linuxot nem próbáltuk ki.
