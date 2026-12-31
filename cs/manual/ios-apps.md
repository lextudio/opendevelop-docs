# Aplikace pro iOS: sestavení a spuštění v simulátoru

Tato stránka projde malou aplikaci pro iOS od šablony po simulátor iOS, nejdřív z příkazového řádku a potom pomocí **Ladění** v OpenDevelopu. Potřebuje Mac: nástroje pro iOS používají Xcode.

![Aplikace ze šablony běžící v simulátoru iOS](../../manual/images/ios-hello.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Chcete-li kroky provádět přímo v IDE, použijte průvodce: [Vaše první mobilní aplikace](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Co nejdřív potřebujete {#what-you-need-first}

- Mac s nainstalovaným **Xcode**, který byl jednou otevřen, takže přijal licenci a nainstaloval simulátory.
- **Úlohu .NET iOS**: `dotnet workload install ios`. Ověřte ji pomocí `dotnet workload list`.
- OpenDevelop pro simulátor nepotřebuje podpisovou identitu ani účet Apple. Skutečné zařízení ano: viz [Ladění na iPhonu nebo iPadu](#debug-on-an-iphone-or-ipad).

## Vytvoření a sestavení aplikace {#create-and-build-the-app}

V terminálu:

```
dotnet new ios -n IosApp
cd IosApp
dotnet build -r iossimulator-arm64
```

První sestavení trvalo asi minutu. Vypsalo jedno upozornění, že soubor nastavení Xamarin `Settings.plist` je zastaralý; sestavení přesto uspělo. Aplikace je v `bin/Debug/net*-ios/iossimulator-arm64/IosApp.app`. Na Macu s procesorem Intel použijte `iossimulator-x64`.

Chcete-li ji do simulátoru nahrát ručně:

```
xcrun simctl boot "iPhone 17 Pro"
xcrun simctl install booted bin/Debug/net*-ios/iossimulator-arm64/IosApp.app
xcrun simctl launch booted com.companyname.IosApp
```

Aplikace zobrazila „Hello, iOS!“.

## Spuštění z OpenDevelopu {#run-it-from-opendevelop}

1. Zvolte **Soubor > Otevřít** a vyberte `IosApp.csproj`. OpenDevelop vedle něj vytvoří `IosApp.sln`.
2. V části **Ladění > iOS Simulator** jsou volby **Automaticky** a všechny simulátory, které uvádí `xcrun simctl`, každý se svou verzí iOS. Spuštěný má tečku. Některý vyberte, nebo ponechte **Automaticky**.
3. Zvolte **Ladění > Spustit** (F5). Výstup **Ladění** zobrazí sestavení, potom „Installing on iPhone 17 (iOS 27.2)...“ a aplikace se spustí v simulátoru s připojeným ladicím programem.

**Napoprvé mějte trpělivost.** S volbou **Automaticky** OpenDevelop vybral iPhone 17 s iOS 27.2, který nikdy nebyl spuštěn. Instalace trvala asi pět minut, než se aplikace objevila, a výstup **Ladění** mezitím neukazoval nic nového. Simulátor, který už byl dříve spuštěn, a druhý běh byly mnohem rychlejší: samotné sestavení trvalo sedm sekund. Pokud vás čekání znepokojuje, spusťte simulátor před prvním během jednou sami (`xcrun simctl boot ...` a `xcrun simctl bootstatus ... -b`).

## Ladění na iPhonu nebo iPadu {#debug-on-an-iphone-or-ipad}

Aplikace tam není procesem vašeho Macu, takže se k ní ladicí program nemůže připojit zvenčí. OpenDevelop vloží do aplikace malého agenta (`SharpDbg.IosAgent`). Agent běží uvnitř aplikace a komunikuje s IDE přes kabel USB nebo přes Wi-Fi.

**Co potřebujete.**

- Všechno výše uvedené a zařízení spárované s Macem. Připojte ho kabelem USB, nebo ho mějte ve stejné síti jako Mac.
- Účet Apple, kterým je přihlášen Xcode. Na vyzkoušení aplikace stačí bezplatný: viz [Podepsání aplikace](#sign-the-app).

**Postup.**

1. V části **Ladění > Zařízení iOS** nebo v rozevíracím seznamu vedle **Spustit** na panelu nástrojů jsou vedle simulátorů uvedena spárovaná zařízení, která zná `devicectl`. Tečka označuje to, které je dosažitelné, kabelem nebo přes Wi-Fi. Vyberte své zařízení. Volba se ukládá s projektem. Pokud aplikace pro zařízení zatím nemá platný zřizovací profil, OpenDevelop se po stisknutí F5 zeptá, [jak ji podepsat](#sign-the-app).
2. Stiskněte F5. OpenDevelop sestaví aplikaci pro `ios-arm64` s agentem uvnitř, takže sada iOS SDK podepíše obojí. Spustí aplikaci pomocí `devicectl` a připojí se k agentovi. Když je zapojený kabel, použije ho. Výstup aplikace se zobrazuje v panelu **Ladění**.
3. Nastavujte zarážky, krokujte a prohlížejte proměnné. **Ladění > Ukončit program** ukončí aplikaci na zařízení.

**Dobré vědět.**

- **iOS ukončí aplikaci, která se spouští asi 20 sekund,** a čas na zarážce se počítá. Když jsem v `FinishedLaunching` stál déle, aplikace zmizela a ladicí relace skončila. Po spuštění už takové omezení není: aplikaci jsem na zarážce v časovači podržel 40 sekund a pokračovala.
- **Automaticky** vždy znamená simulátor. Zařízení, které jste zvolili a není připojené, je chyba. OpenDevelop za vás nikdy nevybere jiné.
- Aplikace čeká na připojení IDE až 15 sekund, protože iOS ukončí aplikaci, která se spouští příliš dlouho.
- Přes Wi-Fi používá ladicí program šifrovaný tunel, který macOS udržuje mezi Macem a spárovaným zařízením. Ladicí port není otevřený ostatním v síti.
- Připojení k aplikaci, která už na zařízení běží, není podporováno.
- Pokud F5 hned po otevření řešení selže s `NETSDK1047`, stiskněte ho znovu. Jednou se mi to stalo.

**Co funguje a co ne.** Vyzkoušel jsem to na iPadu Pro (10,5palcovém) s iOS 17.7 přes USB z Macu s čipem Apple a Xcode 27.2 na vývojovém sestavení.

| Funguje | Na zařízení nefunguje |
|---|---|
| Zarážky, i ta, kterou přidáte za běhu aplikace, zarážky na funkci a protokolovaná zpráva na zarážce | Nová hodnota v okně **Lokální proměnné** |
| Krokování bez vnoření, s vnořením a s vystoupením a **Přerušit** | Nastavení dalšího příkazu |
| Lokální proměnné, členy objektu, Automatické a hodnoty v editoru | Paměť, Registry a Zpětný překlad |
| Vyhodnocení výrazu, i takového, který volá metodu nebo přiřazuje hodnotu, například `count = 5` | |
| Zásobník volání, vlákna, paralelní zásobníky a načtené moduly | |
| Zastavení na ošetřené výjimce s jejím typem a zprávou na kartě | |
| Výstup aplikace, **Spustit bez ladění** a nové spuštění aplikace, která už běží | |
| **Restartovat**, který sestaví projekt a spustí aplikaci znovu. Trvalo to 100 sekund | |

**Přes Wi-Fi** bylo na jednom iPadu s iOS 17.7 otestováno: spuštění, zarážka, lokální proměnné, protokolovaná zpráva na zarážce, **Restartovat** a **Ukončit program**.

**Nezkoušeno:** iPhone, novější verze iOS, konfigurace Release, podmínky u zarážek a zařízení, které není připojené.

## Podepsání aplikace {#sign-the-app}

Apple dovolí spustit aplikaci na zařízení jen tehdy, když ji podepsal tým. Týmy pocházejí z účtů v Xcode, protože Apple dovoluje přihlásit se k účtu Apple jen v Xcode.

**Nástroje > Možnosti > Nástroje > Podepisování pro iOS** uvádí týmy z Xcode. Pokud tam váš není, klikněte na tlačítko **Přihlásit se pomocí Xcode** vedle **Týmy**. Okno vás přihlášením provede a skončí, když má Xcode nový tým. Heslo zadáváte v Xcode; OpenDevelop ho nevidí. Chcete-li tým odebrat, odhlaste se v Xcode.

| Účet | Dobré vědět |
|---|---|
| Bezplatný | Profil platí 7 dní a na zařízení mohou být nejvýše 3 takové aplikace |
| Tým Apple Developer Programu (placený) | OpenDevelop také vytvoří vývojový certifikát a zaregistruje zařízení, pokud chybí |

Když spouštíte aplikaci, která pro zařízení nemá platný profil, otevře se okno **Podepsání pro zařízení iOS**:

1. Zvolte tým.
2. Zkontrolujte **ID aplikace**, například `com.example.app`. Nesmí patřit jinému týmu.
3. Zvolte **Vytvořit a pokračovat**.

Tím se ve vašem účtu Apple vytvoří ID aplikace a vývojový profil. **Použít simulátor** místo toho tentokrát spustí aplikaci tam.

- S volbou **Po skončení platnosti automaticky obnovit** vytvoří OpenDevelop při dalším spuštění po vypršení starého profilu nový. Chcete-li mu ve vytváření profilů zabránit, zvolte v možnostech v části **Zřizovací profily** hodnotu **Používat jen existující**.
- OpenDevelop uchovává tým a ID aplikace ve vašem vlastním nastavení projektu, ne v souboru projektu.
- Projekt, který uvádí vlastní `CodesignKey` nebo `CodesignProvision`, se ponechá, jak je.
- Klíč App Store Connect zde není potřeba. Je jen pro [aplikace pro Mac](publishing.md#macos).

Přihlášení pomocí Xcode bylo vyzkoušeno na Macu. Vývojáři si také nechali vytvořit profil pro aplikaci, která pak běžela na iPadu. Udělali to příkazem, ne klávesou F5 a oknem **Podepsání pro zařízení iOS**, které vyzkoušeno nebylo.

## Co bylo vyzkoušeno {#what-was-tried}

V macOS (čip Apple) s Xcode 27.2, úlohou iOS 27.2, OpenDevelopem 6.0 a výše uvedenou šablonou: sestavení, instalace a spuštění z příkazového řádku na simulátoru iOS 26.5; a **Ladění > Spustit** v IDE, které sestavilo, nainstalovalo na simulátor iOS 27.2 a dostalo se do stavu „debugging“ s běžící aplikací. **Nezkoušeno:** zarážky v aplikaci pro iOS v simulátoru, Hot Reload, sestavení release a App Store, Mac s procesorem Intel, aplikace pro iOS v MAUI (návrhář MAUI viz [Vizuální návrháři](designers.md)).
