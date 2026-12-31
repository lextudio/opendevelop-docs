# GitHub

OpenDevelop umí zobrazit vaše repozitáře na GitHubu a některý naklonovat a otevřít. Tato stránka se týká desktopové verze. [Webová verze](web.md#git) se přihlašuje jinak.

K používání OpenDevelopu nepotřebujete účet na GitHubu a sám od sebe vás nikdy nežádá o přihlášení.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Chcete-li kroky provádět přímo v IDE, použijte průvodce: [Pracujte s GitHubem](walkthroughs/use-github.md).
<!-- /walkthroughs -->

## Co přidá přihlášení {#what-a-sign-in-adds}

| Chcete-li | Bez přihlášení | Po přihlášení |
|---|---|---|
| Vytvářet, upravovat, sestavovat a ladit projekty | Ano | Ano |
| Klonovat veřejné repozitáře | Ano | Ano |
| Zobrazovat a prohledávat své repozitáře | Ne | Ano |
| Klonovat soukromé repozitáře | Pokud se Git umí přihlásit | Ano |
| Odesílat změny na GitHub | Pokud se Git umí přihlásit | Pokud se Git umí přihlásit |

Přihlášení slouží pro seznam a klonování. Když později provádíte pull nebo push, používá `git` vlastní přihlášení, stejně jako v terminálu.

## Klonování a otevření repozitáře {#clone-and-open-a-repository}

Ve svém počítači potřebujete `git`.

1. Zvolte **Soubor > Otevřít repozitář GitHub** nebo tlačítko na Úvodní stránce.
2. Vyberte některý ze svých repozitářů. **Hledat repozitáře** a seznam vlastníků seznam zkrátí. U jakéhokoli jiného repozitáře zadejte do pole **Repozitář** `owner/name` nebo jeho adresu na github.com.
3. Chcete-li, zvolte jinou **Větev:** nebo **Složku**.
4. Zvolte **Klonovat**.

**Zrušit** zastaví běžící klonování a odstraní jeho novou složku.

OpenDevelop získá také submoduly. Potom otevře řešení, jinak projekt nebo `README.md`. Pokud už repozitář ve složce je, tlačítko má název **Otevřít**.

Složka, která je pro OpenDevelop nová, může nejdřív žádat o vaši [důvěru](workspace-trust.md).

## Přihlášení {#sign-in}

1. Na pravém konci řádku nabídek zvolte **Přihlásit se**. Tabulka ukazuje, co přihlášení přidá.
2. Zvolte tam **Přihlásit se**. OpenDevelop zobrazí kód.
3. Zvolte **Kopírovat kód a otevřít GitHub**. Otevře se váš prohlížeč.
4. Zadejte kód na GitHubu a povolte aplikaci **OpenDevelop Desktop**. Smí vaše repozitáře jen číst. Webová verze používá jinou aplikaci.

Váš obrázek a jméno pak nahradí **Přihlásit se**. Zadávejte jen kód, který vám zobrazí OpenDevelop, nikdy ne ten, který vám někdo pošle.

OpenDevelop nikdy nezíská vaše heslo. Přihlášení uchovává v úložišti tajných údajů vašeho systému, takže po restartu zůstanete přihlášeni:

| Systém | Úložiště |
|---|---|
| Windows | Správce přihlašovacích údajů |
| macOS | Klíčenka |
| Linux | Klíčenka vaší pracovní plochy prostřednictvím programu `secret-tool`. Bez tohoto programu přihlášení skončí s OpenDevelopem |

## Když soukromý repozitář chybí {#if-a-private-repository-is-missing}

OpenDevelop vidí jen ty soukromé repozitáře, ke kterým jste aplikaci dali přístup:

1. Klikněte na své jméno v řádku nabídek a zvolte **Spravovat přístup k repozitářům**.
2. Na GitHubu zvolte účet nebo organizaci a potom repozitáře. Organizace to může muset schválit.
3. Vraťte se do okna **Otevřít repozitář GitHub** a zvolte **Aktualizovat**.

## Odhlášení {#sign-out}

Klikněte na své jméno a zvolte **Odhlásit se**. Tím se přihlášení odstraní z vašeho počítače. Chcete-li odvolat i oprávnění, odeberte **OpenDevelop Desktop** ve [svém nastavení na GitHubu](https://github.com/settings/apps/authorizations).

Tato stránka byla napsána podle zdrojového kódu. V desktopové verzi se zatím nikdo nepřihlásil skutečným účtem a ostatní kroky jsem také nezkoušel.
