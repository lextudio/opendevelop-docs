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
<PackageReference Include="Newtonsoft.Json" Version="13.0.4" />
```

A csomag a következő összeállításkor lesz visszaállítva. A **Projekt > Csomagok visszaállítása** a projekt által hivatkozott csomagokat összeállítás nélkül tölti le. Addig a **Telepített** lap a csomagnál a „Not restored yet” (még nincs visszaállítva) szöveget mutatja.

A **Csomagok visszaállítása** az **Eszközök > Beállítások > Általános > .NET SDK** lapon kiválasztott SDK-t használja. [Korlátozott módban](workspace-trust.md) nem fut. Mindkettőt macOS-en próbáltam ki.

## Csomag eltávolítása vagy frissítése {#remove-or-update-a-package}

A **Telepített** lap a projekt csomagjait sorolja fel. Nyomja meg egy sorban az **Eltávolítás** gombot a csomag kivételéhez; a sora törlődik a projektfájlból. A **Frissítések** lap azokat a csomagokat sorolja fel, amelyeknek van újabb verziója. A tesztben üres volt, ezért a frissítést nem próbáltuk ki.

Az ablaknak további lapjai is vannak: **Legutóbbiak**, **Függőségek**, **Egységesítés** és **Központi csomagok**. Ezeket nem próbáltuk ki.

## Csomagforrások {#package-sources}

A keresőmező fölötti legördülő lista választja ki, hol keres. A lista az **Eszközök > Beállítások > Csomagkezelés > Csomagforrások** lapon lévő. Jelölje be az **Előzetes kiadások belefoglalása** beállítást az előzetes verziók megjelenítéséhez; ezt nem próbáltuk ki.

## Az aláírások ellenőrzése {#signatures}

A NuGet telepítés előtt ellenőrzi a csomag aláírását. Ha ez az ellenőrzés a számítógépén meghiúsul, noha a csomag rendben van, macOS-en és Linuxon kikapcsolhatja: jelölje be a **Ne ellenőrizze a NuGet-csomagok aláírását** beállítást az **Eszközök > Beállítások > Csomagkezelés > Általános** lapon. Ellenőrzés nélkül senki sem veszi észre a hamisított vagy módosított csomagot, ezért hagyja bekapcsolva, hacsak nincs szüksége a kikapcsolására. Windowson a NuGet mindig ellenőriz. Ezt a beállítást nem próbáltam ki.

## A Csomagkezelő konzol {#the-package-manager-console}

A **Nézet > Csomagkezelő konzol** a **Terminál** panelen egy „Package Manager Console” nevű fület nyit a projekt nevével. Megnyílt, és üres parancssort mutatott. Azt, hogy mit fogad el, nem próbáltuk ki.
