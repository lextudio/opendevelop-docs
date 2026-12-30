<!-- Vygenerováno z OpenDevelopu skriptem scripts/generate-walkthroughs.mjs. Neupravujte: změňte text v IDE. -->

# Vaše první mobilní aplikace

Nastavte nástroje pro Android nebo iOS a potom aplikaci sestavte, spusťte a laďte.

Toto je průvodce **Vaše první mobilní aplikace** z IDE. Tam **Nápověda > Průvodci** zobrazí stejné kroky a označí, co jste už udělali. Ve webové verzi není.

## 1. Nainstalujte úlohu .NET {#workload}

Otevřete panel „Terminál“ a pro Android spusťte tento řádek:

```bash
dotnet workload install android
```

Pro iOS potřebujete Mac a tento řádek:

```bash
dotnet workload install ios
```

Pokud příkaz vyžaduje oprávnění správce, na macOS a Linuxu před něj napište sudo, na Windows ho spusťte jako správce.

## 2. Nainstalujte nástroje platformy {#tools}

Android: nainstalujte JDK 17. Potom vyberte Nástroje > Správce sady Android SDK, zaškrtněte nejnovější platformu a na kartě Tools také Platform-Tools, Build-Tools a Emulator a stiskněte „Použít změny“.

iOS: nainstalujte Xcode z App Storu a jednou ho otevřete.

## 3. Připravte zařízení {#device}

Otevřete Správce zařízení, vytvořte emulátor Androidu nebo simulátor iOS a spusťte ho. První spuštění trvá několik minut.

Tlačítko v IDE: **Správce zařízení**

## 4. Vytvořte aplikaci {#create}

Vyberte Soubor > Nový > Řešení a potom „Android Application“ nebo „iOS Application“. Zadejte název a vytvořte řešení.

## 5. Vyberte, kde poběží {#target}

Seznam vedle tlačítka Spustit na panelu nástrojů obsahuje zařízení, emulátory a simulátory. „Automaticky“ vezme některé, které je připravené.

## 6. Spusťte aplikaci {#run}

Stiskněte F5. OpenDevelop aplikaci sestaví, nainstaluje do zařízení a spustí. Poprvé to trvá několik minut; panel „Výstup“ ukazuje, jak daleko je.

## 7. Zastavte se na zarážce {#breakpoint}

Nastavte zarážku v MainActivity.cs v metodě OnCreate, pro iOS v AppDelegate.cs v metodě FinishedLaunching. Znovu stiskněte F5. Ladicí program funguje stejně jako u programu v tomto počítači.

## 8. Změňte aplikaci {#change}

Vyhledejte v projektu "Hello, Android!" nebo "Hello, iOS!", napište vlastní text a stiskněte F5.

## 9. Spusťte ji na vlastním telefonu {#phone}

Android: ve vývojářských možnostech telefonu zapněte ladění přes USB a telefon připojte.

iOS: spárujte iPhone nebo iPad s Macem. Projekt navíc potřebuje podpisovou identitu a zřizovací profil.

Telefon se potom objeví v seznamu vedle tlačítka Spustit.

[Více o zařízeních iOS](../../../manual/ios-apps.md)

## Další informace {#read-more}

- [Android apps: build and run in the emulator](../../../manual/android-apps.md)
- [Android SDK and emulators](../../../manual/android.md)
