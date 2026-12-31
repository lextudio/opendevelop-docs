# Compilarea

## Comenzi de compilare {#build-commands}

| Ce doriți să faceți | Comandă | Tastă rapidă |
|---|---|---|
| Compilați ce s-a schimbat | **Compilare > Compilează soluția** | Ctrl+Shift+B (Cmd+Shift+B pe macOS) |
| Compilați totul din nou | **Compilare > Recompilează soluția** | Alt+F8 (Option+F8 pe macOS) |
| Ștergeți rezultatul compilării | **Compilare > Curăță soluția** | |
| Opriți o compilare în curs | **Compilare > Anulează compilarea** | |

**Anulează compilarea** încheie `dotnet build` și tot ce a pornit. Nu am încercat comanda pentru această pagină.

Când este selectat un proiect, meniul **Compilare** are și comenzi numai pentru acel proiect: Ctrl+B (Cmd+B pe macOS) îl compilează, iar Alt+F9 (Option+F9 pe macOS) îl recompilează.

Compilarea folosește MSBuild din SDK-ul .NET selectat în **Instrumente > Opțiuni > General > .NET SDK**. Dacă un proiect vizează o versiune de .NET pe care acest SDK nu o acceptă, selectați altul. Pe Windows, puteți compila în schimb cu MSBuild din Visual Studio, consultați [Instrumente de compilare în Windows](installation.md#build-tools).

## Configurații {#configurations}

O soluție are de obicei o configurație Debug, cea mai bună pentru găsirea greșelilor, și o configurație Release, care este optimizată. Alegeți una în **Compilare > Setează configurația** și platforma în **Compilare > Setează platforma**. Pentru a le adăuga sau modifica, alegeți **Compilare > Editează configurațiile/platformele**.

## Erori și ieșire {#errors-and-output}

Panoul **Lista erorilor** listează erori, avertismente și mesaje. Faceți dublu clic pe o intrare pentru a merge la cod. Panoul **Ieșire** are textul complet al compilării; alegeți categoria **Compilare** dacă arată altceva. Dacă un panou nu este vizibil, deschideți-l cu **Vizualizare > Lista erorilor** sau **Vizualizare > Ieșire**.

![Panoul Lista erorilor arată o eroare în Program.cs](../../manual/images/error-list.png)

## Pachete {#packages}

**Proiect > Gestionează pachetele** găsește, instalează, actualizează și elimină pachete NuGet. Arată și ce pachete sunt depreciate sau au vulnerabilități cunoscute. **Proiect > Restaurează pachetele** descarcă pachetele la care proiectul face deja referire; și o compilare face acest lucru când este nevoie.

De unde vin pachetele se setează în **Instrumente > Opțiuni > Gestionarea pachetelor > Surse de pachete**. Consultați [Pachete NuGet](packages.md) pentru pași.

## Opțiuni de compilare {#build-options}

**Instrumente > Opțiuni > General > Proiecte și soluții** setează

- câte proiecte se compilează în același timp;
- câte detalii scrie compilarea în panoul **Ieșire**;
- ce se compilează înainte de pornirea unui program;
- dacă o compilare se oprește după primul proiect care eșuează.

O soluție poate conține proiecte pe care OpenDevelop nu le-a putut încărca. Sfârșitul ieșirii compilării le numește, deoarece nu au fost compilate.

### Opțiunile unui proiect {#project-options}

Opțiunile unui singur proiect sunt în **Proiect > Opțiuni proiect**. Două dintre paginile ei:

- **Compilare**, pentru C# și F#: opțiunile compilatorului, cum ar fi simbolurile condiționale și optimizarea. Pentru F#, și apelurile finale (tail calls), versiunea limbajului, tipurile de referință care permit null și alte opțiuni.
- **Informații despre ansamblu**, pentru C#: titlul, compania, drepturile de autor, versiunile și celelalte detalii ale fișierului de program. Dacă proiectul păstrează aceste valori în codul sursă, pagina spune acest lucru și nu schimbă nimic.

Toate paginile arată valorile pe care compilarea le folosește cu adevărat, inclusiv cele din `Directory.Build.props`. Salvarea scrie numai ce ați modificat. Nu am încercat încă aceste pagini.

## Dacă o compilare nu pornește {#if-a-build-does-not-start}

O soluție în Mod restricționat nu poate fi compilată. Alegeți **Instrumente > Încredere în spațiul de lucru** dacă doriți să aveți încredere în folderul ei.
