# Sok fájl együttes fordítása

A fordítási projekt az összes szöveget tartalmazó fájlt egy munkaterületre gyűjti. Egy listában látja egy nyelv minden szövegét azzal a fájllal, amelyben van, és mindenütt ugyanazokat a szakkifejezéseket használják. Magát az OpenDevelopot is így fordítják. Egyetlen fájl szerkesztéséhez lásd: [.resx fájlok fordítása](translator.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Ha az IDE-ben szeretné követni a lépéseket, használjon útmutatót: [Program fordítása más nyelvre](walkthroughs/translate-a-program.md).
<!-- /walkthroughs -->

## Az OpenDevelop fordítása {#translate-opendevelop}

1. Szerezze be a forráskódot: klónozza a `https://github.com/lextudio/OpenDevelop` tárházat.
2. Válassza a **Fájl > Megnyitás > Projekt/megoldás** parancsot, és nyissa meg benne a `translations/OpenDevelop.transproj` fájlt. Az OpenDevelopot nem kell összeállítania.
3. Egy fül felsorolja a nyelveket és a fájlokat, és hogy melyik meddig jutott. Ha nem nyílik meg magától, kattintson a jobb gombbal a projektre a **Projektek** panelen, és válassza a **Fordítás** parancsot.
4. Válassza a **Megnyitás** gombot a nyelve mellett.
5. Ellenőrizze a nevét a lista fölött, a személyt ábrázoló képpel ellátott mezőben. Bejelentkezve a GitHub-fiókjából, egyébként a Git-beállításaiból származik, és beírhat másikat. A lefordított vagy ellenőrzött szövegekkel együtt a fordítási fájlokba kerül, így mindenki elolvashatja.
6. Jelöljön ki egy szöveget, és olvassa el az eredetit és a fordítást a lista alatti két nagy mezőben. Javítsa ki a fordítást, ha hibás. Ezután nyomja le a Ctrl+Enter billentyűkombinációt, vagy válassza az **Ellenőrizve, tovább** gombot: ez ellenőrzöttként jelöli meg a szöveget, és a következőre lép. Ha egy szöveget másnak szeretne hagyni, nyomja le a Ctrl+Shift+Enter billentyűkombinációt, vagy válassza a **Kihagyás** gombot.
7. Mentsen a **Fájl > Összes mentése** paranccsal. Ez megírja a nyelve fordítási fájlját, például a `translations/xliff/fr.xlf` fájlt.
8. Commitolja ezt a fájlt Gittel, a `translations/OpenDevelop.tbx` fájlt is, ha módosította a szakkifejezéseket, és nyisson pull requestet.

Az OpenDevelop által olvasott fájlok az összeállításkor a fordítási fájlokból készülnek, ezért nincs más tennivaló. Az angol szövegek a `StringResources.resx` fájlban és a kiegészítők `string-resources.json` fájljaiban vannak.

Egy nyelvet nem kell befejeznie. Néhány ellenőrzött szöveget tartalmazó pull request is segít. Amikor újra megnyitja a projektet, a „Fordítások” lap azt a nyelvet, azokat a szűrőket és azt a szöveget mutatja, ahol abbahagyta.

### Ha nem használ Gitet {#if-you-do-not-use-git}

*Még nincs kipróbálva: a projekt megnyitása az IDE-ben kibontott ZIP-fájlból. Az így történő összeállítás működött.*

A Git és a pull request az általunk javasolt mód: pontosan látjuk, mit módosított, és a neve bekerül az előzményekbe. Ha nem használ Gitet, a fájlt is elküldheti:

1. Az 1. lépés helyett töltse le a [forráskódot ZIP-fájlként](https://github.com/lextudio/OpenDevelop/archive/refs/heads/master.zip), és bontsa ki.
2. Végezze el a 2–7. lépést.
3. Tegye a nyelve fordítási fájlját egy ZIP-fájlba. A GitHub a `.xlf` fájlokat így nem fogadja el.
4. Csatolja a ZIP-fájlt egy megjegyzéshez a [nyelve issue-jában](https://github.com/lextudio/OpenDevelop/issues?q=is%3Aissue+label%3Afeature%3Alocalization+%22Translation+feedback%22), és írja meg, melyik napon töltötte le a forráskódot. A módosításait mi adjuk hozzá.

Küldje el a fájlt hamar a forráskód letöltése után. Minél tovább vár, annál több szöveg változik közben.

## Min érdemes dolgozni {#find-what-to-work-on}

- A **Kezdje itt** csak azokat a szövegeket mutatja, amelyeket a felhasználók a leggyakrabban látnak, például a főmenüt és a Kezdőlapot. Jó első körnek.
- Az **Ellenőrzöttek elrejtése** kihagyja, ami kész. A többi szűrővel együtt működik.
- Az első mező csak a szövegek egy részét mutatja, például a fordítás nélkülieket vagy a problémásakat.
- Az első mező **Nincs ellenőrizve** beállítása azokat a fordításokat mutatja, amelyeket még senki sem ellenőrzött.
- A második mező csak egy fájl szövegeit mutatja.
- A **Referencianyelv** egy másik nyelvet mutat az eredeti mellett.

## Ellenőrizze, hogy illik-e a fordítás {#see-whether-a-translation-fits}

Egy rövid szöveg gyakran többféleképpen fordítható. A lista alatt láthatja, mi segít a döntésben:

- A **Hol jelenik meg** a szöveg helyeit nevezi meg a programban, legfeljebb hármat.
- Egy menü szövege a menüjében látható, a körülötte lévő elemek fordításaival. A menüben egynél többször szereplő hozzáférési billentyű meg van jelölve. Egy elemre kattintva a szövegéhez ugorhat.
- Egy diagram a kapcsolódó szövegeket mutatja: azokat, amelyeknek azonos vagy hasonló az eredetije, ugyanazt a szakkifejezést használják, vagy ugyanarról a területről származnak. Mutasson egy kártyára, hogy lássa a kapcsolatot, és kattintson rá az odaugráshoz. Az eszköztár nyila visszalép. A **Megjelenítés diagramként** gomb vált a diagram és a lista között.

Az a rész, amelynek nincs mit mutatnia egy szöveghez, el van rejtve. Az eszköztár **A kijelölt bejegyzés részletei** gombja az egészet elrejti, majd újra megjeleníti.

Egyes szövegekben hozzáférési billentyű (például `&Open`) vagy helyőrző (például `{0}`) van. Tartsa az egeret az eredeti vagy a fordítás mezőjén, hogy elolvassa, mi a teendő.

## Ki fordított le egy szöveget, és ki ellenőrizte {#see-who-translated-a-text-and-who-checked-it}

Az **Állapot** oszlop mutatja, meddig jutott az egyes szövegek feldolgozása, és így azt is, mi a teendő:

| Állapot | Teendő |
|---|---|
| **Lefordítatlan** | Írja meg a fordítást. |
| **Bizonytalan** | Hasonlítsa össze a fordítást az eredetivel, és javítsa ki, például mert az eredeti szöveg megváltozott. |
| **Ellenőrzésre vár** | Olvassa el a fordítást, és szükség esetén javítsa ki. |
| **Részben ellenőrizve** | Ugyanaz. A szöveg olyan pull requesttel érkezett, amelynek csak egy részét ellenőrizte ember. |
| **Ellenőrizve** | Semmi. Ha módosítja a fordítást, újra ellenőrizni kell. |

Az első négy mindegyike után nyomja le a Ctrl+Enter billentyűkombinációt. Kattintson az **Állapot** fejlécre a lista rendezéséhez, a munkát igénylő szövegekkel elöl.

Tartsa az egeret egy állapoton, hogy ezeket a lépéseket kis diagramként lássa. A diagram jelöli az aktuális lépést, megnevezi, ki fordította és ki ellenőrizte a szöveget, amennyiben ez ismert, és azt, mi a következő teendő.

Az eszköztár **Minden oszlop megjelenítése** gombja külön oszlopokban mutatja, mit rögzít a fordítási fájl. Közülük kettő megmondja, mennyire bízhat egy fordításban:

| Oszlop | Mit mond |
|---|---|
| **Eredet** | Ki készítette a fordítást: egy személy neve vagy egy MI-eszköz neve. Az **Ismeretlen** azt jelenti, hogy semmi sem mutatja, ki készítette. Az ismeretlen modellű MI-eszközt ilyenként nevezi meg. |
| **Ellenőrzés** | Ellenőrizte-e ember: **Nincs ellenőrizve**, **Részben ellenőrizve** vagy **Ellenőrizve**, az ellenőr nevével. |

Az MI által készített fordítást mindig ilyenként nevezi meg. Rendszerint **Ellenőrzésre vár** állapotban marad, amíg egy ember el nem olvassa és meg nem jelöli.

A kivétel: egyes szövegek ellenőr neve nélkül **Ellenőrizve** állapotúak. Ezek megegyeznek ugyanannak a beállításnak, parancsnak vagy tulajdonságnak a Microsoft-féle fordításával, és a kijelölt szöveg megjegyzésében ott a hivatkozás rá.

Ha az eredeti szöveg megváltozik, a fordítását újra ellenőrizni kell.

## Munka a fordítási fájlokkal {#work-with-the-translation-files}

A fordítók nyelvenként egy fájlon dolgoznak, például a projekt mappájának `xliff/fr.xlf` fájlján. Ebben a program összes fájljának szövege benne van, és az is, amit azok a fájlok nem tudnak tárolni: az eredet, az ellenőrzés és a megjegyzések. A program nem ezt olvassa. A saját `.resx` és `string-resources.json` fájljait olvassa, amelyek a fordítási fájlból íródnak.

Az OpenDevelop saját projektjében az összeállítás írja meg őket, és csak a fordítási fájlok vannak a tárházban. Ha angol szöveget ad az OpenDevelophoz, kattintson a jobb gombbal a projektre a **Projektek** panelen, válassza a **Fordítási fájlok frissítése** parancsot, és a módosított `.xlf` fájlokat commitolja vele együtt.

A fordítási fájlok XLIFF 2.1 formátumúak, amely szabványos formátum, ezért XLIFF 2.1-et olvasó fordítóeszközzel is szerkeszthetők. Az így módosított szöveg eredete **Ismeretlen**, és **Nincs ellenőrizve** állapotúnak számít, amíg valaki meg nem jelöli a „Fordítások” lapon.

## Használja ugyanazokat a szakkifejezéseket {#use-the-same-terms}

A szakkifejezések jobbra vannak. Mindegyiknek van egy előnyben részesített fordítása, és lehetnek más engedélyezett alakjai, a szó alakjai és nem használható fordításai.

- Jelöljön ki egy szöveget, hogy lássa a benne lévő szakkifejezéseket.
- Jelöljön ki egy szakkifejezést, és válassza a szűrőgombot, hogy lássa az összes szöveget, amely használja. A lista azt is megmondja, hány nem követi közülük a szakkifejezést.
- Ha módosítja egy szakkifejezés előnyben részesített fordítását, a „Fordítások” lap felsorolja azokat a szövegeket, amelyek a régit tartalmazzák, mellettük az új szöveggel. Vegye ki a jelölést azoknál, amelyeket meg szeretne hagyni, és válassza a **Kijelöltek cseréje** gombot.
- Ragozó nyelvnél, például orosznál vagy finnnél, a szó soha nem változó részét adja meg szóalakként.

A szakkifejezések TBX-fájlban vannak, amely szabványos formátum, és más fordítóeszközök is olvassák. Az importálás gomb átveszi egy másik TBX-fájl azon szakkifejezéseit, amelyeket a szövegei használnak.

## Projekt készítése saját alkalmazáshoz {#make-a-project-for-your-own-app}

Válassza a **Fájl > Új > Megoldás** parancsot, majd a **Translation Project** sablont. A `.transproj` fájl megnevezi a fordítandó fájlokat:

```xml
<ItemGroup>
  <TranslationSource Include="**/*.resx" Exclude="**/bin/**;**/obj/**" />
</ItemGroup>
```

Az eredeti szövegeket tartalmazó fájlokat nevezi meg. A fordításokat, például a `Text.resx` fájlhoz tartozó `Text.fr.resx` fájlt, a nevük alapján találja meg, a hiányzó fájl pedig az első fordításával jön létre. A `<Languages>` sorolja fel a nyelveket, például `de;fr`. Ha üres, a projekt nyelvei a fájljainak nyelvei.

Az `<XliffFolder>` a fordítási fájlok mappáját nevezi meg. Az új projektben megvan. Régebbi projektben adja hozzá ezt a sort egy `<PropertyGroup>` elemhez:

```xml
<XliffFolder>xliff</XliffFolder>
```

Enélkül a projektnek nincsenek fordítási fájljai, és a „Fordítások” lap nem mutatja, ki fordította és ki ellenőrizte a szöveget.

### A kétféle fájl legyen azonos {#keep-both-kinds-of-files-the-same}

A sablonból készült projektben a fordítási fájlokat és a program fájljait is tegye a tárházba. Egy nyelv mentése a „Fordítások” lapon mindkettőt megírja. Kézzel ehhez kattintson a jobb gombbal a projektre a **Projektek** panelen:

- A **Fordítási fájlok frissítése** átveszi a program fájljaiban hozzáadott, módosított vagy eltávolított szövegeket, például új commitok lehúzása után.
- A **Programfájlok írása** a fordítási fájlokból írja meg a program fájljait, például miután egy `.xlf` fájlt másik eszközzel szerkesztett.

Ha egy fordítás mindkét helyen módosult, a program fájljában lévő szöveg marad meg, és újra ellenőrizni kell. A másik a szöveg megjegyzésébe kerül.

### Csak a fordítási fájlok megtartása {#keep-only-the-translation-files}

A [LeXtudio.Translation.Sdk](https://www.nuget.org/packages/LeXtudio.Translation.Sdk) csomaggal a többi nyelv `.resx` fájljait az összeállítás készíti el, mint az OpenDevelop saját projektjében. Ekkor csak a `.xlf` fájlok vannak a tárházban. A csomag előzetes verzió. A **Translation Project** sablon nem használja, ezért a projektet kézzel módosítsa:

1. Ha a programnak már vannak fordításai, először válassza a **Fordítási fájlok frissítése** parancsot, hogy a `.xlf` fájlok mindegyiket tartalmazzák. Commitolja a `.xlf` fájlokat, majd törölje a többi nyelv régi fájljait, például a `Texts.fr.resx` fájlt. Ha megmaradnak, a program összeállítása MSB3577 hibával leáll, mert minden nyelv kétszer szerepel.
2. Nevezze meg az SDK-t és a verzióját a `.transproj` fájl első sorában, és sorolja fel a nyelveket. Ez a példa a program `App` mappája melletti `translations` mappában van:

   ```xml
   <Project Sdk="LeXtudio.Translation.Sdk/0.1.0-preview.12.1">
     <PropertyGroup>
       <Languages>de;fr</Languages>
       <TranslationRoot>..</TranslationRoot>
     </PropertyGroup>
     <ItemGroup>
       <TranslationSource Include="../App/Resources/*.resx" />
     </ItemGroup>
   </Project>
   ```

   A `<TranslationRoot>` olyan mappa, amely alatt az eredeti szövegeket tartalmazó összes fájl van.
3. Adja hozzá ezt a célt a program projektfájljához. A `Link` mappája az, amelyben az eredeti `.resx` fájl van:

   ```xml
   <Target Name="AddTranslations" BeforeTargets="AssignTargetPaths">
     <MSBuild Projects="../translations/App.transproj" RemoveProperties="TargetFramework;RuntimeIdentifier;OutputPath">
       <Output TaskParameter="TargetOutputs" ItemName="Translation" />
     </MSBuild>
     <ItemGroup>
       <EmbeddedResource Include="@(Translation)" Link="Resources\%(Filename)%(Extension)" />
     </ItemGroup>
   </Target>
   ```

4. Állítsa össze a programot, és ellenőrizze, hogy megjelennek-e a fordítások. Az összeállítás a többi nyelv fájljait a fordítási projekt mappájának `obj/culture` mappájába írja.

Az OpenDevelop tartalmazza az SDK-t. A `dotnet build` a nuget.org-ról veszi, és .NET 10 vagy újabb szükséges hozzá.

### Egy másik projekt szakkifejezéseinek használata {#use-the-terms-of-another-project}

Egy bővítménynek ugyanazokat a szavakat kell használnia, mint az általa bővített programnak. Az SDK-val a fordítási projektje hivatkozhat a program fordítási projektjére:

```xml
<ItemGroup>
  <ProjectReference Include="../../App/translations/App.transproj" />
</ItemGroup>
```

- A másik projekt szakkifejezései itt is érvényesek. Módosítani csak ott lehet őket.
- Egy szakkifejezés csak egy projekthez tartozik. Ha egy szó mindkét listában szerepel, az összeállítás LXTR005 hibával leáll, amely megnevezi. Távolítsa el a saját listájából.
- `<Languages>` nélkül a projekt nyelvei a másik projekt nyelvei.
- A másik projekt szövegei ott maradnak. Itt sem nem készülnek el, sem nem számítanak bele az összesítésbe.

Ehhez az SDK 0.1.0-preview.12.1 vagy újabb verziója szükséges.
