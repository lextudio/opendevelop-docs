# NuGet-csomagok

A NuGet-csomag egy projekthez hozzáadható kódtár. Az OpenDevelop a **Csomagok kezelése** ablakban ad hozzá, frissít és távolít el csomagokat, és az eredményt a projektfájlba írja.

Ezeket a lépéseket macOS-en, egy Windows Forms-projekttel és a nuget.org csomagforrással próbáltuk ki.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Ha az IDE-ben szeretné követni a lépéseket, használjon útmutatót: [Használjon NuGet-csomagot](walkthroughs/use-a-package.md).
<!-- /walkthroughs -->

## Csomag hozzáadása {#add-a-package}

1. Jelölje ki a projektet a **Projektek** panelen.
2. Válassza a **Projekt > Csomagok kezelése** parancsot. Az ablak az **Elérhető** lappal és a népszerű csomagok listájával nyílik meg.
3. Írjon be egy nevet a keresőmezőbe, és nyomja le az Enter billentyűt, vagy válasszon csomagot a listából. A jobb oldali ablaktábla a kijelölt csomag adatait mutatja, például a szerzőt, a verziót, a licencet és a függőségeket.
4. Nyomja meg a csomag sorában a **Hozzáadás** gombot.

![A Csomagok kezelése ablak az Elérhető lappal](../../manual/images/manage-packages.png)

Az OpenDevelop sort ad a projektfájlhoz, például:

```xml
<PackageReference Include="Serilog" Version="4.4.2" />
```

A csomag a következő összeállításkor lesz visszaállítva. A **Projekt > Csomagok visszaállítása** a projekt által hivatkozott csomagokat összeállítás nélkül tölti le. Addig a **Telepített** lap a csomagnál a „Not restored yet” (még nincs visszaállítva) szöveget mutatja.

A **Csomagok visszaállítása** az **Eszközök > Beállítások > Általános > .NET SDK** lapon kiválasztott SDK-t használja. [Korlátozott módban](workspace-trust.md) nem fut. Mindkettőt macOS-en próbáltam ki.

## Csomag eltávolítása vagy frissítése {#remove-or-update-a-package}

A **Telepített** lap a projekt csomagjait sorolja fel. Nyomja meg egy sorban az **Eltávolítás** gombot a csomag kivételéhez; a sora törlődik a projektfájlból. A **Frissítések** lap azokat a csomagokat sorolja fel, amelyeknek van újabb verziója. A tesztben üres volt, ezért a frissítést nem próbáltuk ki.

Az ablaknak további lapjai is vannak: **Legutóbbiak**, **Függőségek**, **Egységesítés** és **Központi csomagok**. Ezeket nem próbáltuk ki.

## A teljes megoldás csomagjai {#solution-packages}

A 6.0.1-es verziótól a **Csomagok kezelése** az összes projekten egyszerre is működik. Jelölje ki a megoldást a **Projektek** panelen, kattintson rá a jobb gombbal, és válassza a **Csomagok kezelése...** parancsot. Az SDK-stílusú projekteken működik. Az egyetlen projektet tartalmazó megoldás az adott projektnek számít.

- A **Telepített** lapon minden csomaghoz egy sor tartozik, a valamelyik projekt által használt legmagasabb verzióval. A részletek felsorolják a projekteket és a verzióikat.
- A **Frissítések** lap felsorol egy csomagot, amint akár egy projekt is le van maradva. Az **Összes frissítése** minden lemaradt projektet frissít.
- Egy sorban a **Kezelés** felsorolja a projekteket, mindegyiket jelölőnégyzettel. A **Telepített** és az **Elérhető** lapon a pipa azt jelenti, hogy a projektben megvan a csomag: jelölje be a csomag telepítéséhez, törölje a jelölést az eltávolításához. Az a projekt, amelyben a csomag már megvan, megtartja a verzióját. A verzió módosításához használja a **Frissítések** vagy az **Egységesítés** lapot. A **Frissítések** lapon csak a régebbi verziót használó projekteket jelölheti be.

Ha a megoldás a `Directory.Packages.props` fájlban tartja a verziókat, a frissítés a közös verziót módosítja. Ez ekkor azokra a projektekre is érvényes, amelyeket nem jelölt be, és ezek a következő összeállításkor lesznek visszaállítva. A `VersionOverride` beállítást használó projekt csak a saját verzióját módosítja. Ezek a verziók a csomagkezelőben, a **Projektek** panelen és a **Tulajdonságok** panelen is megjelennek.

Az a projekt, amelyben egy csomaghoz több `PackageReference` bejegyzés tartozik, például célkeretrendszerenként egy, nem frissül. Az üzenet a projektfájl szerkesztésére szólít fel. A `packages.config` itt nem támogatott.

## Amíg egy művelet fut {#package-operations}

A 6.0.1-es verziótól az ablak alján lévő sor jelzi, mi történik, fölötte pedig egy folyamatjelző látható. Megnevez minden módosítást és annak sorszámát, például: **Serilog frissítése 4.4.2 verzióra itt: Lib (2 / 4)**. Először az összes projekt módosul, majd együtt lesznek visszaállítva. A visszaállítás alatt a sor az eltelt időt és a kimenet utolsó sorát mutatja.

A leállításhoz nyomja meg a sor melletti **Mégse** gombot vagy az Escape billentyűt. Ami addigra vissza lett állítva, megmarad, a többi visszaáll. Az ablak bezárása nem szakítja meg a műveletet.

Ha egy projektet nem lehet visszaállítani, a fájlja visszakerül a korábbi állapotába, mint a Visual Studióban. A többi projekt módosítva marad. A `Directory.Packages.props` fájlban a sikertelen projekt által használt verziók minden projektre visszaállnak. Az OpenDevelop nem ír felül olyan fájlt, amelyben egyéb módosítások vannak, és ezt az üzenet jelzi.

## Csomagforrások {#package-sources}

A keresőmező fölötti legördülő lista választja ki, hol keres. A lista az **Eszközök > Beállítások > Csomagkezelés > Csomagforrások** lapon lévő. Jelölje be az **Előzetes kiadások belefoglalása** beállítást az előzetes verziók megjelenítéséhez; ezt nem próbáltuk ki.

## Az aláírások ellenőrzése {#signatures}

A NuGet telepítés előtt ellenőrzi a csomag aláírását. Ha ez az ellenőrzés a számítógépén meghiúsul, noha a csomag rendben van, macOS-en és Linuxon kikapcsolhatja: jelölje be a **Ne ellenőrizze a NuGet-csomagok aláírását** beállítást az **Eszközök > Beállítások > Csomagkezelés > Általános** lapon. Ellenőrzés nélkül senki sem veszi észre a hamisított vagy módosított csomagot, ezért hagyja bekapcsolva, hacsak nincs szüksége a kikapcsolására. Windowson a NuGet mindig ellenőriz. Ezt a beállítást nem próbáltam ki.

## A Csomagkezelő konzol {#the-package-manager-console}

A **Nézet > Csomagkezelő konzol** a **Terminál** panelen egy „Package Manager Console” nevű fület nyit a projekt nevével. Megnyílt, és üres parancssort mutatott. Azt, hogy mit fogad el, nem próbáltuk ki.
