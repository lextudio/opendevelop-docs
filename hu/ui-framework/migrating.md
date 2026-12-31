# WPF- vagy Windows Forms-program áttelepítése

Sok programnál az [OpenAvalonra](openavalon.md) való áttelepítés egy sor a projektfájlban. Ez a lap az OpenDevelopban végzi el két kis mintával. A képek macOS-ről származnak.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Ha az IDE-ben szeretné követni a lépéseket, használjon útmutatót: [WPF- vagy Windows Forms-program futtatása minden rendszeren](../manual/walkthroughs/move-to-openavalon.md).
<!-- /walkthroughs -->

## Mielőtt elkezdi {#before-you-start}

- Használjon OpenDevelop 6.0.0-t vagy újabbat.
- Commitolja a munkáját, hogy visszatérhessen.
- A projektfájlnak SDK-stílusúnak kell lennie: az első sora megnevez egy `Sdk` értéket. Régi projektet előbb Windowson [alakítson át](../manual/projects.md#sdk-style).
- A projektnek .NET 10-et vagy .NET 11-et kell céloznia. Ha .NET Frameworköt vagy régebbi .NET-et céloz, előbb Windowson frissítse, és ellenőrizze, hogy továbbra is működik.
- Keresse meg azokat a részeket, amelyek az [Ami további munkát igényel](#what-needs-more-work) szakaszban szerepelnek.

## WPF {#wpf}

A minta a [TipCalculator](../../ui-framework/samples/TipCalculator), egy ablak szövegmezővel, csúszkával és adatkötéssel.

### 1. Nyissa meg a projektet {#1-open-the-project}

Válassza a **Fájl > Megnyitás > Projekt/megoldás** parancsot, és jelölje ki a `TipCalculator.csproj` fájlt. macOS-en és Linuxon a `MainWindow.xaml` tervező nézete azt írja, hogy nem tud Microsoft WPF-hez készült projektet megjeleníteni:

![A tervező nézet azt írja, hogy a projekt Microsoft WPF-et használ, amely csak Windowson fut](../../ui-framework/images/wpf-before.png)

Az **Összeállítás > Megoldás összeállítása** is meghiúsul ott. A **Hibalista** panel azt írja, hogy a Windowst célzó projekt nem állítható össze ezen az operációs rendszeren. Windowson mindkettő működik.

### 2. Cserélje le az SDK-t {#2-change-the-sdk}

Kattintson a jobb gombbal a projektre a **Projektek** panelen, és válassza a **Projektfájl szerkesztése** parancsot. Csak az első sort módosítsa:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

Mentse a fájlt. Az OpenDevelop újra betölti a projektet.

![A projektfájl az új első sorral, alatta a legutóbbi összeállítás hibáival](../../ui-framework/images/wpf-project-file.png)

A célkeretrendszer `net10.0-windows` marad, és a `UseWPF` is megmarad. A program ettől még minden rendszeren fut.

### 3. Állítsa össze, és nézze meg az ablakot {#3-build-and-look-at-the-window}

Válassza az **Összeállítás > Megoldás összeállítása** parancsot. Az első összeállítás letölti az OpenAvalont. A `MainWindow.xaml` tervező nézete ezután megmutatja az ablakot, az alatta lévő sor pedig az OpenAvalont nevezi meg:

![A tervező nézet a borravaló-kalkulátor ablakát mutatja](../../ui-framework/images/wpf-after.png)

### 4. Futtassa {#4-run-it}

Válassza a **Hibakeresés > Futtatás hibakereső nélkül** parancsot. Az XAML- és a C#-fájlok továbbra is ugyanazok.

## Windows Forms {#windows-forms}

A minta a [Notes](../../ui-framework/samples/Notes), egy űrlap szövegmezővel, gombbal és listával. A lépések ugyanazok, és ugyanaz a sor:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

A `UseWindowsForms` és a célkeretrendszer változatlan marad.

Az összeállítás után a tervező nézet az űrlapot mutatja:

![A tervező nézet a jegyzetprogram űrlapját mutatja](../../ui-framework/images/winforms-after.png)

## Több projektet tartalmazó megoldások {#solutions-with-several-projects}

Írja meg a verziót egyszer, a megoldás mappájának `global.json` fájljában:

```json
{
  "msbuild-sdks": {
    "OpenAvalon.Sdk": "12.0.0-preview.242"
  }
}
```

A projektek ezután verzió nélkül használják az `Sdk="OpenAvalon.Sdk"` értéket. Ha már van `global.json` fájlja, vegye fel benne az `msbuild-sdks` részt. Módosítson minden WPF-et vagy Windows Formsot használó projektet. Az egyiket sem használó projektek változatlanok maradnak.

## Ha a szerkesztő továbbra is hibákat mutat {#if-the-editor-still-shows-errors}

Állítsa össze a megoldást. A szerkesztő hibaként jelölheti az új SDK típusait és más neveket, amíg egy összeállítás le nem tölti a csomagokat, és létre nem hozza a hiányzó kódot.

## Ami további munkát igényel {#what-needs-more-work}

A sikeresen összeállított program még nincs kész. Ezek a részek a Windowstól függnek, ezért nézze meg őket egyenként:

| A programja ezt használja | Mire számíthat |
|---|---|
| Windows-függvényeket `DllImport` segítségével, ablakleírókat (`HWND`) vagy COM-ot | macOS-en és Linuxon nem léteznek. Cserélje le őket, vagy csak Windowson hívja meg. |
| `D3DImage`, Direct3D vagy natív vezérlők egy ablakon belül | Nem hordozható. Tervezzen helyettesítést. |
| Nyomtatás WPF-programban | macOS-en és Linuxon CUPS-t használ. Tesztelje saját dokumentumaival. |
| Nyomtatás Windows Forms-programban | Csak Windowson működik. A 12.0.0-preview.225 verziótól a nyomtatási előnézet macOS-en és Linuxon is megnyílik, de a **Nyomtatás** gombja ott meghiúsul. |
| `NotifyIcon`, ikon az értesítési területen | A program fut macOS-en és Linuxon, de ott nem jelenik meg ikon. Ne ez legyen az egyetlen mód egy ablak megnyitására vagy bezárására. |
| `RenderTargetBitmap`, például ablak képként való mentéséhez | Egy kis programban macOS-en működött. A többi rendszeren tesztelje. |
| Képernyőolvasók és más kisegítő eszközök | Windowson és macOS-en részleges, Linuxon még semmi. |
| Más cégek kódtárai | Sok változtatás nélkül működik. Teszteljen mindegyiket, különösen ha maga hívja a Windowst. |
| Fájlútvonalak | Használja a `Path.Combine` metódust. A fájlnevek a legtöbb Linux-rendszeren megkülönböztetik a kis- és nagybetűket. |

Az [Amit az OpenAvalon nyújt](openavalon.md#what-openavalon-provides) szakasz az egyes részek állapotát adja meg.

Ezután tesztelje a programot minden támogatni kívánt rendszeren.

Ha valami a Microsoft verziójával működik, de itt nem, [nyisson issue-t](README.md#getting-help) egy azt bemutató kis programmal.

Mindkét mintát kipróbáltam a 6.0.0 egyik tesztverziójában, Apple-chipes macOS-en, az IDE automatizálásán keresztül: .NET 11-gyel összeálltak, megnyíltak a tervezőben és elindultak. .NET 10-zel összeálltak és elindultak. Ez a 12.0.0-preview.220 verzióval volt. A 12.0.0-preview.242 verzióval csak összeállítottam őket. A Windowst és a Linuxot nem próbáltam ki.
