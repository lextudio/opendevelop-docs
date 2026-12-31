# Testarea unitară

Panoul **Teste unitare** găsește testele din soluție, le rulează și arată care au trecut. Este în stânga, lângă panoul **Proiecte**. Dacă nu este vizibil, deschideți-l din meniul **Vizualizare**.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pentru a urma pașii în IDE, folosiți un ghid pas cu pas: [Testați codul](walkthroughs/unit-tests.md).
<!-- /walkthroughs -->

## Folosiți Microsoft.Testing.Platform {#microsoft-testing-platform}

Panoul rulează testele prin [Microsoft.Testing.Platform](https://learn.microsoft.com/dotnet/core/testing/microsoft-testing-platform-intro), rulatorul de teste integrat în proiectul de test însuși. Vechiul rulator VSTest nu este acceptat. Aceasta are o consecință pentru șabloanele de proiect: șabloanele **xUnit Test Project**, **MSTest Test Project** și **NUnit Test Project** ale SDK-ului .NET 10 creează proiecte VSTest. Panoul le listează testele din codul sursă, dar nu le poate rula și spune acest lucru, cu un link către această secțiune.

### Un proiect nou {#a-new-project}

Șabloanele SDK-urilor .NET mai noi pot oferi rulatorul potrivit ca opțiune în fereastra Proiect Nou, cum ar fi o alegere xUnit v3 sau o opțiune de rulator de teste pentru MSTest și NUnit. Alegeți-l acolo. Șabloanele .NET 10 nu au o astfel de opțiune pentru xUnit și NUnit, așa că modificați fișierul de proiect după ce creați proiectul.

### Un proiect VSTest existent {#an-existing-vstest-project}

Modificați fișierul de proiect, după cum urmează, și setați `OutputType` la `Exe` în toate cele trei cazuri:

- **xUnit:** faceți referire la `xunit.v3` în loc de `xunit` și setați `UseMicrosoftTestingPlatformRunner` la `true`. Eliminați referințele `Microsoft.NET.Test.Sdk` și `xunit.runner.visualstudio`.
- **MSTest:** setați `EnableMSTestRunner` la `true`.
- **NUnit:** setați `EnableNUnitRunner` la `true`.

Apoi compilați soluția. Panoul preia proiectul după compilare.

În OpenDevelop 6.0.0 și versiunile anterioare, panoul nu vede modificarea până când închideți soluția și o deschideți din nou.

## Rulați testele {#run-tests}

![Panoul Teste unitare după o rulare reușită](../../manual/images/unit-tests.png)

Compilați mai întâi soluția, deoarece panoul listează testele ultimei compilări. Apoi folosiți meniul **Analiză > Test**:

| Pentru a face asta | Comandă |
|---|---|
| Rulează toate testele din soluție | **Analiză > Test > Rulează toate testele** |
| Rulează testele unui proiect | **Analiză > Test > Rulează testele din proiectul curent** |
| Oprește o rulare | **Analiză > Test > Oprește testele** |

Aceleași comenzi sunt în bara de instrumente a panoului. Pentru a rula numai unele teste, faceți clic dreapta pe un proiect, o clasă sau un test în panou și alegeți **Rulează testele**.

Un cerc verde este un test care a trecut, iar unul roșu un test care a eșuat. Linia din partea de jos a panoului le numără. Panoul **Ieșire**, în categoria lui **Teste unitare**, are textul rulării, cu o linie pentru fiecare test.

## Depanați un test {#debug-a-test}

Faceți clic dreapta pe un test în panou și alegeți **Rulează cu depanatorul**. Depanatorul se oprește la punctele de întrerupere setate, ca la un program, și la linia testului unde o aserțiune eșuează. Consultați [Depanarea](debugging.md).

## Mergeți la un test {#go-to-a-test}

Faceți clic dreapta pe un test în panou și alegeți **Mergi la definiție** pentru a-i deschide codul sursă.

## Opțiuni {#options}

**Instrumente > Opțiuni > Instrumente > Teste unitare** are opțiunile panoului.
