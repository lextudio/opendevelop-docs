# Git

OpenDevelop arată starea Git a fișierelor. Are și două vizualizări pentru un depozit:

- **[Modificări Git](#stage-and-commit)** adaugă în stage și face commit modificărilor.
- **[Git Workbench](#git-workbench)** arată graficul tuturor commit-urilor și lucrează cu branch-uri, etichete și intrări stash.

Folosesc `git` de pe calculator, cu setările, autentificarea și hook-urile dumneavoastră. Dacă OpenDevelop nu îl găsește, [setați-i calea](#options).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pentru a urma pașii în IDE, folosiți un ghid pas cu pas: [Păstrați versiuni cu Git](walkthroughs/use-git.md), [Îmbinați ramuri în Git](walkthroughs/git-branches.md), [Lucrați cu GitHub](walkthroughs/use-github.md).
<!-- /walkthroughs -->

## Ce arată panoul Proiecte {#what-the-projects-pad-shows}

Când folderul unei soluții este un depozit Git, un fișier pe care l-ați modificat are un mic marcaj pe pictogramă în panoul **Proiecte**.

![Un fișier modificat marcat în panoul Proiecte](../../manual/images/git.png)

## Liniile modificate în editor {#changed-lines-in-the-editor}

Într-un fișier urmărit de Git, o bară din marginea din stânga codului marchează liniile care diferă de ultimul commit:

| Culoare | Semnificație |
|---|---|
| Verde | Linii pe care le-ați adăugat |
| Albastru | Linii pe care le-ați modificat și linia de deasupra liniilor eliminate |
| Galben | Linii modificate de la ultima salvare a fișierului |

O linie adăugată lângă o linie modificată este marcată cu albastru, ca parte a modificării. Barele apar și pentru un fișier care nu este în soluția deschisă.

Indicarea unei bare este menită să arate într-un pop-up versiunea acelor linii din commit; nu s-a încercat.

## Comenzi {#commands}

Faceți clic dreapta pe o soluție, un proiect, un folder sau un fișier în panoul **Proiecte**. Aceste comenzi sunt la sfârșitul meniului:

| Ce doriți să faceți | Comandă | Ce se deschide |
|---|---|---|
| Commit pentru modificări | **Git Commit** | **Modificări Git** |
| Vedeți ce s-a schimbat | **Git Diff** | [Comparația](#compare-a-file) unui fișier sau **Modificări Git** pentru un folder |
| Citiți istoricul | **Git Show Log** | Jurnalul din panoul **Ieșire** |
| Vedeți graficul depozitului | **Afișează în Git Workbench** | **Git Workbench** |

## Adăugați în stage și faceți commit {#stage-and-commit}

Deschideți **Vizualizare > Modificări Git**. Panoul este în dreapta.

Începând cu 6.0.1, dacă soluția sau folderul deschis nu se află într-un depozit Git, alegeți în panou **Creează depozit Git**. Acesta creează depozitul în folderul respectiv, adaugă un `.gitignore` pentru .NET dacă nu există și nu comite nimic. Prima ramură este numită conform setării Git `init.defaultBranch`. Spațiul de lucru trebuie să fie [de încredere](first-project.md#open-a-project-you-already-have).

1. Indicați un fișier în **În afara stage-ului** și alegeți **Adaugă în stage** sau **Adaugă tot în stage** deasupra listei.
2. Scrieți mesajul de commit.
3. Alegeți **Commit** sau apăsați Ctrl+Enter în mesaj.

Pentru a corecta ultimul commit, selectați mai întâi **Amend**. Dacă mesajul este gol, OpenDevelop îl completează cu cel al ultimului commit.

**Renunță la modificări** aruncă ce nu este în stage. OpenDevelop vă întreabă de două ori. Fișierele noi sunt șterse. Nu puteți anula aceasta.

Butoanele de sus fac fetch, pull, push și stash. Un număr pe **Pull** sau **Push** spune câte commit-uri așteaptă.

Începând cu 6.0.1, după un commit panoul arată hash-ul și subiectul acestuia. Într-un depozit fără depozit la distanță, **Fetch**, **Pull** și **Push** sunt gri.

Un fișier apare în listă imediat ce îl salvați, creați, ștergeți sau redenumiți în OpenDevelop.

## Comparați un fișier {#compare-a-file}

Faceți dublu clic pe un fișier în **Modificări Git** sau în detaliile unui commit. O filă arată întregul fișier înainte și după, alături. Alt+Jos și Alt+Sus merg la modificarea următoare și la cea anterioară.

![Modificări Git în dreapta și comparația fișierului Program.cs](../../manual/images/git-changes.png)

Pentru modificările fără commit, nu trebuie să luați întregul fișier:

- **O singură modificare:** folosiți butoanele dintre cele două părți pentru a o adăuga în stage, a o scoate din stage sau a renunța la ea.
- **Unele linii:** selectați-le, faceți clic dreapta și alegeți **Adaugă liniile selectate în stage**, **Scoate liniile selectate din stage** sau **Renunță la liniile selectate**.

Un fișier care nu este text UTF-8 poate fi adăugat în stage numai în întregime.

## Git Workbench {#git-workbench}

Deschideți **Vizualizare > Git Workbench**. O filă arată cele mai noi 300 de commit-uri, cu branch-urile, etichetele și intrările stash. **Încarcă mai multe** aduce commit-uri mai vechi.

![Graficul unui depozit mic în Git Workbench](../../manual/images/git-workbench.png)

| Ce doriți să faceți | Cum |
|---|---|
| Vedeți un commit și fișierele lui | Selectați-l |
| Comparați două commit-uri | Selectați-le pe amândouă |
| Găsiți un commit | Tastați un mesaj, autor, branch, etichetă sau hash în **Caută commituri** și apăsați Enter. Caută numai în commit-urile încărcate |
| Afișați un singur branch sau ascundeți-le pe cele remote | Folosiți lista de branch-uri și **Afișează branch-urile remote** din bara de instrumente |
| Creați un branch sau o etichetă, cherry-pick, revert, check out sau reset | Faceți clic dreapta pe un commit |
| Check out, merge, rebase, push, redenumiți sau ștergeți un branch | Faceți clic dreapta pe numele lui în grafic. Un dublu clic face check out |
| Aplicați sau eliminați o intrare stash | Faceți clic dreapta pe ea |

Înainte ca o comandă să piardă lucru, să rescrie commit-uri sau să modifice un remote, OpenDevelop vă întreabă.

Dacă un fișier deschis are text nesalvat, un checkout și un hard reset vă întreabă mai întâi. **Anulează** păstrează textul.

Dacă depozitul are submodule, alegeți unul dintre ele în lista de depozite.

### Vedeți ce etichete au fost trimise {#see-which-tags-are-pushed}

| Graficul arată | Eticheta |
|---|---|
| `v1.0 \| origin` | Este pe remote-ul `origin` |
| `v1.0 \| ↑` | Nu este pe niciun remote |
| `v1.0 \| origin ≠` | Este pe alt commit pe `origin` |
| `v1.0` | Necunoscut. Alegeți **Reîmprospătează** pentru a întreba remote-ul |

Când faceți push unui branch, OpenDevelop oferă etichetele pe care remote-ul nu le are, dar nu le selectează: o etichetă poate porni o lansare. Pentru a face push sau a șterge o singură etichetă, faceți clic dreapta pe ea.

## Rezolvați conflictele {#resolve-conflicts}

Când un merge, rebase, cherry-pick sau revert se oprește la un conflict, **Modificări Git** se deschide și arată **Continuă** și **Abandonează**.

1. Faceți dublu clic pe un fișier cu conflict. Cele două variante sunt sus, iar rezultatul este dedesubt.
2. Pentru fiecare conflict, alegeți **Stânga**, **Dreapta** sau **Ambele** în stânga rezultatului ori editați rezultatul. Alt+Jos merge la conflictul următor, Alt+Sus la cel anterior.
3. Când **Conflicte rămase** este 0, alegeți **Marchează ca rezolvat**. Aceasta salvează fișierul, îl adaugă în stage și închide fila.
4. Când toate fișierele sunt rezolvate, alegeți **Continuă** în **Modificări Git**. După un merge, aceasta creează commit-ul de merge.

![Trei conflicte în Plant.cs, cu Stânga, Dreapta și Ambele lângă fiecare](../../manual/images/git-merge.png)

Pentru a lua o singură variantă a unui fișier întreg, faceți clic dreapta pe el în **Modificări Git** și alegeți **Folosește o singură parte**. Aceasta este și calea pentru imagini și pentru un fișier pe care una dintre variante l-a șters.

**Abandonează** revine la starea de dinainte. Conflictele pe care le-ați rezolvat se pierd.

## Opțiuni {#options}

În **Instrumente > Opțiuni > Git AddIn**:

| Opțiune | Implicit |
|---|---|
| **Adaugă automat fișierele noi în Git** | Activată |
| **Elimină automat din Git fișierele șterse** | Activată |
| **Calea către git (gol: caută)** | Goală |
| **Git Workbench: commituri de încărcat o dată** | 300 |
| **Git Workbench: ask the remotes for their tags when a repository is opened, to show which are pushed** | Activată |

## Limite {#limits}

- Într-un folder în care nu aveți [încredere](workspace-trust.md), puteți privi depozitul, dar nu îl puteți modifica: `git` poate porni programe pe care le numește depozitul.
- Nu există rebase interactiv și nu puteți adăuga sau edita remote-uri.
- [Versiunea web](web.md) are și ea aceste vizualizări, pentru depozitele GitHub. Nu are [hook-uri, SSH sau Git LFS](web.md#git).

Dezvoltatorii au încercat aceste vizualizări pe Windows și macOS, iar fila care [rezolvă conflictele](#resolve-conflicts) numai pe Windows. Eu nu le-am încercat.

## Alte operații Git {#other-git-work}

Pentru tot restul, deschideți panoul **Terminal** și folosiți `git` acolo. **Git Workbench** arată singur rezultatul. Terminalul pornește în folderul proiectului pe care faceți clic dreapta cu **Deschide în terminal**.

Pentru a clona un depozit GitHub, consultați [GitHub](github.md).
