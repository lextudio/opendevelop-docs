# iOS-alkalmazások: összeállítás és futtatás a szimulátorban

Ez a lap végigvezet egy kis iOS-alkalmazáson a sablontól az iOS-szimulátorig, először a parancssorral, majd az OpenDevelop **Hibakeresés** funkciójával. Mac szükséges hozzá: az iOS-eszközök Xcode-ot használnak.

![A sablonalkalmazás fut az iOS-szimulátorban](../../manual/images/ios-hello.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Ha az IDE-ben szeretné követni a lépéseket, használjon útmutatót: [Az első mobilalkalmazása](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Amire előbb szüksége lesz {#what-you-need-first}

- Egy Mac, rajta telepített és egyszer megnyitott **Xcode**, hogy elfogadja a licencét és telepítse a szimulátorokat.
- A .NET **iOS-számításifeladata**: `dotnet workload install ios`. Ellenőrizze a `dotnet workload list` paranccsal.
- A szimulátorhoz az OpenDevelopnak nincs szüksége aláíró identitásra vagy Apple-fiókra. Valódi eszközhöz igen: lásd: [Hibakeresés iPhone-on vagy iPaden](#debug-on-an-iphone-or-ipad).

## Az alkalmazás létrehozása és összeállítása {#create-and-build-the-app}

Terminálban:

```
dotnet new ios -n IosApp
cd IosApp
dotnet build -r iossimulator-arm64
```

Az első összeállítás körülbelül egy percig tartott. Egy figyelmeztetést írt ki, hogy a Xamarin beállításfájlja, a `Settings.plist` elavult; az összeállítás ettől még sikerült. Az alkalmazás a `bin/Debug/net*-ios/iossimulator-arm64/IosApp.app` helyen van. Intel processzoros Macen használja az `iossimulator-x64` értéket.

Kézzel szimulátorra helyezéshez:

```
xcrun simctl boot "iPhone 17 Pro"
xcrun simctl install booted bin/Debug/net*-ios/iossimulator-arm64/IosApp.app
xcrun simctl launch booted com.companyname.IosApp
```

Az alkalmazás a „Hello, iOS!” szöveget jelenítette meg.

## Futtatás az OpenDevelopból {#run-it-from-opendevelop}

1. Válassza a **Fájl > Megnyitás** parancsot, és jelölje ki az `IosApp.csproj` fájlt. Az OpenDevelop mellé hoz létre egy `IosApp.sln` fájlt.
2. A **Hibakeresés > iOS Simulator** alatt az **Automatikus** és minden olyan szimulátor választható, amelyet az `xcrun simctl` felsorol, mindegyik az iOS-verziójával. Az elindítottat pont jelöli. Válasszon egyet, vagy hagyja az **Automatikus** beállítást.
3. Válassza a **Hibakeresés > Futtatás** parancsot (F5). A **Hibakeresés** kimenet mutatja az összeállítást, majd az „Installing on iPhone 17 (iOS 27.2)...” üzenetet, és az alkalmazás a szimulátorban csatlakoztatott hibakeresővel indul el.

**Legyen türelemmel az első alkalommal.** Az **Automatikus** beállítással az OpenDevelop egy még soha el nem indított, iOS 27.2-es iPhone 17-et választott. A telepítési lépés körülbelül öt percig tartott, mire az alkalmazás megjelent, és a **Hibakeresés** kimenetben közben semmi új nem jelent meg. Egy korábban már elindított szimulátor és egy második futtatás jóval gyorsabb volt: maga az összeállítás hét másodpercig tartott. Ha aggasztja a várakozás, az első futtatás előtt indítsa el egyszer maga a szimulátort (`xcrun simctl boot ...` és `xcrun simctl bootstatus ... -b`).

## Hibakeresés iPhone-on vagy iPaden {#debug-on-an-iphone-or-ipad}

Ott az alkalmazás nem a Mac folyamata, ezért a hibakereső kívülről nem tud csatlakozni hozzá. Az OpenDevelop egy kis ügynököt (`SharpDbg.IosAgent`) tesz az alkalmazásba. Az ügynök az alkalmazáson belül fut, és USB-kábelen vagy Wi-Fi-n keresztül beszél az IDE-vel.

**Amire szüksége van.**

- A fentiek mind, és a Mackel párosított eszköz. Csatlakoztassa USB-kábellel, vagy legyen ugyanabban a hálózatban, mint a Mac.
- Egy Apple-fiók, amellyel az Xcode be van jelentkezve. Az alkalmazás kipróbálásához egy ingyenes is elég: lásd: [Az alkalmazás aláírása](#sign-the-app).

**Lépések.**

1. A **Hibakeresés > iOS-eszköz** alatt, vagy az eszköztáron a **Futtatás** melletti legördülő listában a `devicectl` által ismert párosított eszközök a szimulátorok mellett szerepelnek. Pont jelöli azt, amelyik elérhető, kábelen vagy Wi-Fi-n. Válassza ki az eszközét. A választás a projekttel együtt tárolódik. Ha az alkalmazásnak még nincs érvényes kiépítési profilja az eszközhöz, az OpenDevelop az F5 lenyomásakor megkérdezi, [hogyan írja alá](#sign-the-app).
2. Nyomja le az F5 billentyűt. Az OpenDevelop `ios-arm64` célra állítja össze az alkalmazást az ügynökkel együtt, így az iOS SDK mindkettőt aláírja. A `devicectl` segítségével elindítja az alkalmazást, és csatlakozik az ügynökhöz. Bedugott kábel esetén a kábelt használja. Az alkalmazás kimenete a **Hibakeresés** panelen jelenik meg.
3. Állítson be töréspontokat, lépkedjen, és nézze meg a változókat. A **Hibakeresés > Folyamat leállítása** befejezi az alkalmazást az eszközön.

**Jó tudni.**

- **Az iOS leállítja azt az alkalmazást, amelynek az indulása körülbelül 20 másodpercig tart,** és a töréspontnál töltött idő is számít. Amikor a `FinishedLaunching` metódusban ennél tovább álltam meg, az alkalmazás eltűnt, és a hibakeresési munkamenet véget ért. Az indulás után nincs ilyen korlát: az alkalmazást egy időzítőben lévő töréspontnál 40 másodpercig tartottam, és folytatta.
- Az **Automatikus** mindig szimulátort jelent. A kiválasztott, de nem csatlakoztatott eszköz hiba. Az OpenDevelop sosem választ helyette másikat.
- Az alkalmazás legfeljebb 15 másodpercet vár az IDE csatlakozására, mert az iOS leállítja a túl lassan induló alkalmazást.
- Wi-Fi-n a hibakereső azt a titkosított alagutat használja, amelyet a macOS tart fenn a Mac és a párosított eszköz között. A hibakeresési port nem nyitott a hálózat többi tagja számára.
- Az eszközön már futó alkalmazáshoz való csatlakozás nem támogatott.
- Ha a megoldás megnyitása utáni F5 `NETSDK1047` hibával meghiúsul, nyomja le újra. Velem egyszer megtörtént.

**Mi működik, és mi nem.** Ezt egy iOS 17.7-es iPad Prón (10,5 hüvelykes) USB-n, egy Apple-chipes, Xcode 27.2-es Macről, egy fejlesztői összeállításon próbáltam ki.

| Működik | Eszközön nem működik |
|---|---|
| Töréspontok, az alkalmazás futása közben hozzáadott is, függvénytöréspontok és naplóüzenet egy törésponton | Új érték a **Helyi változók** ablakban |
| Átlépés, belépés, kilépés és **Megszakítás** | A következő utasítás beállítása |
| Helyi változók, egy objektum tagjai, Automatikus változók és értékek a szerkesztőben | Memória, Regiszterek és Visszafejtett gépi kód |
| Kifejezés kiértékelése, metódust hívó vagy értéket adó is, például `count = 5` | |
| Hívási verem, szálak, párhuzamos vermek és betöltött modulok | |
| Megállás egy kezelt kivételnél, a típusával és üzenetével egy kártyán | |
| Az alkalmazás kimenete, **Futtatás hibakereső nélkül**, és egy már futó alkalmazás újbóli indítása | |
| Az **Újraindítás**, amely összeállítja a projektet, és újra elindítja az alkalmazást. 100 másodpercig tartott | |

**Wi-Fi-n** egy iOS 17.7-es iPaden ezeket teszteltük: indítás, töréspont, helyi változók, naplóüzenet egy törésponton, **Újraindítás** és **Folyamat leállítása**.

**Nem próbáltuk ki:** iPhone-t, újabb iOS-verziókat, a Release konfigurációt, töréspontfeltételeket és nem csatlakoztatott eszközt.

## Az alkalmazás aláírása {#sign-the-app}

Az Apple csak akkor engedi egy alkalmazás futását eszközön, ha egy csapat aláírta. A csapatok az Xcode fiókjaiból származnak, mert az Apple csak az Xcode-nak engedi az Apple-fiókba való bejelentkezést.

Az **Eszközök > Beállítások > Eszközök > iOS-aláírás** lap az Xcode csapatait sorolja fel. Ha az Öné nincs ott, kattintson a **Csapatok** melletti **Bejelentkezés az Xcode-dal** gombra. Az ablak végigvezeti a bejelentkezésen, és akkor ér véget, amikor az Xcode-ban új csapat jelenik meg. A jelszót az Xcode-ban adja meg; az OpenDevelop nem látja. Egy csapat eltávolításához jelentkezzen ki az Xcode-ban.

| Fiók | Jó tudni |
|---|---|
| Ingyenes | Egy profil 7 napig érvényes, és legfeljebb 3 ilyen alkalmazás lehet egy eszközön |
| Az Apple Developer Program csapata (fizetős) | Az OpenDevelop fejlesztői tanúsítványt is létrehoz és regisztrálja az eszközt, ha hiányoznak |

Ha olyan alkalmazást indít, amelynek nincs érvényes profilja az eszközhöz, megnyílik az **Aláírás iOS-eszközhöz** ablak:

1. Válassza ki a csapatot.
2. Ellenőrizze az **Alkalmazásazonosítót**, például `com.example.app`. Nem tartozhat másik csapathoz.
3. Válassza a **Létrehozás és folytatás** gombot.

Ez létrehozza az alkalmazásazonosítót és egy fejlesztői profilt az Apple-fiókjában. A **Szimulátor használata** gomb ezúttal inkább ott indítja el az alkalmazást.

- Az **Automatikus megújítás lejáratkor** beállítással az OpenDevelop a régi lejárta utáni következő indításkor új profilt készít. Ha nem szeretné, hogy profilokat készítsen, válassza a beállításokban a **Kiépítési profilok** alatt a **Csak a meglévők használata** lehetőséget.
- Az OpenDevelop a csapatot és az alkalmazásazonosítót a projekt Ön saját beállításaiban tartja, nem a projektfájlban.
- Azt a projektet, amely saját `CodesignKey` vagy `CodesignProvision` értéket nevez meg, változatlanul hagyja.
- Itt nincs szükség App Store Connect-kulcsra. Az csak a [Mac-alkalmazásokhoz](publishing.md#macos) kell.

Az Xcode-os bejelentkezést egy Macen próbáltuk ki. A fejlesztők egy alkalmazáshoz profilt is készíttettek, amely aztán egy iPaden futott. Ezt paranccsal tették, nem az F5-tel és az **Aláírás iOS-eszközhöz** ablakkal, amelyet nem próbáltunk ki.

## Mit próbáltunk ki {#what-was-tried}

macOS-en (Apple-chip), Xcode 27.2-vel, a 27.2-es iOS-számításifeladattal, az OpenDevelop 6.0-val és a fenti sablonnal: a parancssori összeállítást, telepítést és indítást egy iOS 26.5-ös szimulátoron; valamint a **Hibakeresés > Futtatás** parancsot az IDE-ben, amely összeállított, telepített egy iOS 27.2-es szimulátorra, és eljutott a „debugging” állapotig, futó alkalmazással. **Nem próbáltuk ki:** töréspontokat iOS-alkalmazásban a szimulátorban, Hot Reloadot, kiadási összeállításokat és az App Store-t, Intel processzoros Macet, MAUI iOS-alkalmazásokat (a MAUI-tervezőről lásd: [Tervezők](designers.md)).
