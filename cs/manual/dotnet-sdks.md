# Modul runtime .NET a sada .NET SDK

OpenDevelop používá .NET ve dvou samostatných rolích. Tato stránka je vysvětluje, abyste věděli, z které instalace problém pochází. Jak zvolit sadu SDK, popisuje stránka [Instalace OpenDevelopu](installation.md#choose-the-net-sdk).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Chcete-li kroky provádět přímo v IDE, použijte průvodce: [Otevřete projekt, který už máte](walkthroughs/open-existing-project.md).
<!-- /walkthroughs -->

## Modul runtime spouští IDE {#the-runtime-runs-the-ide}

OpenDevelop je sám programem .NET. Potřebuje modul runtime .NET 11 a vybírá ho při spuštění. Tato volba rozhoduje jen o tom, jak běží IDE. Nerozhoduje o tom, jak se sestavují vaše projekty.

## Sada SDK sestavuje vaše projekty {#the-sdk-builds-your-projects}

Obnovení, sestavení, spuštění, ladění a testování používají sadu SDK vybranou v části **Nástroje > Možnosti > Obecné > .NET SDK**. Pokud jste žádnou nevybrali, OpenDevelop použije sadu SDK z instalace .NET, se kterou se spustil.

Když sestavení selže, OpenDevelop jinou sadu SDK nehledá. Pokud projekt potřebuje novější sadu SDK, vyberte ji v možnostech; to je jediné místo, kde se volba provádí. Ani proměnné prostředí, jako je `DOTNET_ROOT`, ji nepřepíší.

## Proč jsou tyto dvě věci oddělené {#why-the-two-are-kept-apart}

Jedno sestavení používá od začátku do konce jednu sadu SDK. Když se v jednom sestavení smíchají části dvou instalací, může MSBuild selhat s chybami, které vůbec neukazují na příčinu, například `MSB4018` nebo `MSB4216`. Držet sestavení u vybrané sady SDK tomu předchází a způsobuje, že se sestavení v OpenDevelopu chová jako `dotnet build` se stejnou sadou SDK.
