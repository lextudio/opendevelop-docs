# GitHub

OpenDevelop vă poate arăta depozitele de pe GitHub, poate clona și deschide unul dintre ele. Această pagină este despre versiunea desktop. [Versiunea web](web.md#git) se autentifică altfel.

Nu aveți nevoie de un cont pe GitHub pentru a folosi OpenDevelop, iar el nu vă cere niciodată să vă conectați din proprie inițiativă.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pentru a urma pașii în IDE, folosiți un ghid pas cu pas: [Lucrați cu GitHub](walkthroughs/use-github.md).
<!-- /walkthroughs -->

## Ce adaugă conectarea {#what-a-sign-in-adds}

| Ce doriți să faceți | Fără conectare | Conectat |
|---|---|---|
| Să creați, editați, compilați și depanați proiecte | Da | Da |
| Să clonați depozite publice | Da | Da |
| Să vedeți și să căutați depozitele dumneavoastră | Nu | Da |
| Să clonați depozite private | Dacă Git se poate conecta | Da |
| Să faceți push la GitHub | Dacă Git se poate conecta | Dacă Git se poate conecta |

Conectarea este pentru listă și pentru clonare. Când faceți pull sau push mai târziu, `git` folosește propria autentificare, ca într-un terminal.

## Clonați și deschideți un depozit {#clone-and-open-a-repository}

Aveți nevoie de `git` pe calculator.

1. Alegeți **Fișier > Deschide depozit GitHub** sau butonul de pe Pagina de start.
2. Selectați unul dintre depozitele dumneavoastră. **Caută depozite** și lista de proprietari scurtează lista. Pentru orice alt depozit, introduceți `owner/name` sau adresa lui de pe github.com în **Depozit**.
3. Alegeți alt **Branch** sau **Folder**, dacă doriți.
4. Alegeți **Clonează**.

**Anulează** oprește o clonare în curs și șterge folderul ei nou.

OpenDevelop obține și submodulele. Apoi deschide soluția sau, în lipsa ei, un proiect ori `README.md`. Dacă depozitul este deja în folder, butonul este **Deschide**.

Un folder nou pentru OpenDevelop vă poate cere mai întâi [încrederea](workspace-trust.md).

## Conectați-vă {#sign-in}

1. Alegeți **Conectare** la capătul din dreapta al rândului de meniuri. Un tabel arată ce adaugă conectarea.
2. Alegeți **Conectare** acolo. OpenDevelop arată un cod.
3. Alegeți **Copiază codul și deschide GitHub**. Se deschide browserul.
4. Introduceți codul pe GitHub și permiteți aplicația **OpenDevelop Desktop**. Ea poate doar să vă citească depozitele. Versiunea web folosește o altă aplicație.

Poza și numele dumneavoastră înlocuiesc apoi **Conectare**. Introduceți numai un cod pe care vi-l arată OpenDevelop, niciodată unul trimis de altcineva.

OpenDevelop nu primește niciodată parola. Păstrează conectarea în depozitul de secrete al sistemului, așa că rămâneți conectat și după repornire:

| Sistem | Depozit |
|---|---|
| Windows | Credential Manager |
| macOS | Keychain |
| Linux | Inelul de chei al desktopului, prin programul `secret-tool`. Fără acel program, conectarea se încheie odată cu OpenDevelop |

## Dacă lipsește un depozit privat {#if-a-private-repository-is-missing}

OpenDevelop vede numai depozitele private la care ați dat acces aplicației:

1. Faceți clic pe numele dumneavoastră din rândul de meniuri și alegeți **Gestionează accesul la depozite**.
2. Pe GitHub, alegeți contul sau organizația și apoi depozitele. O organizație poate fi nevoită să aprobe aceasta.
3. Reveniți la **Deschide depozit GitHub** și alegeți **Reîmprospătează**.

## Deconectați-vă {#sign-out}

Faceți clic pe numele dumneavoastră și alegeți **Deconectare**. Aceasta șterge conectarea de pe calculator. Pentru a retrage și permisiunea, eliminați **OpenDevelop Desktop** din [setările dumneavoastră de pe GitHub](https://github.com/settings/apps/authorizations).

Această pagină a fost scrisă pe baza codului sursă. Nimeni nu s-a conectat încă cu un cont real în versiunea desktop și nici ceilalți pași nu i-am încercat.
