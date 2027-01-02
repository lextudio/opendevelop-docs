# Google Cloud

Doplněk Google Cloud ukazuje stav nástroje příkazového řádku Google Cloud (`gcloud`), uvádí vaše služby Cloud Run a jejich protokoly a nasazuje projekt do Cloud Run. Je to rozhraní pro `gcloud`: neobsahuje ho a nikdy nežádá o heslo ani token a neukládá je.

> **Novinka ve verzi Preview.** Doplněk je součástí vydání `v6.0.2` repozitáře [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) a funguje s OpenDevelopem 6.0.0 a novějším. Nainstalujte ho ze **Správce doplňků**, jak popisuje stránka [Další doplňky](extra-addins.md).

## Co nejdřív potřebujete {#what-you-need-first}

- [Google Cloud CLI](https://cloud.google.com/sdk/docs/install). Doplněk hledá `gcloud` v `PATH` a v obvyklých instalačních složkách.
- Projekt Google Cloud se zapnutou fakturací pro výpis nebo nasazení služeb. Cloud Run je placená služba, i když se využití vejde do bezplatné kvóty.
- Pro nasazování rozhraní **Cloud Run Admin API** povolené v tomto projektu a projekt, který jste otevřeli jako důvěryhodnou složku.

## Sdělte OpenDevelopu, kde je gcloud {#tell-opendevelop-where-gcloud-is}

Pokud je `gcloud` nainstalován tam, kde ho doplněk nehledá, zvolte ho v části **Nástroje > Možnosti > Nástroje > Google Cloud**. Stránka ukazuje, co najde automatické vyhledávání. Chcete-li použít to, nechte pole prázdné. Zvolený soubor se používá sám: pokud neexistuje, okno Google Cloud to uvede místo použití jiného `gcloud`.

## Prohlížení služeb {#look-at-your-services}

V OpenDevelopu 6.0.2 a starších může okno při prvním otevření zobrazit zastaralou nápovědu. OpenDevelop 6.0.3 to opravuje.

1. Zvolte **Nástroje > Google Cloud...**. Okno ukazuje verzi `gcloud`, účet, projekt, oblast a zda existují Application Default Credentials.
2. Pokud žádný účet není, zvolte **Přihlásit (gcloud)...**. Spustí `gcloud auth login` v panelu **Terminál** a přihlásíte se v prohlížeči, jak `gcloud` požádá.
3. Seznam uvádí služby Cloud Run projektu. Vyberte některou, abyste viděli její adresu URL, připravenost a nejnovější revizi, pomocí **Protokoly** vypište její nejnovější řádky protokolu do okna **Výstup**, nebo použijte **Kopírovat URL**.

Když `gcloud` ohlásí chybu, například chybějící oprávnění nebo nepovolené rozhraní API, okno zobrazí jeho zprávu dole.

## Nasazení projektu {#deploy-a-project}

Vyberte projekt v panelu **Projekty** a zvolte **Nástroje > Nasadit do Cloud Run...**. Doplněk se zeptá na název služby a oblast, zobrazí přesný příkaz `gcloud run deploy` a po potvrzení ho spustí v panelu **Terminál**. Na vlastní otázky `gcloud` odpovězte tam, například zda povolit neověřené požadavky. Doplněk výsledek nevidí: potom v okně Google Cloud zvolte **Aktualizovat**.

K dispozici je také šablona projektu **Cloud Run Web** pro minimální rozhraní API ASP.NET Core, které naslouchá na portu poskytnutém službou Cloud Run.

## Co bylo vyzkoušeno {#what-was-tried}

Okno, seznam služeb, protokoly a řádek s chybou byly vyzkoušeny v OpenDevelopu 6.0 v macOS s náhradou za `gcloud`, která dává pevné odpovědi. Zpracování skutečného výstupu `gcloud` 596.0.0 bylo ověřeno proti skutečnému `gcloud` přihlášenému do projektu a skutečná služba Cloud Run byla vypsána a její protokoly přečteny stejnými příkazy. **Nasadit do Cloud Run...** nebylo z IDE proti Google Cloud spuštěno. Windows a Linux vyzkoušeny nebyly.
