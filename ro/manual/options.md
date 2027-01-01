# Fereastra Opțiuni

**Instrumente > Opțiuni** deschide fereastra cu setările OpenDevelop. Un arbore din stânga listează paginile, grupate pe categorii, iar pagina selectată este arătată în dreapta. În acest manual, **Instrumente > Opțiuni > Editor de text > General** înseamnă: deschideți fereastra, selectați **Editor de text**, apoi **General**.

Ce pagini vedeți depinde de sistem și de [suplimentele](addins.md) pe care le aveți. **macOS Window**, de exemplu, există numai pe macOS.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pentru a urma pașii în IDE, folosiți un ghid pas cu pas: [Faceți cunoștință cu OpenDevelop](walkthroughs/know-the-ide.md).
<!-- /walkthroughs -->

## General {#general}

| Pagină | Ce setează |
|---|---|
| **Limba interfeței** | Limba meniurilor și ferestrelor. Începând cu 6.0.1, fiecare limbă apare în listă cu propriul nume. Începând cu 6.0.2, un [buton din rândul de meniu](installation.md#language-of-the-ide) oferă aceeași alegere. |
| **Aspect** | Stilul vizual, bara de stare și barele de instrumente și locul filelor de documente. |
| **Temă IDE** | Tema deschisă, închisă sau albastră a ferestrelor. Consultați [Fonturi, culori și teme](appearance.md). |
| **Tastatură** | Comenzile rapide și, începând cu 6.0.1, schema de taste. Consultați [Comenzi rapide de la tastatură](shortcuts.md). |
| **Proiecte și soluții** | Cum se compilează proiectele. Consultați [Compilarea](building.md#build-options). |
| **.NET SDK** | SDK-ul care compilează, depanează și testează proiectele. Consultați [Instalarea OpenDevelop](installation.md#choose-the-net-sdk). |
| **Încărcare/Salvare** | Încărcarea datelor utilizatorului, detectarea modificărilor făcute în afara IDE-ului, codificarea implicită a fișierelor și dacă fișierele șterse ajung în [coșul de reciclare](projects.md#delete). |
| **Fereastra de ieșire** | Formatul, încadrarea cuvintelor și fontul panoului **Ieșire**. |
| **Listă de activități** | Etichetele de comentariu pe care le adună panoul **Listă de activități**. |
| **Actualizări** | Verificarea versiunilor mai noi. Consultați [Instalarea OpenDevelop](installation.md#updates). |

O nouă **Limbă a interfeței** se aplică fără repornire barei de meniuri, titlurilor panourilor, barei de stare, browserului de ansambluri și panoului **Chat**. Am comutat între engleză, chineză simplificată și japoneză pe macOS. Câteva texte păstrează limba veche până la repornire, cum ar fi mesajul despre Mod restricționat deja afișat în bara de stare și totalul din panoul **Teste unitare**.

**macOS Window** și **Terminal** sunt descrise în [Fonturi, culori și teme](appearance.md). Categoria are și **Funcții de previzualizare**.

## Programare {#coding}

**Generarea codului**, **Editare antete standard** și **Șabloane de cod**. Șabloanele sunt descrise în [Editarea codului](editor.md#code-templates).

## Editor de text {#text-editor}

**Completarea codului**, **General**, **Marcaje și rigle** și **Comportament** sunt descrise în [Editarea codului](editor.md#display-options). **Temă de sintaxă** și **Evidențiere** sunt descrise în [Fonturi, culori și teme](appearance.md). Categoria are și **Fonturi și culori**, **Opțiuni XML**, **Scheme XML** și **Editor WPF**.

## Instrumente {#tools}

**Semnare iOS**, **Semnare Android** și **Semnare Windows** păstrează echipele, cheile și certificatele. Consultați [Publicarea unui program](publishing.md#signing) și [Semnați o aplicație iOS](ios-apps.md#sign-the-app).

**Instrumente externe** listează programele pe care le porniți din OpenDevelop. **Referințe la servicii** setează calea instrumentului care creează referințele de serviciu. **Teste unitare** are opțiunile [panoului Teste unitare](unit-testing.md).

## Gestionarea pachetelor {#package-management}

**General** și **Surse de pachete**. Consultați [Compilarea](building.md#packages).

## Suplimente {#addins}

**General** și **Depozite de încredere**. Consultați [Suplimente](addins.md).

## Depanare {#debugging}

**General** poate aplica modificările Hot Reload de fiecare dată când salvați; consultați [Depanarea](debugging.md#change-code-while-it-runs). Categoria are și **Simboluri**.

## Designere și controlul versiunilor {#designers-and-version-control}

**Designer Windows Forms** are paginile **General**, **Opțiunile grilei** și **Model de localizare**. **Suprafața designerului** are opțiunile designerului WPF, iar **Git AddIn** pe cele ale comenzilor Git. Consultați [Designere vizuale](designers.md) și [Git](git.md).
