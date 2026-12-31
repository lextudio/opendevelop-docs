# Evidențiere și completare pentru Dockerfile

Aceasta face parte din suplimentul Container Manager, unul dintre [suplimentele adiționale](extra-addins.md), și are nevoie de OpenDevelop 6.0.0 sau mai nou.

OpenDevelop colorează fișierele Dockerfile numai cu suplimentul. Completarea, informațiile la trecerea cu mouse-ul, problemele, formatarea și schița au nevoie de un server de limbaj, pe care OpenDevelop nu îl instalează. Nu aveți nevoie de Docker.

## Ce fișiere {#which-files}

Suplimentul preia aceste nume, cu orice combinație de litere mari și mici:

- `Dockerfile` și `Dockerfile.*`
- `Containerfile` și `Containerfile.*`
- `*.dockerfile` și `*.containerfile`

Un fișier a cărui extensie aparține altui limbaj rămâne la acel limbaj. `Dockerfile.cs` este un fișier C#.

## Ce vă oferă serverul de limbaj {#what-the-language-server-gives-you}

Cu serverul de limbaj, un Dockerfile are următoarele:

- Probleme, în **Lista erorilor** și ca sublinieri ondulate. Dispar după ce textul este reparat.
- Completare, la cerere și în timp ce tastați.
- Informații la trecerea cu mouse-ul.
- Mergi la definiție. Pe `COPY --from=build`, merge la etapa numită `build`.
- Formatare, care indentează liniile de continuare.
- Colorare semantică.
- Panoul **Schiță**.
- Redenumire. Puneți cursorul pe un nume de etapă și apăsați Ctrl+R sau folosiți meniul **Căutare**. Declarația și utilizările ei, cum ar fi `COPY --from=...`, se schimbă împreună. Noul nume poate conține `-` sau `.` numai dacă le conține și cel vechi.
- Remedieri rapide. Becul de la cursor oferă remedierile serverului, de exemplu schimbarea lui `from` în majuscule.

Găsește referințele nu este disponibilă, deoarece acest server nu o oferă.

## Instalați serverul de limbaj {#install-the-language-server}

Aveți nevoie de două lucruri:

1. [Node.js](https://nodejs.org).
2. Pachetul npm `dockerfile-language-server-nodejs`, a cărui comandă este `docker-langserver`. Este [dockerfile-language-server](https://github.com/rcjsuen/dockerfile-language-server), sub licență MIT.

Instalați Node.js, apoi rulați:

```bash
npm install --global dockerfile-language-server-nodejs
```

După aceea, deschideți din nou orice Dockerfile. Nu trebuie să reporniți OpenDevelop.

## Unde caută OpenDevelop {#where-opendevelop-looks}

OpenDevelop caută serverul în această ordine și se oprește la primul loc care îl are:

1. Variabila de mediu `OD_DOCKERFILE_LSP_BIN`, care conține calea completă a serverului. Când este setată, nu se mai caută nicăieri altundeva.
2. `PATH`.
3. Pe macOS și Linux: `/opt/homebrew/bin`, `/usr/local/bin`, `~/.npm-global/bin` și versiunile `nvm`. Pe Windows: `%APPDATA%\npm` și `Program Files\nodejs`.

OpenDevelop rulează serverul cu `node` pe care îl găsește lângă el. Astfel `nvm` funcționează și nu trebuie să porniți OpenDevelop dintr-un terminal.

## Dacă nu este găsit {#if-it-is-not-found}

Deschiderea unui Dockerfile adaugă atunci un mesaj, nu o eroare, în **Lista erorilor**. Sursa lui este **Container Manager** și spune dacă lipsește Node.js sau pachetul npm. Colorarea funcționează în continuare.

Alegeți **Deschide linkul de ajutor** din meniul contextual al mesajului pentru a ajunge la această pagină. Instalați ce lipsește, ca mai sus, și deschideți din nou un Dockerfile.

## Ce s-a încercat {#what-was-tried}

Pe macOS cu Apple silicon, cu `dockerfile-language-server-nodejs` 0.15.0 găsit în `PATH`, în IDE: problemele, completarea, informațiile la trecerea cu mouse-ul, Mergi la definiție, formatarea, colorarea semantică și panoul **Schiță** au funcționat, și într-un fișier numit `Dockerfile.dev`. Becul a aplicat o remediere în editor. O etapă a fost redenumită la declarație și la utilizare. Acea redenumire a trecut prin serviciul de limbaj; caseta de dialog de redenumire în sine nu a fost încercată. Mesajul pentru un server lipsă, linkul lui și găsirea serverului fără repornire au fost încercate cu un înlocuitor al serverului.

Pe Linux, au trecut numai testele de căutare a serverului, într-un container. IDE-ul nu a fost încercat acolo. Pe Windows, dezvoltatorii au văzut culorile, dar nimeni nu a încercat serverul de limbaj.
