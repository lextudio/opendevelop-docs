# Azure Functions

Az Azure Functions kiegészítő Azure Functions-projekteket hoz létre az Azure Functions Core Tools (`func`) eszközzel, függvényeket ad hozzá, futtatja őket a számítógépén, és elindítja az Azurite tárolóemulátort. Minden helyben fut: nincs szükség Azure-fiókra, és semmi sem kerül telepítésre az Azure-ba.

> **Új és előzetes.** A kiegészítő az [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) `v6.0.2` kiadásának része, és az OpenDevelop 6.0.0-s és újabb verzióival működik. Telepítse a **Kiegészítőkezelőből**, az [Extra kiegészítők](extra-addins.md) leírása szerint.

## Amire előbb szüksége lesz {#what-you-need-first}

- Az [Azure Functions Core Tools](https://learn.microsoft.com/azure/azure-functions/functions-run-local), 4-es verzió. A kiegészítő az izolált feldolgozói modellhez hoz létre projekteket .NET 8, .NET 9 vagy .NET 10 keretrendszerrel.
- Egy [.NET SDK](dotnet-sdks.md) a választott keretrendszerhez.
- A tárolókapcsolatot igénylő időzítő-, üzenetsor- és blobfüggvények futtatásához [Azurite](https://learn.microsoft.com/azure/storage/common/storage-use-azurite), például az `npm install -g azurite` paranccsal. A HTTP-függvényekhez nincs rá szükség.

## Adja meg az OpenDevelopnak, hol vannak az eszközök {#tell-opendevelop-where-the-tools-are}

Ha a `func` vagy az Azurite olyan helyre van telepítve, ahol a kiegészítő nem keresi, válassza ki az **Eszközök > Beállítások > Eszközök > Azure Functions** lapon. Minden mező megmutatja, mit talál az automatikus keresés; hagyja üresen, ha azt szeretné használni. A kiválasztott fájlt kizárólagosan használja: ha nem létezik, az Azure Functions ablak jelzi.

## Projekt létrehozása {#create-a-project}

1. Válassza az **Eszközök > Azure Functions...** parancsot. Az állapotsor megmutatja, hogy a `func`, a .NET SDK és az Azurite közül melyiket találta meg.
2. Válassza a **New Project...** parancsot, és töltse ki az űrlapot: a mappát, amelyben a projekt létrejön (a **Tallózás** gombbal jelölhető ki), a projekt nevét, a cél-keretrendszert (`net8.0`, `net9.0` vagy `net10.0`) és az első függvény eseményindító-sablonját. Válassza az **OK** gombot.
3. Várjon. Egy valódi `func init` és `func new` egy-egy Apple-chipes Macen nagyjából 30 másodpercig tartott. Ha kész, az ablak alján lévő sor a projekt mappájával együtt a „Created” szót írja ki.
4. Nyissa meg az új `.csproj` fájlt a **Fájl > Megnyitás > Megoldás** paranccsal.

A **New Function...** parancs függvényt ad a megnyitott megoldás `host.json` fájllal rendelkező projektjéhez.

## Futtatás {#run-it}

Válassza a **Run (func start)** parancsot. Ez a `func start` parancsot indítja el a **Terminál** panelen, a projekt mappájában, és megbízható mappát igényel. A terminál felsorolja a függvényeket és a címüket; a HTTP-függvény a `http://localhost:7071/api/<name>` címen válaszol.

A **Start Azurite** a terminálban futtatja az Azuritet, az adatait az OpenDevelop helyi alkalmazásadat-mappájába írja. A **Use Azurite Storage** a projekt `local.settings.json` fájljában az `AzureWebJobsStorage` értékét `UseDevelopmentStorage=true` értékre állítja. A `func init` által készített projektben már ez az érték van, ezért ez a máshová mutató projektekhez szól.

## Mit próbáltunk ki {#what-was-tried}

A teljes utat végigjártuk az OpenDevelop 6.0-ban macOS-en, Core Tools 4.17.0-val és .NET 11 SDK-val, egy az IDE-t vezérlő teszttel: a **New Project...** egy .NET 10-es projektet készített HTTP-függvénnyel, a projektet megnyitottuk, a **New Function...** időzítőfüggvényt adott hozzá, a **Use Azurite Storage** megtartotta a beállítást, a **Run (func start)** pedig elindította a projektet a terminálban, ahol a `http://localhost:7071/api/Function1` címre a „Welcome to Azure Functions!” választ adta. Körülbelül három és fél percig tartott. Egy második futtatás Azurite-tal időzítőfüggvényes projektet készített, a **Start Azurite** paranccsal elindította az Azuritet, és futtatta a projektet; a gazda jelezte, hogy fut. Egy harmadik futtatás üzenetsor-függvényes projektet készített, üzenetet tett az üzenetsorba, futtatta a projektet, és a függvény kivette az üzenetet a sorból. Azurite nélkül ugyanilyen projekt indításkor „Connection refused” hibával leáll a 10000-es porton. A többi sablont csak kézzel, az IDE-n kívül próbáltuk ki, a Windowst és a Linuxot nem próbáltuk ki.
