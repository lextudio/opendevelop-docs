# Pachete NuGet

Un pachet NuGet este o bibliotecă pe care o adăugați la un proiect. OpenDevelop adaugă, actualizează și elimină pachete în fereastra **Gestionează pachetele** și scrie rezultatul în fișierul de proiect.

Acești pași au fost încercați pe macOS cu un proiect Windows Forms și cu sursa de pachete nuget.org.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pentru a urma pașii în IDE, folosiți un ghid pas cu pas: [Folosiți un pachet NuGet](walkthroughs/use-a-package.md).
<!-- /walkthroughs -->

## Adăugați un pachet {#add-a-package}

1. Selectați proiectul în panoul **Proiecte**.
2. Alegeți **Proiect > Gestionează pachetele**. Fereastra se deschide cu fila **Disponibile** și o listă de pachete populare.
3. Tastați un nume în caseta de căutare și apăsați Enter sau alegeți un pachet din listă. Panoul din dreapta arată detaliile pachetului selectat, cum ar fi autorul, versiunea, licența și dependențele.
4. Apăsați **Adaugă** pe rândul pachetului.

![Fereastra Gestionează pachetele cu fila Disponibile](../../manual/images/manage-packages.png)

OpenDevelop adaugă o linie în fișierul de proiect, de exemplu:

```xml
<PackageReference Include="Serilog" Version="4.4.2" />
```

Pachetul este restaurat data viitoare când compilați. **Proiect > Restaurează pachetele** descarcă pachetele la care face referire un proiect fără să compileze. Până atunci, fila **Instalate** spune „Încă nerestaurat” pentru pachet.

**Restaurează pachetele** folosește SDK-ul ales în **Instrumente > Opțiuni > General > .NET SDK**. Nu rulează în [Mod restricționat](workspace-trust.md). Am încercat ambele pe macOS.

## Eliminați sau actualizați un pachet {#remove-or-update-a-package}

Fila **Instalate** listează pachetele proiectului. Apăsați **Elimină** pe un rând pentru a scoate un pachet; linia lui este eliminată din fișierul de proiect. Fila **Actualizări** listează pachetele care au o versiune mai nouă. Era goală în test, așa că actualizarea nu a fost încercată.

Fereastra are mai multe file: **Recente**, **Dependențe**, **Consolidează** și **Pachete centrale**. Nu au fost încercate.

## Pachetele întregii soluții {#solution-packages}

Începând cu 6.0.1, **Gestionează pachetele** funcționează și pe toate proiectele împreună. Selectați soluția în panoul **Proiecte**, faceți clic dreapta pe ea și alegeți **Gestionează pachetele...**. Funcționează pe proiectele în stil SDK. O soluție cu un singur proiect este tratată ca acel proiect.

- **Instalate** are câte un rând pentru fiecare pachet, cu cea mai mare versiune pe care o folosește un proiect. Detaliile listează proiectele și versiunile lor.
- **Actualizări** listează un pachet de îndată ce un proiect a rămas în urmă. **Actualizează tot** actualizează toate proiectele rămase în urmă.
- **Gestionează** de pe un rând listează proiectele, fiecare cu o casetă de selectare. În **Instalate** și **Disponibile**, o bifă înseamnă că proiectul are pachetul: bifați caseta pentru a instala pachetul, debifați-o pentru a-l elimina. Un proiect care are pachetul își păstrează versiunea. Pentru a schimba versiunea, folosiți **Actualizări** sau **Consolidează**. În **Actualizări**, puteți bifa numai proiectele care au o versiune mai veche.

Dacă soluția dumneavoastră își păstrează versiunile în `Directory.Packages.props`, o actualizare modifică versiunea comună. Aceasta se aplică atunci și proiectelor pe care nu le-ați bifat, iar ele sunt restaurate la următoarea compilare. Un proiect cu `VersionOverride` își modifică numai propria versiune. Aceste versiuni apar și în managerul de pachete, în panoul **Proiecte** și în panoul **Proprietăți**.

Un proiect cu mai multe intrări `PackageReference` pentru un singur pachet, de exemplu câte una pentru fiecare platformă țintă, nu este actualizat. Mesajul spune să editați fișierul de proiect. `packages.config` nu este acceptat aici.

## În timpul unei operații {#package-operations}

Începând cu 6.0.1, linia din partea de jos a ferestrei spune ce se întâmplă, iar deasupra ei se află o bară de progres. Ea numește fiecare modificare și numărul acesteia, de exemplu **Se actualizează Serilog la 4.4.2 în Lib (2 din 4)**. Mai întâi sunt modificate toate proiectele, apoi sunt restaurate împreună. În timpul restaurării, linia arată timpul și ultima linie a ieșirii.

Apăsați **Anulează** de lângă linie sau Escape pentru a opri. Ce este restaurat până atunci rămâne, iar restul revine la starea anterioară. Închiderea ferestrei nu anulează operația.

Dacă un proiect nu poate fi restaurat, fișierul lui revine la starea de dinainte, ca în Visual Studio. Celelalte proiecte rămân modificate. În `Directory.Packages.props`, versiunile pe care le folosește proiectul eșuat revin la valorile anterioare, pentru toate proiectele. OpenDevelop nu suprascrie un fișier care are alte modificări, iar mesajul spune acest lucru.

## Surse de pachete {#package-sources}

Lista derulantă de deasupra casetei de căutare alege unde caută. Lista este cea din **Instrumente > Opțiuni > Gestionarea pachetelor > Surse de pachete**. Bifați **Include versiunile preliminare** pentru a vedea versiunile preliminare; acest lucru nu a fost încercat.

## Verificarea semnăturilor {#signatures}

NuGet verifică semnătura unui pachet înainte de a-l instala. Când această verificare eșuează pe calculator, deși pachetul este bun, o puteți dezactiva, pe macOS și Linux: bifați **Nu verifica semnăturile pachetelor NuGet** în **Instrumente > Opțiuni > Gestionarea pachetelor > General**. Fără verificare, nimeni nu observă un pachet falsificat sau modificat, așa că lăsați-o activă dacă nu aveți nevoie de altceva. Pe Windows, NuGet verifică întotdeauna. Nu am încercat această opțiune.

## Consola de gestionare a pachetelor {#the-package-manager-console}

**Vizualizare > Consola de gestionare a pachetelor** deschide o filă a panoului **Terminal** numită „Package Manager Console” cu numele proiectului. S-a deschis și a arătat un prompt gol. Ce acceptă nu a fost încercat.
