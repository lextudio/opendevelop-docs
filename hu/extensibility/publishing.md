# Csomagolás és közzététel

A bővítményeket `.odaddin` fájlként teszik közzé a GitHub Releases szolgáltatásban. Nincs regisztráció és központi jóváhagyás.

A bővítményekhez OpenDevelop 6.0.0 vagy újabb szükséges, ezért ezt írja le a README-fájlban és a kiadási megjegyzésekben.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Ha az IDE-ben szeretné követni a lépéseket, használjon útmutatót: [Kiegészítő közzététele](../manual/walkthroughs/publish-extension.md).
<!-- /walkthroughs -->

## A csomag létrehozása {#create-the-package}

```bash
dotnet build -c Release -t:PackOdAddin \
  -p:OpenDevelopDistributionBuild=true \
  -p:OpenDevelopAddinReleaseVersion=1.2.3
```

Az eredmény a `bin/odaddin/<project name>.odaddin`. A verziót a rendszer beírja a jegyzékfájlba Ön helyett. Ennek [szemantikus verziószámnak](https://semver.org/) kell lennie, például `1.2.3` vagy `1.2.3-rc.1`.

A csomag teszteléséhez válassza a Kiegészítőkezelő **Telepítés archívumból** parancsát.

## Közzététel {#publish-it}

Hozzon létre egy kiadást egy **nyilvános** GitHub-tárházban. A címkéje `v`, majd a csomag verziója:

```bash
gh release create v1.2.3 bin/odaddin/MyExtension.odaddin
```

- A címkének és a csomagban lévő verziónak egyeznie kell. Ellenkező esetben az OpenDevelop nem telepíti.
- A fájlnevet minden kiadásban tartsa meg ugyanannak. Az OpenDevelop ebből ismeri fel a bővítményt.
- Egy kiadás több bővítményt is tartalmazhat. Ekkor közös a verziójuk.
- A tesztverziókat jelölje előzetes kiadásként. Az OpenDevelop végleges kiadása csak akkor mutatja őket, ha a Kiegészítőkezelőben be van jelölve az **Előzetes kiadások megjelenítése** beállítás.

## Hogyan telepítik a felhasználók {#how-users-install-it}

A felhasználók felveszik az Ön tárházát `owner/repo` formában az **Eszközök > Beállítások > Kiegészítők > Megbízható tárházak** lapon. Ezután a Kiegészítőkezelő felkínálja a bővítményeit és azok frissítéseit. Mondja el a felhasználóknak, miért bízhatnak meg Önben, mert a bővítmény a felhasználó minden jogosultságával fut, a saját folyamatában is.

## A közzététel egyéb módjai {#other-ways-to-publish}

Az MIT-licenc alatt álló hasznos bővítmények javasolhatók az [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) tárházba, amely alapértelmezés szerint megbízható. Javaslatot a [lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose) tárházban egy „New add-in proposal” hibajeggyel tehet. A jóváhagyás nem garantált. Az [OpenDevelop közreműködési útmutatója](https://github.com/lextudio/OpenDevelop/blob/master/CONTRIBUTING.md) összehasonlítja a lehetőségeket.
