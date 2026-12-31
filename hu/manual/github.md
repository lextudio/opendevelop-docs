# GitHub

Az OpenDevelop meg tudja mutatni a GitHubon lévő tárházait, és klónozni és megnyitni tudja az egyiket. Ez a lap az asztali verzióról szól. A [webes verzió](web.md#git) másképp jelentkezik be.

Az OpenDevelop használatához nincs szükség GitHub-fiókra, és magától sosem kéri a bejelentkezést.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Ha az IDE-ben szeretné követni a lépéseket, használjon útmutatót: [Munka a GitHubbal](walkthroughs/use-github.md).
<!-- /walkthroughs -->

## Mit ad a bejelentkezés {#what-a-sign-in-adds}

| Teendő | Bejelentkezés nélkül | Bejelentkezve |
|---|---|---|
| Projektek létrehozása, szerkesztése, összeállítása és hibakeresése | Igen | Igen |
| Nyilvános tárházak klónozása | Igen | Igen |
| A saját tárházak megtekintése és keresése | Nem | Igen |
| Privát tárházak klónozása | Ha a Git be tud jelentkezni | Igen |
| Módosítások pusholása a GitHubra | Ha a Git be tud jelentkezni | Ha a Git be tud jelentkezni |

A bejelentkezés a listához és a klónozáshoz való. Amikor később pullol vagy pushol, a `git` a saját bejelentkezését használja, mint egy terminálban.

## Tárház klónozása és megnyitása {#clone-and-open-a-repository}

A `git` programnak a számítógépén kell lennie.

1. Válassza a **Fájl > GitHub-tárház megnyitása** parancsot vagy a Kezdőlapon lévő gombot.
2. Jelöljön ki egyet a tárházai közül. A **Tárházak keresése** mező és a tulajdonosok listája rövidíti a listát. Bármely más tárházhoz írja be az `owner/name` értéket vagy a github.com-os címét a **Tárház** mezőbe.
3. Ha szeretne, válasszon másik **Ágat** vagy **Mappát**.
4. Válassza a **Klónozás** gombot.

A **Mégse** leállítja a futó klónozást, és eltávolítja az új mappáját.

Az OpenDevelop az almodulokat is lekéri. Ezután megnyitja a megoldást, vagy egy projektet, illetve a `README.md` fájlt. Ha a tárház már a mappában van, a gomb neve **Megnyitás**.

Az OpenDevelop számára új mappa előbb a [megbízását](workspace-trust.md) kérheti.

## Bejelentkezés {#sign-in}

1. Válassza a **Bejelentkezés** lehetőséget a menüsor jobb végén. Egy táblázat mutatja, mit ad a bejelentkezés.
2. Ott válassza a **Bejelentkezés** gombot. Az OpenDevelop egy kódot mutat.
3. Válassza a **Kód másolása és a GitHub megnyitása** gombot. Megnyílik a böngészője.
4. Írja be a kódot a GitHubon, és engedélyezze az **OpenDevelop Desktop** alkalmazást. Ez csak olvashatja a tárházait. A webes verzió másik alkalmazást használ.

Ezután az Ön képe és neve lép a **Bejelentkezés** helyére. Csak olyan kódot írjon be, amelyet az OpenDevelop mutat Önnek, sosem olyat, amelyet valaki elküld.

Az OpenDevelop sosem kapja meg a jelszavát. A bejelentkezést a rendszer titkos adatok tárolójában tartja, ezért újraindítás után is bejelentkezve marad:

| Rendszer | Tároló |
|---|---|
| Windows | Hitelesítőadat-kezelő |
| macOS | Kulcskarika |
| Linux | Az asztali környezet kulcstartója, a `secret-tool` programon keresztül. E program nélkül a bejelentkezés az OpenDevelop bezárásakor véget ér |

## Ha hiányzik egy privát tárház {#if-a-private-repository-is-missing}

Az OpenDevelop csak azokat a privát tárházakat látja, amelyekhez hozzáférést adott az alkalmazásnak:

1. Kattintson a nevére a menüsorban, és válassza a **Tárházak hozzáférésének kezelése** parancsot.
2. A GitHubon válassza ki a fiókot vagy szervezetet, majd a tárházakat. Lehet, hogy ezt egy szervezetnek jóvá kell hagynia.
3. Térjen vissza a **GitHub-tárház megnyitása** ablakhoz, és válassza a **Frissítés** gombot.

## Kijelentkezés {#sign-out}

Kattintson a nevére, és válassza a **Kijelentkezés** parancsot. Ez törli a bejelentkezést a számítógépéről. Az engedély visszavonásához távolítsa el az **OpenDevelop Desktop** alkalmazást a [GitHub-beállításaiban](https://github.com/settings/apps/authorizations).

Ez a lap a forráskód alapján készült. Az asztali verzióban még senki sem jelentkezett be valódi fiókkal, és a többi lépést sem próbáltam ki.
