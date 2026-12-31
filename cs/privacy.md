# Soukromí

Tato stránka se týká webu [opendevelop.net](https://opendevelop.net), který provozuje LeXtudio Inc. Netýká se programu OpenDevelop, který si instalujete. Poslední změna 26. prosince 2026.

## Google Analytics, jen pokud souhlasíte {#google-analytics-only-if-you-accept}

Chtěli bychom vědět, které stránky se čtou, abychom je mohli zlepšovat. Web k tomu používá Google Analytics prostřednictvím Google Tag Manager, ale jen poté, co zvolíte **Accept**. Předtím, a pokud zvolíte **Reject**, váš prohlížeč kvůli tomuto webu Google nekontaktuje a web nenastavuje žádné soubory cookie.

Pokud souhlasíte:

- Google dostává stránky, které otevřete, jak daleko je posunete a které odkazy a stažení zvolíte, spolu s druhem vašeho prohlížeče a zařízení, přibližnou polohou a IP adresou.
- Váš prohlížeč ukládá soubory cookie `_ga` a `_ga_4NTTFFSEWG` až na dva roky. Spojují návštěvy z téhož prohlížeče.
- Google může údaje zpracovávat ve Spojených státech a dalších zemích. Viz [jak Google tyto údaje používá](https://policies.google.com/technologies/partner-sites).

My vidíme statistiky, ne vaše jméno.

## Změna vaší volby {#change-your-choice}

Svou volbu můžete kdykoli změnit: <CookieSettings />. Zvolíte-li **Reject** poté, co jste dříve souhlasili, web zastaví Google Analytics a odstraní jeho soubory cookie.

Váš prohlížeč si volbu pamatuje ve svém místním úložišti. Neposílá se nám. Odstraníte-li v prohlížeči data tohoto webu, web se zeptá znovu.

## Cloudflare {#cloudflare}

Tento web doručuje Cloudflare. Jako každý webový server dostává vaši IP adresu a adresu stránky, o kterou žádáte. Viz [zásady ochrany osobních údajů společnosti Cloudflare](https://www.cloudflare.com/privacypolicy/).

## OpenDevelop v prohlížeči {#opendevelop-in-the-browser}

Webová verze běží ve vašem prohlížeči na [ide.opendevelop.net](https://ide.opendevelop.net/). IDE pracuje ve vašem prohlížeči a váš kód nám neposílá. Jen když používáte Git s GitHubem, prochází to, co klonujete a odesíláte, přes náš server. Tento oddíl se týká pouze této adresy. Používáte-li webovou verzi na [cizím serveru](manual/web-server.md), zeptejte se jeho provozovatelů.

- Vaše soubory, nastavení a balíčky, které obnovíte, zůstávají v tomto prohlížeči, v úložišti, které pro tuto adresu uchovává. Otevřete-li složku svého počítače, OpenDevelop v ní soubory čte a mění poté, co se vás prohlížeč zeptal.
- Dokud má dokument neuložené změny, prohlížeč uchovává kopii jeho textu v tomtéž úložišti spolu s názvy otevřeného řešení a souborů a polohou kurzoru. Kopie zmizí, když dokument uložíte nebo zavřete. Text, který se po pádu nepodařilo obnovit, zůstane, dokud ho neodstraníte.
- Stránku doručuje Cloudflare, stejně jako tento web.
- Když klonujete, stahujete (pull) nebo odesíláte (push), váš prohlížeč posílá požadavky Gitu na ide.opendevelop.net a tamní malý program, který běží u Cloudflare, je předává na GitHub. GitHub neodpovídá stránkám jiných webů přímo. Názvy repozitářů, jejich obsah a vaše přihlášení tímto programem procházejí. Samotný program nemá kód, který by je ukládal nebo zaznamenával. Běží však u Cloudflare, která může uchovávat protokoly požadavků s vaší IP adresou a názvy repozitářů: viz [zásady ochrany osobních údajů společnosti Cloudflare](https://www.cloudflare.com/privacypolicy/). [Jeho kód](https://github.com/lextudio/opendevelop-web/blob/master/server.js) si můžete přečíst.
- Přihlašujete se na vlastní stránce GitHubu pomocí GitHub App **OpenDevelop Web**, takže vaše heslo nikdy nezískáme. GitHub dá stránce klíč nejvýše na osm hodin. Je jen v paměti stránky a zmizí, když ji zavřete nebo znovu načtete. V nastavení na GitHubu můžete oprávnění kdykoli odebrat. Viz [prohlášení o ochraně osobních údajů společnosti GitHub](https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement).
- Po přihlášení získá váš prohlížeč vaše jméno, obrázek a seznam repozitářů přímo z GitHubu.
- Bez Gitu žádné přihlášení nepotřebujete a nic z toho se neděje.
- Když obnovujete nebo hledáte balíčky, váš prohlížeč kontaktuje nuget.org a všechny ostatní zdroje balíčků, které jste přidali. Dostávají vaši IP adresu a názvy balíčků. Pro nuget.org viz [prohlášení o ochraně osobních údajů společnosti Microsoft](https://go.microsoft.com/fwlink/?LinkId=521839).
- Program, který spustíte, může sám kontaktovat jiné servery.
- Ve webové verzi žádný Google Analytics není. Pokud jste ho přijali na opendevelop.net, váš prohlížeč posílá jeho dva soubory cookie také na ide.opendevelop.net; tam je nepoužíváme.

Chcete-li odstranit vše, odstraňte v prohlížeči data webu ide.opendevelop.net. Soubory ve složkách vašeho počítače zůstanou.

## Otázky {#questions}

Otevřete issue v [lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues). Issue jsou veřejné, proto do nich nepište osobní údaje.
