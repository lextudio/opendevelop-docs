# Android SDK a emulátory

S nástroji Androidu pracují dvě okna OpenDevelopu: **Správce sady Android SDK** instaluje a odebírá části sady Android SDK a **Správce zařízení** uvádí zařízení, na která mohou cílit návrháři, včetně emulátorů Androidu. Obě spouštějí nástroje příkazového řádku sady Android SDK (`sdkmanager`, `avdmanager`) a zobrazují, co hlásí.

Tato okna byla vyzkoušena v macOS (čip Apple) se sadou Android SDK, která už byla nainstalována v `~/Library/Android/sdk`, a s OpenDevelopem 5.9.8 a testovací verzí 6.0.0, jak je uvedeno níže. Windows a Linux vyzkoušeny nebyly.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Chcete-li kroky provádět přímo v IDE, použijte průvodce: [Vaše první mobilní aplikace](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Otevření oken {#open-the-windows}

Obě položky jsou v nabídce **Nástroje**: **Správce sady Android SDK...** a **Správce zařízení...**.

## Která sada Android SDK se používá {#which-android-sdk-is-used}

Sestavení a ladění v IDE používají stejnou sadu SDK. IDE použije první z těchto:

1. `AndroidSdkDirectory`, pokud ho váš projekt nastavuje.
2. Proměnnou prostředí `AndroidSdkDirectory`, se kterou bylo IDE spuštěno.
3. Složku, kterou jste zvolili ve Správci sady Android SDK.
4. `ANDROID_HOME`.
5. `ANDROID_SDK_ROOT`.
6. Obvyklou složku vašeho systému, například `~/Library/Android/sdk` v macOS.

U složek v položkách 3 až 6 se složka bez `platform-tools/adb` nebo bez `platforms` přeskočí a žádná zpráva to neuvede. Sestavení z příkazového řádku volbu ve správci SDK nečte.

V macOS s čipem Apple se nová aplikace pro Android sestavená v IDE bez nastavení sady SDK sestavila, zatímco `dotnet build` z příkazového řádku na stejném počítači selhal s XA5207. Výše uvedené pořadí ani ladění jsem nezkoušel.

## Správce sady Android SDK {#android-sdk-manager}

![Okno Správce sady Android SDK](../../manual/images/android-sdk-manager.png)

Okno má název **Android SDK a nástroje**. Shora dolů:

- **Umístění sady Android SDK** je pole s rozevíracím seznamem a tlačítkem **...** pro vyhledání složky. Testovací sada SDK v `~/Library/Android/sdk` byla nalezena bez jakéhokoli nastavení.
- Karty **Platformy** a **Nástroje**. Každá je strom se sloupci Název, Verze, Velikost a Stav. Nápověda nad stromem říká „Zaškrtnutím či zrušením zaškrtnutí vyberte položky k instalaci nebo odebrání.“
- Tlačítko vlevo dole, které hlásí například „2 Updates Available“, počítadlo „Install: 0“ a tlačítko **Použít změny**. Na snímku, kde není nic zaškrtnuto, je **Použít změny** neaktivní.

Karta **Platformy** má jeden uzel pro každou úroveň API, například „API Level 36“ a „Android 15.0 (API 35)“, a uzel pro každou verzi Preview. Vyplněný čtvereček v zaškrtávacím poli znamená, že jsou nainstalovány některé, ale ne všechny balíčky pod uzlem.

Na testovacím počítači nástroj uváděl 613 balíčků, z nichž 13 bylo nainstalováno: tři platformy, čtyři verze Build-Tools, Platform-Tools, dvě verze Command-line Tools, Emulator, jeden obraz systému a jeden NDK. Načtení seznamu trvá několik sekund.

### Instalace a odebírání balíčků {#install-and-remove-packages}

Zaškrtněte balíček nebo zrušte zaškrtnutí nainstalovaného a stiskněte **Použít změny**. Sloupec Stav během instalace ukazoval „Bude nainstalováno“ a potom „Nainstalováno“. Text během odebírání jsem neviděl.

Vyzkoušel jsem to s malým balíčkem `sources;android-30` („Sources for Android 30“). Zobrazil „Bude nainstalováno“, asi po 20 sekundách „Nainstalováno“ a složka `~/Library/Android/sdk/sources/android-30` existovala. Stejným způsobem jsem ho zase odebral a složka zmizela. Bylo to v testovací verzi 6.0.0. Vývojáři OpenDevelopu uvádějí, že instalace balíčku ve verzi 5.9.8 mohla selhat s „Broken pipe“; ve verzi 5.9.8 jsem to nezkoušel. Větší balíčky a obrazy systému vyzkoušeny nebyly.

Nezkoušeno: karta **Nástroje**, tlačítko **...**, volba jiného umístění sady SDK a tlačítko „Updates Available“.

## Správce zařízení {#device-manager}

![Okno Správce zařízení](../../manual/images/android-device-manager.png)

Okno má název **Spravovat zařízení**. Má jeden seznam pro všechny druhy zařízení:

- **Tento počítač**,
- **Simulátory iOS** s jejich modulem runtime a stavem,
- **Emulátory Androidu** s jejich úrovní API a stavem.

Řádek nad seznamem říká, zda je každý zdroj připraven, například „iOS simulators: ready   Android emulators: ready“. Seznam emulátorů Androidu se objeví několik sekund po otevření okna. Okno ho čte spuštěním `avdmanager list avd`. Na testovacím počítači zobrazilo jediné existující virtuální zařízení, `maui_preview_35`, s modulem runtime „Android API 35“ a stavem Shutdown. Ověřil jsem, že `avdmanager` uvádí totéž zařízení.

Tlačítka vpravo jsou **Spustit**, **Zastavit**, **Upravit...**, **Odstranit...** a **Skrýt ve výběrech**, dále **Nové simulátory iOS...** a **Nový emulátor Androidu...** a **Aktualizovat**. Prvních pět působí na vybraný řádek a jsou neaktivní, dokud není nic vybráno. **Aktualizovat** znovu načte všechny zdroje; bylo to vyzkoušeno a seznam zůstal stejný.

V testu se mi nepodařilo vybrat řádek myší, takže **Spustit**, **Zastavit**, **Upravit...**, **Odstranit...** a **Skrýt ve výběrech** vyzkoušeny nebyly.

### Nový emulátor Androidu {#new-android-emulator}

![Okno Vytvořit virtuální zařízení s Androidem](../../manual/images/android-new-emulator.png)

**Nový emulátor Androidu...** otevře okno **Vytvořit virtuální zařízení s Androidem**:

- Vlevo: **Název**, **Základní zařízení**, **Procesor**, **OS** a zaškrtávací políčka **Google APIs** a **Google Play Store**.
- Uprostřed: tabulka vlastností s hodnotou u každé (baterie, fotoaparáty, jádra CPU, GPS, režim emulace GPU, hustota LCD, paměť (RAM), velikost karty SD a další), tlačítko na konci každého řádku pro jeho odebrání a **Přidat vlastnost** s tlačítkem **Přidat** pro další.
- Vpravo: **Podrobnosti**.
- Dole **Zrušit** a **Uložit**.

V testu byla pole **Základní zařízení** a **OS** při otevření okna prázdná a **Procesor** ukazoval `x86_64`, ačkoli Mac má procesor arm64 a nainstalovaný obraz systému je pro arm64. Jediný nainstalovaný obraz byl `arm64-v8a`; neověřil jsem, zda ho okno nabízí. Formulář jsem nevyplnil, nestiskl **Uložit** ani nespustil emulátor.

## Co vyzkoušeno nebylo {#what-was-not-tried}

- Vytváření, úprava, spouštění, zastavování a odstraňování virtuálního zařízení.
- Správce zařízení ve Windows a Linuxu a Správce sady Android SDK v jiném systému než macOS.
- Spuštění programu v emulátoru nebo na telefonu.
