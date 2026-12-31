# .resx fájlok fordítása

A „Fordítások” lap egy alkalmazás fordításait szerkeszti. Megnyit egy kultúrafájlt, például a `Text.fr.resx` fájlt, amely az eredeti szövegeket tartalmazó `Text.resx` fájl mellett van. Válassza a fájl **Fordítások** lapját. A gettext `.po` fájlokat is szerkeszti.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Ha az IDE-ben szeretné követni a lépéseket, használjon útmutatót: [Program fordítása más nyelvre](walkthroughs/translate-a-program.md).
<!-- /walkthroughs -->

## Mit mutat {#what-it-shows}

Minden sor egy szöveg az eredetivel, a fordításával és egy állapottal. A fordítás nélküli szöveg **Lefordítatlan**.

A „Fordítások” lap ellenőrzi is a fordításokat: a hibás helyőrzőket, például egy elveszett `{0}` jelet, egy szójegyzék szavait és az egymástól eltérő fordításokat. Ellenőrzési állapotot tart nyilván, előnézet után szöveget cserél, az eredeti mellett egy másik nyelvet mutat referenciaként, és a [Csevegés](chat.md) lapon kiválasztott ügynökkel lefordíthatja a hiányzó bejegyzéseket. A fordítás elküldi a szövegeket az adott ügynök szolgáltatásának. A gépi fordításokat a kiadás előtt olvassa el.

## Mit próbáltunk ki {#what-was-tried}

Apple-chipes macOS-en, a 6.0.0 egyik tesztverziójával, az IDE automatizálásán keresztül: egy francia fájlt, amelyben a két szövegből az egyik volt lefordítva, ilyenként számolta, az elveszett `{0}` jelet jelezte, és a „Fordítások” lap megtervezte a hiányzó szöveg fordítását. A fordítást nem futtattam le. A szójegyzék, az ellenőrzés, a csere és a referencia funkciót nem próbáltuk ki, ahogy a Windowst és a Linuxot sem.
