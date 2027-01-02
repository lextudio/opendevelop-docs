# AWS Lambda

Doplněk AWS Lambda ukazuje stav nástroje příkazového řádku AWS (`aws`), uvádí vaše funkce Lambda a jejich protokoly a nasazuje projekt do služby Lambda. Je to rozhraní pro `aws` a pro `dotnet lambda`: neobsahuje ani jeden z nich a nikdy nežádá o heslo, klíč ani token a neukládá je.

> **Novinka ve verzi Preview.** Doplněk je součástí vydání `v6.0.2` repozitáře [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) a funguje s OpenDevelopem 6.0.0 a novějším. Nainstalujte ho ze **Správce doplňků**, jak popisuje stránka [Další doplňky](extra-addins.md).

## Co nejdřív potřebujete {#what-you-need-first}

- [AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) s přihlášením (například pomocí `aws sso login`) a s výchozí oblastí. Doplněk hledá `aws` v `PATH` a v obvyklých instalačních složkách.
- Pro nasazování globální nástroj **Amazon.Lambda.Tools** (`dotnet tool install -g Amazon.Lambda.Tools`), existující roli IAM pro funkci a projekt, který jste otevřeli jako důvěryhodnou složku. Lambda je placená služba, i když se využití vejde do bezplatné kvóty.

## Sdělte OpenDevelopu, kde je aws {#tell-opendevelop-where-aws-is}

Pokud je `aws` nainstalován tam, kde ho doplněk nehledá, zvolte ho v části **Nástroje > Možnosti > Nástroje > AWS Lambda**. Stránka ukazuje, co najde automatické vyhledávání. Zvolený soubor se používá sám: pokud neexistuje, okno to uvede.

## Prohlížení funkcí {#look-at-your-functions}

1. Zvolte **Nástroje > AWS Lambda...**. Okno ukazuje verzi `aws`, účet, oblast a pod jakou identitou jste přihlášeni.
2. Pokud žádná identita není, zvolte **Přihlásit (SSO)...**. Spustí `aws sso login` v panelu **Terminál**.
3. Seznam uvádí funkce Lambda v oblasti. Vyberte některou, abyste viděli její modul runtime, stav, paměť a ARN, pomocí **Protokoly** vypište poslední hodinu jejího protokolu do okna **Výstup**, nebo použijte **Kopírovat ARN**.

Když `aws` ohlásí chybu, například chybějící oprávnění, okno zobrazí jeho zprávu dole.

## Nasazení projektu {#deploy-a-project}

Vyberte projekt v panelu **Projekty** a zvolte **Nástroje > Nasadit do služby Lambda...**. Doplněk se zeptá na název funkce, oblast a **název** role IAM (ne její ARN), zobrazí přesný příkaz `dotnet lambda deploy-function` a účet, který použije, a po potvrzení ho spustí v panelu **Terminál**. Doplněk roli nevytváří a výsledek nevidí: potom zvolte **Aktualizovat**.

## Co bylo vyzkoušeno {#what-was-tried}

Okno, seznam funkcí, protokoly a řádek s chybou byly vyzkoušeny v OpenDevelopu 6.0 v macOS s náhradou za `aws`, která dává pevné odpovědi. Výstup skutečných `aws` a `dotnet lambda` **nebyl** ověřen: na počítači nebyly nainstalovány, takže zpracování výstupu vychází z dokumentace AWS. **Nasadit do služby Lambda...** nebylo proti AWS spuštěno. Windows a Linux vyzkoušeny nebyly.
