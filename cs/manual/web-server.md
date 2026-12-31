---
description: Provozujte webovou verzi OpenDevelopu na vlastní adrese. Jak ji nasadit na Cloudflare, co musí posílat jiný server a jak ji aktualizovat.
---

# Webová verze na vlastním serveru

[ide.opendevelop.net](web.md) dostane novou verzi, když ji zveřejníme. Chcete-li sami rozhodovat, kdy se změní, provozujte webovou verzi na vlastní adrese. Je to složka hotových souborů v repozitáři [lextudio/opendevelop-web](https://github.com/lextudio/opendevelop-web). IDE běží v prohlížeči návštěvníka, takže server nepotřebuje .NET ani databázi. Jen [Git](web.md#git) potřebuje na serveru malý program, který je pro Cloudflare připraven.

## Nejdřív zvolte adresu {#choose-the-address-first}

- Použijte vlastní název hostitele, například `ide.example.com`, se soubory v jeho kořeni. Programy, které spouštějí vaši uživatelé, mají stejnou adresu jako IDE, proto na ni neumisťujte jiný web.
- Konečný název zvolte dřív, než ho začnou používat ostatní. Prohlížeče uchovávají projekty a nastavení vašich uživatelů pro jednu adresu, takže se na jinou nepřesunou.
- Potřebuje HTTPS s certifikátem, kterému prohlížeče důvěřují. Bez něj funguje jen `http://localhost` pro vyzkoušení na vlastním počítači.

## Nasazení na Cloudflare {#deploy-to-cloudflare}

1. Vytvořte fork repozitáře.
2. V `wrangler.jsonc` změňte `routes` na svou adresu, nebo je odstraňte, chcete-li použít adresu, kterou vám přidělí Cloudflare.
3. V řídicím panelu Cloudflare vytvořte ze svého repozitáře Worker s názvem `opendevelop-web`, bez příkazu pro sestavení a s příkazem pro nasazení `npx wrangler deploy`.

Každý push potom nasadí složku `site`. Nasadit lze také z počítače s Node.js 22 nebo novějším:

```bash
npm install
npx wrangler login
npm run deploy
```

Vypněte funkce, které soubory cestou mění, například Rocket Loader a Email Address Obfuscation.

### Git a přihlášení na GitHubu {#github-app}

`server.js` v repozitáři předává požadavky Gitu na GitHub a odpovídá na adresy začínající `/open/`. Ve `wrangler.jsonc` jmenují `GITHUB_APP_ID` a `GITHUB_APP_NAME` aplikaci ide.opendevelop.net, která pro vaši adresu nefunguje. Zvolte jednu možnost:

- **Bez přihlášení:** obě hodnoty odstraňte. Pak může každý, kdo může otevřít váš web, přes něj klonovat veřejné repozitáře. Soukromé repozitáře a `git push` nefungují.
- **Vlastní aplikace:** každý se musí přihlásit a soukromé repozitáře a `git push` fungují.
  1. [Zaregistrujte GitHub App](https://github.com/settings/apps/new) s adresou zpětného volání `https://<your address>/github/signed-in` a oprávněním repozitáře **Contents: Read and write**. Umožněte instalaci libovolnému účtu, ponechte zapnuté vypršení platnosti uživatelských tokenů a vypněte webhook.
  2. Její ID klienta vložte do `GITHUB_APP_ID` a poslední část její veřejné adresy do `GITHUB_APP_NAME`.
  3. Vytvořte pro aplikaci tajný klíč klienta a přidejte ho do Workeru v řídicím panelu Cloudflare jako tajný údaj `GITHUB_APP_SECRET`. Nikdy ho nevkládejte do souboru repozitáře.

## Použití jiného serveru {#use-another-server}

Funguje libovolný server statických souborů, pokud posílá složku `site` s těmito hlavičkami. Jsou v souboru `_headers`, který Cloudflare čte a většina ostatních serverů ne, proto je zadejte do konfigurace svého serveru. `/open/` a Git tam nefungují, pokud `server.js` nespustíte nějakým vlastním způsobem.

| Pro | Hlavička | Proč |
|---|---|---|
| Každý soubor | `Cross-Origin-Opener-Policy: same-origin` | Stránka sdílí paměť se svými workery |
| Každý soubor | `Cross-Origin-Embedder-Policy: require-corp` | Totéž |
| Soubory `.wasm` | `Content-Type: application/wasm` | Prohlížeč je kompiluje, zatímco přicházejí |
| `parts` ve složce `v-...` | `Content-Encoding: zstd` | Tyto soubory už jsou komprimované. Server je nesmí komprimovat znovu |
| `index.html` | `Cache-Control: no-cache` | Prohlížeč se pokaždé ptá na novou verzi |
| Složka `v-...` | `Cache-Control: public, max-age=31536000, immutable` | Její soubory se nikdy nemění. Nová verze má novou složku |

Chybějící soubor musí dostat odpověď 404 bez poslední hlavičky. Jinak by si prohlížeč tuto odpověď ponechal.

## Ověření {#check-it}

Otevřete svou adresu v prohlížeči Chrome nebo Edge. Pokud chybí obě hlavičky `Cross-Origin`, stránka to řekne dřív, než začne velké stahování. Potom otevřete ukázku `Menu` a stiskněte Ctrl+F5, jako v oddílu [Vyzkoušejte ukázku](web.md#try-a-sample). Tím se otestuje i sada .NET SDK, kterou prohlížeč stahuje až tehdy.

## Aktualizace {#update}

Převezměte do svého forku nové commity z repozitáře. Na jiném serveru nejdřív zkopírujte novou složku `v-...` a `index.html` až naposledy, aby nikdo nedostal stránku, jejíž soubory tam ještě nejsou. Starou složku nějakou dobu ponechte pro karty, které jsou stále otevřené.

## Za co odpovídáte {#what-you-are-responsible-for}

Tento server provozujete vy, takže jeho protokoly a oznámení o ochraně osobních údajů jsou vaše záležitost. S Gitem přes něj prochází kód a přihlášení vašich uživatelů. [Stránka o soukromí](../privacy.md#opendevelop-in-the-browser) tohoto webu se týká jen ide.opendevelop.net. Prohlížeče vašich uživatelů při obnovování balíčků kontaktují také nuget.org nebo zdroje balíčků, které přidali.

Licence všeho na webu jsou ve složce `licenses`. Tuto složku ponechte na místě.

Tato stránka vychází ze souboru README a souborů repozitáře. Vlastní kopii jsem nenasadil.
