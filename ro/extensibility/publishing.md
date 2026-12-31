# Împachetare și publicare

Extensiile se publică sub formă de fișiere `.odaddin` în GitHub Releases. Nu există înregistrare și nici aprobare centrală.

Extensiile au nevoie de OpenDevelop 6.0.0 sau mai nou, așa că precizați acest lucru în README și în notele de lansare.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pentru a urma pașii în IDE, folosiți un ghid pas cu pas: [Publicați un supliment](../manual/walkthroughs/publish-extension.md).
<!-- /walkthroughs -->

## Creați pachetul {#create-the-package}

```bash
dotnet build -c Release -t:PackOdAddin \
  -p:OpenDevelopDistributionBuild=true \
  -p:OpenDevelopAddinReleaseVersion=1.2.3
```

Rezultatul este `bin/odaddin/<project name>.odaddin`. Versiunea este scrisă în manifest în locul dumneavoastră. Trebuie să fie o [versiune semantică](https://semver.org/), cum ar fi `1.2.3` sau `1.2.3-rc.1`.

Pentru a testa pachetul, alegeți **Instalează din arhivă** în Managerul de suplimente.

## Publicați-l {#publish-it}

Creați o lansare într-un depozit GitHub **public**. Eticheta ei este `v` urmat de versiunea pachetului:

```bash
gh release create v1.2.3 bin/odaddin/MyExtension.odaddin
```

- Eticheta și versiunea din pachet trebuie să coincidă. Altfel, OpenDevelop nu îl instalează.
- Păstrați același nume de fișier în fiecare lansare. OpenDevelop îl folosește pentru a recunoaște extensia.
- O lansare poate conține mai multe extensii. Atunci ele au aceeași versiune.
- Marcați versiunile de test ca versiuni preliminare. O versiune finală a OpenDevelop le arată numai când este bifat **Afișează versiunile preliminare** în Managerul de suplimente.

## Cum o instalează utilizatorii {#how-users-install-it}

Utilizatorii adaugă depozitul dumneavoastră, sub forma `owner/repo`, în **Instrumente > Opțiuni > Suplimente > Depozite de încredere**. După aceea, Managerul de suplimente oferă extensiile dumneavoastră și actualizările lor. Spuneți utilizatorilor de ce pot avea încredere în dumneavoastră, deoarece o extensie rulează cu toate drepturile lor, chiar și într-un proces propriu.

## Alte moduri de publicare {#other-ways-to-publish}

Extensiile utile sub licența MIT pot fi propuse pentru [opendevelop-addins](https://github.com/lextudio/opendevelop-addins), care este de încredere în mod implicit. Propuneți una printr-o problemă (issue) „New add-in proposal” în [lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose). Aprobarea nu este garantată. [Ghidul de contribuție al OpenDevelop](https://github.com/lextudio/OpenDevelop/blob/master/CONTRIBUTING.md) compară opțiunile.
