# Az első OpenAvalon-program {#your-first-librewpf-program}

<a id="第一个-librewpf-程序"></a><a id="你的第一個-librewpf-程式"></a>

Ez a lap létrehoz és futtat egy kis ablakot. A lépések Windowson, macOS-en és Linuxon ugyanazok.

OpenDevelop 6.0.0 vagy újabb és .NET 10 SDK vagy újabb szükséges; lásd: [Az OpenDevelop telepítése](../manual/installation.md). A csomagok a nuget.org-ról származnak, így nincs más beállítandó. Az [OpenAvalon](openavalon.md) lap elmondja, mi a keretrendszer.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Ha az IDE-ben szeretné követni a lépéseket, használjon útmutatót: [Az első WPF-program](../manual/walkthroughs/first-wpf-program.md), [Adatok megjelenítése WPF-ablakban](../manual/walkthroughs/wpf-data-and-styles.md).
<!-- /walkthroughs -->

## A projekt létrehozása {#create-the-project}

1. Válassza a **Fájl > Új > Megoldás** parancsot.
2. Írja be az `openavalon` szót a keresőmezőbe, és jelölje ki az OpenAvalon C#-os **WPF-alkalmazás** sablonját.
3. Írja be a `HelloWpf` projektnevet, és válasszon helyet.
4. Állítsa a **Framework** beállítást a meglévő .NET-verzióra.
5. Válassza a **Létrehozás** gombot.

## Microsoft WPF-projekt használata helyette {#switch-to-librewpf}

A másik **WPF-alkalmazás** sablon a Microsoft WPF-hez készít projektet, amely csak Windowson fut. Ezt egy sor változtatja meg: kattintson a jobb gombbal a projektre a **Projektek** panelen, válassza a **Projektfájl szerkesztése** parancsot, és az első sort, a `<Project Sdk="Microsoft.NET.Sdk">` sort, módosítsa erre:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

A perjel utáni szám a verzió. Az újabbakat a [nuget.org](https://www.nuget.org/packages/OpenAvalon.Sdk) sorolja fel. Erről bővebben a [Program áttelepítése](migrating.md) lapon olvashat.

## Szöveg hozzáadása {#add-some-text}

Nyissa meg a `MainWindow.xaml` fájlt, és cserélje le az utolsó sorait a `Title` résztől ezekre:

```xml
        Title="MainWindow" Height="200" Width="360">
    <Grid>
        <TextBlock Text="Hello from OpenAvalon" FontSize="24"
                   HorizontalAlignment="Center" VerticalAlignment="Center" />
    </Grid>
</Window>
```

## Összeállítás és futtatás {#build-and-run}

1. Válassza az **Összeállítás > Megoldás összeállítása** parancsot. Az első összeállítás letölti a csomagokat, ami néhány percig tarthat.
2. Válassza a `MainWindow.xaml` **Tervezés** lapját. Az ablakot mutatja a szövegével:

   ![A tervező nézet a szöveget tartalmazó ablakot mutatja](../../ui-framework/images/first-program.png)

3. Válassza a **Hibakeresés > Futtatás hibakereső nélkül** parancsot. Megnyílik az ablak.

Az első összeállításig a szerkesztő hibaként jelölheti a WPF-típusokat és más neveket. Az összeállítás letölti a csomagokat, és létrehozza a hiányzó kódot, ezután a jelölések eltűnnek.

## Következő lépések {#next-steps}

- [Telepítsen át egy meglévő programot](migrating.md).
- A [Kód szerkesztése](../manual/editor.md) és a [Hibakeresés](../manual/debugging.md) ugyanúgy működik, mint bármely más projektnél.

Ebből a sablonból készült projektet próbáltam ki a 6.0.0 egyik tesztverziójában, Apple-chipes macOS-en, .NET 11-gyel, az IDE automatizálásán keresztül: megnyílt a tervezőben és elindult. A projektet parancssorban hoztam létre, nem a párbeszédablakban. Az OpenAvalon 12.0.0-preview.242 verzióval csak összeállítottam macOS-en. Windowson a 12.0.0-preview.225 verzióval egy új projekt összeállt és elindult. A Linuxot nem próbáltam ki.
