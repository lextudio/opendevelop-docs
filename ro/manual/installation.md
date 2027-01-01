---
description: Descărcați și instalați OpenDevelop pe Windows, macOS sau Ubuntu și alegeți runtime-ul .NET și SDK-ul de care are nevoie.
---

# Instalarea OpenDevelop

Pentru a încerca OpenDevelop fără să instalați nimic, deschideți [versiunea web](web.md) în Chrome sau Edge. Este o previzualizare și nu este la fel de stabilă ca versiunea pe care o instalați.

## De ce aveți nevoie {#what-you-need}

- Un computer cu Windows, macOS sau Ubuntu. Consultați [Sisteme acceptate](#supported-systems). Versiunile pentru [tablete Android](../features/mobile-and-web.md#on-an-android-tablet) și [iPad](../features/mobile-and-web.md#on-the-ipad) vor apărea în curând.
- [Runtime-ul .NET 11](https://dotnet.microsoft.com/download/dotnet/11.0), care rulează OpenDevelop însuși.
- Un SDK .NET, care compilează proiectele dumneavoastră. Programul de instalare al SDK-ului include runtime-ul corespunzător, deci SDK-ul .NET 11 le acoperă pe amândouă. Proiectele noi vizează .NET 10 dacă este instalat și runtime-ul lui, iar altfel cea mai nouă versiune pe care o aveți.
- Pentru proiectele pe care le aveți deja: ele trebuie să fie [în stil SDK](projects.md#sdk-style). Fișierele de proiect mai vechi nu sunt acceptate.

## Sisteme acceptate {#supported-systems}

| Sistem | Procesor | Asistență |
|---|---|---|
| Windows | x64, ARM64 | Oficială |
| macOS | Apple silicon | Oficială |
| Ubuntu 26.04 sau mai nou | x64, ARM64 | Oficială |
| Alte distribuții Linux | x64, ARM64 | Fără garanții |

**Oficială** înseamnă că noi compilăm și testăm OpenDevelop pentru acest sistem și lucrăm la defectele care apar pe el.

**Fără garanții** înseamnă că OpenDevelop poate rula acolo, dar noi nu îl testăm. Distribuția trebuie să aibă glibc 2.43 sau mai nou. Puteți raporta un defect, dar nu promitem o remediere. Dacă defectul apare și pe Ubuntu, menționați acest lucru în raport.

Ce spune acest manual despre IDE pe Linux este valabil pentru Ubuntu.

## Descărcați și porniți {#download-and-start}

Descărcați fișierul pentru sistemul dumneavoastră din [pagina cu versiuni lansate](https://github.com/lextudio/OpenDevelop/releases) și citiți problemele cunoscute din notele de lansare.

**Windows.** Extrageți `OpenDevelop-win.7z`. Windows 11 deschide singur fișierele `.7z`; versiunile mai vechi au nevoie de 7-Zip. Rulați `OpenDevelop.exe` sau, pe un computer ARM64, `OpenDevelopARM64.exe`.

Printre fișierele lansate se află și `OpenDevelop-setup.exe` pentru Windows 11. Acesta descarcă OpenDevelop, întreabă în ce folder să îl instaleze și îl instalează acolo. Ia cea mai recentă versiune lansată. Un folder din profilul dumneavoastră de utilizator nu necesită drepturi de administrator. Programul de instalare nu instalează .NET: vă avertizează când runtime-ul lipsește. Dacă IDE-ul nu pornește, consultați [Lansarea OpenDevelop pe Windows](https://github.com/lextudio/OpenDevelop/blob/master/WINDOWS.md).

**macOS.** Deschideți `OpenDevelop-macos.dmg` și copiați OpenDevelop în folderul Aplicații. Prima dată, macOS întreabă dacă să deschidă un program de pe internet: alegeți **Deschide**. Începând cu versiunea 6.0.0, OpenDevelop este semnat, iar Apple l-a verificat.

Dacă macOS refuză să deschidă o versiune mai veche, eliminați marcajul de carantină și porniți-o din nou:

```bash
xattr -d com.apple.quarantine /Applications/OpenDevelop.app
```

**Ubuntu și alte distribuții Linux.** Extrageți `OpenDevelop-linux-x64.tar.xz` sau `OpenDevelop-linux-arm64.tar.xz` și rulați fișierul `OpenDevelop` din interior. Dacă nu pornește, consultați [Lansarea OpenDevelop pe Linux](https://github.com/lextudio/OpenDevelop/blob/master/LINUX.md) pentru bibliotecile de care are nevoie.

Începând cu 6.0.1, scriptul de pornire `OpenDevelop` găsește și un SDK .NET care nu se află în `PATH`, de exemplu în `~/.dotnet`. Dacă nu găsește niciun runtime .NET 11, spune ce trebuie instalat.

Casetele de dialog care deschid sau salvează fișiere și foldere folosesc `zenity` sau `kdialog`. Dacă nu este instalat niciunul, nu apare nicio astfel de casetă de dialog. Pe Ubuntu, instalați unul cu `sudo apt install zenity`.

## Alegeți SDK-ul .NET {#choose-the-net-sdk}

OpenDevelop compilează, depanează și testează proiectele dumneavoastră cu SDK-ul selectat în **Instrumente > Opțiuni > General > .NET SDK**. Implicit este SDK-ul instalat pentru întregul sistem.

Pagina listează SDK-urile pe care le găsește OpenDevelop, până la SDK-ul .NET 11. Pentru a folosi altul, de exemplu un SDK mai nou sau unul pe care l-ați extras într-un folder, alegeți **Adaugă cale personalizată...**.

### Instrumente de compilare în Windows {#build-tools}

În Windows, aceeași pagină are grupul **Instrumente de compilare**. Acesta stabilește ce program compilează proiectele .NET:

- **Compilează proiectele .NET cu .NET CLI**, opțiunea implicită.
- **Compilează proiectele .NET cu MSBuild din Visual Studio**. Restaurarea, compilarea, recompilarea, curățarea și publicarea rulează atunci cu acel program, cu SDK-ul ales mai sus. Publicarea nu a fost încercată cu această opțiune.

Dedesubt alegeți Visual Studio sau Build Tools de folosit: **Automată**, care ia cea mai nouă versiune, una din listă sau un folder pe care îl selectați. [Proiectele C++](cpp-projects.md) și proiectele care fac referire la unul au nevoie întotdeauna de ea, indiferent de alegerea de mai sus. Dacă cea selectată nu mai există, primiți un mesaj. OpenDevelop nu folosește alta în loc. Modificarea se aplică imediat, fără repornire.

Cu MSBuild, rețineți următoarele:

- Proiectele F# au nevoie de compilatorul F#, pe care îl adăugați cu Visual Studio Installer. Fără el, folosiți .NET CLI.
- Dacă Visual Studio este prea vechi pentru SDK-ul ales, OpenDevelop ia din același folder cel mai nou dintre SDK-urile mai vechi pe care acel Visual Studio îl poate folosi și care este suficient de nou pentru proiecte. Dacă nu există niciunul sau `global.json` fixează SDK-ul, un mesaj anunță acest lucru. Acest caz nu a fost încercat.
- Un proiect care folosește OpenAvalon are nevoie de versiunea OpenAvalon livrată cu OpenDevelop 6.0.1 sau de una mai nouă. Versiunile mai vechi nu se compilează cu MSBuild.
- Un proiect cu resurse într-o a doua limbă se poate opri cu `MSB3086`. Consultați [Depanare](troubleshooting.md#al-exe).

## Actualizări {#updates}

**Ajutor > Verifică actualizările** caută o versiune lansată mai nouă. Pentru actualizare, descărcați versiunea nouă și înlocuiți-o pe cea veche. Setările dumneavoastră sunt păstrate într-un folder al contului de utilizator, nu în folderul programului.

::: tip Dacă aveți o versiune candidată a 6.0.0
**Verifică actualizările** oferă cea mai recentă versiune în RC9 și în versiunile ulterioare. În RC8 și în versiunile mai vechi spune că aveți cea mai recentă versiune: descărcați-o dumneavoastră din [pagina cu versiuni lansate](https://github.com/lextudio/OpenDevelop/releases).
:::

Dacă ați instalat OpenDevelop pe Windows cu `OpenDevelop-setup.exe`, rulați-l din nou pentru actualizare. Puteți elimina OpenDevelop din **Setări > Aplicații** în Windows.

## Limba IDE-ului {#language-of-the-ide}

Alegeți limba meniurilor și a ferestrelor în **Instrumente > Opțiuni > General > Limba interfeței**. Pe lângă engleză, există 21 de limbi: chineză (simplificată și tradițională), cehă, neerlandeză, finlandeză, franceză, germană, maghiară, italiană, japoneză, coreeană, norvegiană, poloneză, portugheză (Portugalia și Brazilia), română, rusă, spaniolă (Spania și Mexic), suedeză și turcă.

Începând cu OpenDevelop 6.0.2 puteți folosi și butonul de limbă din capătul din dreapta al rândului de meniu, la stânga de **Conectare** sau de contul dvs. GitHub. Acesta afișează limbile cu propriile nume, cu o bifă la cea curentă, iar alegerea se aplică imediat. Butonul este pentru maus. Cu tastatura, folosiți pagina de opțiuni.

Multe texte sunt traduceri făcute de AI, pe care încă nu le-a citit niciun vorbitor nativ. Spuneți-ne ce este greșit în [problema (issue) pentru limba dumneavoastră](https://github.com/lextudio/OpenDevelop/issues?q=is%3Aissue+label%3Afeature%3Alocalization+%22Translation+feedback%22).

Urmează: [Primul dumneavoastră proiect](first-project.md).
