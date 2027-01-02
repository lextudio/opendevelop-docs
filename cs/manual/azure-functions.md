# Azure Functions

Doplněk Azure Functions vytváří projekty Azure Functions pomocí Azure Functions Core Tools (`func`), přidává funkce, spouští je na vašem počítači a spouští emulátor úložiště Azurite. Všechno běží místně: nepotřebujete účet Azure a nic se do Azure nenasazuje.

> **Novinka ve verzi Preview.** Doplněk je součástí vydání `v6.0.2` repozitáře [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) a funguje s OpenDevelopem 6.0.0 a novějším. Nainstalujte ho ze **Správce doplňků**, jak popisuje stránka [Další doplňky](extra-addins.md).

## Co nejdřív potřebujete {#what-you-need-first}

- [Azure Functions Core Tools](https://learn.microsoft.com/azure/azure-functions/functions-run-local) verze 4. Doplněk vytváří projekty pro model izolovaného pracovního procesu s .NET 8, .NET 9 nebo .NET 10.
- Sadu [.NET SDK](dotnet-sdks.md) pro framework, který zvolíte.
- Ke spouštění funkcí časovače, fronty a objektů blob, které potřebují připojení k úložišti, [Azurite](https://learn.microsoft.com/azure/storage/common/storage-use-azurite), například z `npm install -g azurite`. Funkce HTTP ho nepotřebují.

## Sdělte OpenDevelopu, kde jsou nástroje {#tell-opendevelop-where-the-tools-are}

Pokud je `func` nebo Azurite nainstalován tam, kde ho doplněk nehledá, zvolte ho v části **Nástroje > Možnosti > Nástroje > Azure Functions**. Každé pole ukazuje, co najde automatické vyhledávání; chcete-li použít to, nechte pole prázdné. Zvolený soubor se používá sám: pokud neexistuje, okno Azure Functions to uvede.

## Vytvoření projektu {#create-a-project}

1. Zvolte **Nástroje > Azure Functions...**. Stavový řádek ukazuje, které z `func`, sady .NET SDK a Azurite byly nalezeny.
2. Zvolte **Nový projekt...** a vyplňte formulář: složku, ve které se má projekt vytvořit (vyberete ji tlačítkem **Procházet...**), název projektu, cílový framework (`net8.0`, `net9.0` nebo `net10.0`) a šablonu aktivační události první funkce. Zvolte **OK**.
3. Počkejte. Skutečné `func init` a `func new` trvaly na Macu s čipem Apple každé asi 30 sekund. Po dokončení řádek v dolní části okna uvede „Created“ se složkou projektu.
4. Otevřete nový soubor `.csproj` pomocí **Soubor > Otevřít > Řešení**.

**Nová funkce...** přidá funkci do projektu v otevřeném řešení, který obsahuje `host.json`.

## Spuštění {#run-it}

Zvolte **Spustit (func start)**. Spustí `func start` v panelu **Terminál** ve složce projektu a vyžaduje důvěryhodnou složku. Terminál vypíše funkce a jejich adresy; funkce HTTP odpovídá na `http://localhost:7071/api/<name>`.

**Spustit Azurite** spustí v terminálu Azurite s daty ve složce místních aplikačních dat OpenDevelopu. **Použít úložiště Azurite** nastaví v souboru `local.settings.json` projektu `AzureWebJobsStorage` na `UseDevelopmentStorage=true`. Projekt vytvořený pomocí `func init` tuto hodnotu už má, takže je to pro projekty, které ukazují jinam.

## Co bylo vyzkoušeno {#what-was-tried}

Celý postup byl projit v OpenDevelopu 6.0 v macOS s Core Tools 4.17.0 a sadou .NET 11 SDK testem, který ovládá IDE: **Nový projekt...** vytvořil projekt .NET 10 s funkcí HTTP, projekt byl otevřen, **Nová funkce...** přidala funkci časovače, **Použít úložiště Azurite** zachovalo nastavení a **Spustit (func start)** spustilo projekt v terminálu, kde na `http://localhost:7071/api/Function1` odpověděl „Welcome to Azure Functions!“. Trvalo to asi tři a půl minuty. Druhý běh s Azurite vytvořil projekt s funkcí časovače, spustil Azurite pomocí **Spustit Azurite** a spustil projekt; hostitel ohlásil, že běží. Třetí běh vytvořil projekt s funkcí fronty, vložil do její fronty zprávu, spustil projekt a funkce zprávu z fronty převzala. Bez Azurite se stejný druh projektu při spuštění zastaví s „Connection refused“ na portu 10000. Ostatní šablony byly vyzkoušeny jen ručně mimo IDE a Windows a Linux vyzkoušeny nebyly.
