<!-- Az OpenDevelopból készítette a scripts/generate-walkthroughs.mjs. Ne szerkessze: a szöveget az IDE-ben módosítsa. -->

# OpenAvalon-alkalmazás közzététele

Készítsen programjából olyan csomagot, amelyet mások telepíthetnek.

Ez az IDE **OpenAvalon-alkalmazás közzététele** című útmutatója. Az IDE-ben a **Súgó > Útmutatók** ugyanezeket a lépéseket mutatja, és megjelöli, amit már elvégzett. A webes verzióban nem érhető el.

## 1. Nyissa meg vagy hozza létre a programot {#create}

Nyissa meg OpenAvalon-projektjét, vagy válassza a Fájl > Új > Megoldás parancsot, majd az „OpenAvalon WPF Application” sablont.

## 2. Ellenőrizze, hogy működik-e {#run}

Nyomja le az F5 billentyűt, és próbálja ki a programot. Ezután zárja be.

## 3. Indítsa el a varázslót {#wizard}

Jelölje ki a projektet a „Projektek” panelen, és nyomja meg ezt a gombot, vagy kattintson a projektre a jobb gombbal, és válassza a „Közzététel” parancsot. Válassza ki, mit kapnak mások: .msix csomag Windowson, .app vagy .dmg macOS-en, .deb csomag Linuxon és macOS-en készül.

Gomb az IDE-ben: **Közzététel**

## 4. Írja le az alkalmazást {#about}

Adja meg a nevet, az alkalmazásazonosítót és a verziót. Az azonosító minden verzióban ugyanaz marad, például com.example.myapp. Ezek az értékek a projektfájlba kerülnek. Linux-csomaghoz a karbantartót is adja meg.

## 5. Döntsön az aláírásról {#sign}

Az aláírt csomag figyelmeztetés nélkül telepíthető. Ehhez Windowshoz tanúsítványra, macOS-hez Apple Developer ID-re van szükség. Amíg a varázslót próbálgatja, az aláírást elhagyhatja.

## 6. Szerezze meg a csomagot {#result}

Az utolsó oldal elkészíti a csomagot. A „Megjelenítés mappában” a fájlhoz vezet. Az oldal a parancsot is mutatja, amelyet saját parancsfájljaiban is használhat.

## 7. Próbálja ki egy másik számítógépen {#try}

Telepítse a csomagot olyan számítógépre, amelyen nincs .NET SDK. Mielőtt újra közzéteszi, növelje a verziószámot.

## További információ {#read-more}

- [Publish a program](../../../manual/publishing.md)
