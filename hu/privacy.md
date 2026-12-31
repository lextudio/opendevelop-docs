# Adatvédelem

Ez a lap az [opendevelop.net](https://opendevelop.net) webhelyről szól, amelyet a LeXtudio Inc. üzemeltet. Nem a telepített OpenDevelop programról szól. Utolsó módosítás: 2026. december 26.

## Google Analytics, csak ha elfogadja {#google-analytics-only-if-you-accept}

Szeretnénk tudni, mely lapokat olvassák, hogy javíthassuk őket. A webhely ehhez a Google Analyticset használja a Google Címkekezelőn keresztül, de csak azután, hogy az **Elfogadás** lehetőséget választja. Előtte, és ha a **Reject** (Elutasítás) lehetőséget választja, a böngészője nem veszi fel a kapcsolatot a Google-lel ehhez a webhelyhez, és a webhely nem állít be sütiket.

Ha elfogadja:

- A Google megkapja a megnyitott lapokat, azt, meddig görget, a kiválasztott hivatkozásokat és letöltéseket, a böngészője és eszköze fajtáját, a hozzávetőleges helyét és az IP-címét.
- A böngészője legfeljebb két évig tárolja a `_ga` és `_ga_4NTTFFSEWG` sütiket. Ezek összekapcsolják ugyanannak a böngészőnek a látogatásait.
- A Google az adatokat az Egyesült Államokban és más országokban is feldolgozhatja. Lásd: [hogyan használja a Google ezeket az adatokat](https://policies.google.com/technologies/partner-sites).

Statisztikákat látunk, a nevét nem.

## A választás módosítása {#change-your-choice}

A választását bármikor módosíthatja: <CookieSettings />. Ha elfogadás után a **Reject** lehetőséget választja, a webhely leállítja a Google Analyticset, és törli a sütijeit.

A böngészője a helyi tárhelyén jegyzi meg a választást. Nekünk nem küldi el. Ha a böngészőjében törli ennek a webhelynek az adatait, a webhely újra megkérdezi.

## Cloudflare {#cloudflare}

Ezt a webhelyet a Cloudflare szolgáltatja. Mint minden webkiszolgáló, megkapja az IP-címét és a kért lap címét. Lásd a [Cloudflare adatvédelmi szabályzatát](https://www.cloudflare.com/privacypolicy/).

## OpenDevelop a böngészőben {#opendevelop-in-the-browser}

A webes verzió a böngészőjében fut az [ide.opendevelop.net](https://ide.opendevelop.net/) címen. Az IDE a böngészőjében működik, és nem küldi el nekünk a kódját. Csak amikor Gitet használ a GitHubbal, halad át a kiszolgálónkon az, amit klónoz és pushol. Ez a szakasz csak arról a címről szól. Ha a webes verziót [valaki más kiszolgálóján](manual/web-server.md) használja, az azt üzemeltetőket kérdezze.

- A fájljai, a beállításai és a visszaállított csomagok ebben a böngészőben maradnak, abban a tárhelyben, amelyet az adott címhez tart fenn. Ha a számítógépe egy mappáját nyitja meg, az OpenDevelop olvassa és módosítja a benne lévő fájlokat, miután a böngésző megkérdezte Önt.
- Amíg egy dokumentumban nem mentett módosítások vannak, a böngésző a szövegének egy másolatát ugyanebben a tárhelyben tartja, a megnyitott megoldás és fájlok nevével és a kurzor helyével együtt. A másolat eltűnik, amikor menti vagy bezárja a dokumentumot. Az összeomlás után vissza nem hozható szöveg addig marad, amíg nem törli.
- A lapot a Cloudflare szolgáltatja, mint ezt a webhelyet is.
- Amikor klónoz, pullol vagy pushol, a böngészője a Git kéréseit az ide.opendevelop.netre küldi, és ott egy kis program, amely a Cloudflare-en fut, továbbítja őket a GitHubnak. A GitHub nem válaszol közvetlenül más webhelyek lapjainak. A tárházak nevei, tartalma és a bejelentkezése áthaladnak ezen a programon. Magának a programnak nincs olyan kódja, amely tárolná vagy naplózná őket. A Cloudflare-en fut azonban, amely naplót vezethet a kérésekről, az IP-címével és a tárházak nevével: lásd a [Cloudflare adatvédelmi szabályzatát](https://www.cloudflare.com/privacypolicy/). [A kódját](https://github.com/lextudio/opendevelop-web/blob/master/server.js) elolvashatja.
- A GitHub saját oldalán jelentkezik be az **OpenDevelop Web** GitHub-alkalmazással, így a jelszavát sosem kapjuk meg. A GitHub legfeljebb nyolc órára ad kulcsot a lapnak. Csak a lap memóriájában van, és eltűnik, amikor bezárja vagy újratölti. A GitHub-beállításaiban az engedélyt bármikor visszavonhatja. Lásd a [GitHub adatvédelmi nyilatkozatát](https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement).
- Bejelentkezés után a böngészője a nevét, a képét és a tárházai listáját közvetlenül a GitHubtól kapja meg.
- Git nélkül nem kell bejelentkeznie, és ezek egyike sem történik meg.
- Amikor csomagokat állít vissza vagy keres, a böngészője kapcsolatba lép a nuget.org-gal és az Ön által hozzáadott többi csomagforrással. Ezek megkapják az IP-címét és a csomagok nevét. A nuget.org-ra lásd a [Microsoft adatvédelmi nyilatkozatát](https://go.microsoft.com/fwlink/?LinkId=521839).
- Egy Ön által futtatott program maga is elérhet más kiszolgálókat.
- A webes verzióban nincs Google Analytics. Ha az opendevelop.neten elfogadta, a böngészője a két sütit az ide.opendevelop.netre is elküldi; ott nem használjuk őket.

Minden törléséhez törölje a böngészőjében az ide.opendevelop.net adatait. A számítógépe mappáiban lévő fájlok megmaradnak.

## Kérdések {#questions}

Nyisson issue-t a [lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues) tárházban. Az issue-k nyilvánosak, ezért ne írjon beléjük személyes adatot.
