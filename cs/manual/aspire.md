# Aspire

[Aspire](https://aspire.dev/) spouští sadu služeb z jednoho projektu C#, **AppHost**. Doplněk Aspire takové aplikace vytváří a spouští je z OpenDevelopu s vaším vlastním nástrojem příkazového řádku `aspire`.

> **Novinka ve verzi Preview.** Doplněk je součástí vydání `v6.0.2` repozitáře [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) a funguje s OpenDevelopem 6.0.0 a novějším. Nainstalujte ho ze **Správce doplňků**, jak popisuje stránka [Další doplňky](extra-addins.md).

## Co potřebujete {#what-you-need}

- **Aspire CLI**. Viz [jak ho nainstalovat](https://aspire.dev/get-started/install-cli/). Použil jsem verzi 17.0.2.
- Sadu .NET SDK.
- Docker nebo Podman jen pro prostředky, které běží v kontejnerech, například mezipaměť Redis.

OpenDevelop hledá `aspire` v cestě z části **Nástroje > Možnosti > Nástroje > Aspire**, potom v proměnné `OD_ASPIRE` a potom v `PATH` a v obvyklých instalačních složkách. Rozhraní CLI používá sadu .NET SDK, kterou jste zvolili v části **Nástroje > Možnosti > .NET SDK**. Ve složce, které nedůvěřujete, se **Přidat podporu Aspire**, **Spustit** ani **Přidat integraci** nespustí.

## Začátek s Aspire {#start-with-aspire}

**Nová aplikace.** Zvolte **Soubor > Nová aplikace Aspire...** nebo stejné tlačítko v okně Aspire. Zadejte složku a název. OpenDevelop vytvoří úvodní řešení Aspire (AppHost, výchozí nastavení služeb, webové rozhraní a API), otevře ho a nastaví AppHost jako spouštěný projekt. Poprvé se také stáhnou šablony.

**Stávající řešení.** V kontextové nabídce řešení nebo webového projektu zvolte **Přidat podporu Aspire...** a vyberte projekty, které má Aspire spouštět. Do řešení se přidá nový projekt AppHost a stane se spouštěným projektem. Pokud už řešení AppHost má, projekty se přidají do něj. Vaše projekty služeb se nemění. Chcete-li jednu službu propojit s druhou, použijte sami `WithReference` ve zdrojovém kódu AppHostu.

## Spuštění klávesou F5 {#run-with-f5}

Když je AppHost spouštěným projektem, **F5** spustí AppHost a jeho služby .NET z IDE bez příkazu `aspire`. Kontejnery a ostatní programy stále spouští Aspire.

- Ladicí program se od spuštění programu připojí ke každé službě, která má zarážku nebo používá knihovnu, která ji má. AppHost ladí, pokud má zarážku. Bez zarážek se neladí nic a okno Aspire to uvede.
- Chcete-li ladit jen jeden projekt, klikněte na něj v okně Aspire pravým tlačítkem a zvolte **Při F5 ladit tento projekt**.
- Když se ladí více než jeden program, viz [Ladění několika programů](debugging.md#debug-several-programs).
- **Ctrl+F5** spustí všechno bez ladicího programu. **Shift+F5** zastaví AppHost i všechny služby.
- Služba, která je mimo řešení, nebo jeden soubor C# se spustí, ale neladí se.
- Prohlížeč se sám neotevře. V okně Aspire použijte **Otevřít řídicí panel Aspire**.
- Výstup AppHostu je v panelu Výstup v kategorii **Aspire**. Pokud AppHost ladíte, obsahuje ho i výstup ladění včetně přihlašovacího tokenu řídicího panelu. Než tento výstup budete sdílet, token odstraňte.

## Okno Aspire {#the-aspire-window}

Otevřete ho pomocí **Nástroje > Aspire...**. Řádek pod panelem nástrojů ukazuje verzi CLI, AppHost a zda běží.

| Tlačítko nebo položka nabídky | Co dělá |
|---|---|
| **Spustit** | Spustí v Terminálu `aspire run`. Seznam pak zobrazuje prostředky s jejich stavem, kondicí a koncovými body. |
| **Zastavit** | Zastaví AppHost a jeho prostředky. |
| **Připojit ladicí program** | Připojí se k vybranému projektu .NET. Zarážky fungují od této chvíle, ne od spuštění programu. |
| **Sledovat protokoly vybraného prostředku** | Otevře kartu Terminálu s protokoly. |
| **Přidat integraci** | Spustí v Terminálu `aspire add`. |
| **Zkontrolovat prostředí** | Spustí `aspire doctor` a výsledek zobrazí ve zprávě. |
| **Otevřít řídicí panel Aspire** | Otevře řídicí panel ve vašem prohlížeči. |

Kontextová nabídka prostředku ho také umí otevřít v prohlížeči a spustit, zastavit, restartovat nebo znovu sestavit.

## Vývojový certifikát HTTPS {#the-https-development-certificate}

**Spustit** nikdy nemění, čemu váš počítač důvěřuje. Pokud Terminál hlásí, že vývojový certifikát HTTPS není důvěryhodný, a chcete mu důvěřovat, spusťte toto sami. Systém se vás zeptá na heslo.

```bash
aspire certs trust
```

## Tajné údaje {#secrets}

Příkaz `aspire describe` vypíše celé prostředí každého prostředku včetně tajných údajů. Než jeho výstup zkopírujete do hlášení chyby, přečtěte si ho.

## Co bylo vyzkoušeno {#what-was-tried}

V macOS s čipem Apple s testovací verzí 6.0.0 a Aspire CLI 17.0.2, bez modulu runtime pro kontejnery, prostřednictvím automatizace IDE. Kontroly jsou v `tests/check-aspire.py`.

- **Přidat podporu Aspire** na řešení se dvěma webovými projekty, **Spustit**, připojení ladicího programu a zastavení na zarážce a **Zastavit**.
- **Soubor > Nová aplikace Aspire**, spuštěno jako příkaz, ne kliknutím myší.
- **Sledovat protokoly** a **Přidat integraci** otevřely své karty Terminálu. Protokoly jsem nečetl ani integraci nepřidal.

S pozdější testovací verzí bylo vyzkoušeno také F5 se zarážkou v každé ze dvou služeb: obě se ladily a zastavily na svém řádku a **Zastavit** je ukončilo. Zbytek oddílu [Spuštění klávesou F5](#run-with-f5) vyzkoušen nebyl.

Nezkoušeno: tlačítko pro novou aplikaci, nabídka jednoho projektu, tlačítka řídicího panelu a koncových bodů, výsledek **Zkontrolovat prostředí**, spouštění a zastavování jednotlivých prostředků, stránka možností, prostředky v kontejnerech, Windows a Linux.
