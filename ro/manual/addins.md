# Suplimente

Suplimentele adaugă funcții la OpenDevelop, cum ar fi un designer sau un limbaj. OpenDevelop vine cu multe. **Managerul de suplimente** instalează altele și le poate, de asemenea, actualiza și elimina.

Deschideți-l cu **Instrumente > Managerul de suplimente**.

![Managerul de suplimente](../../manual/images/addin-manager.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pentru a urma pașii în IDE, folosiți un ghid pas cu pas: [Publicați un supliment](walkthroughs/publish-extension.md).
<!-- /walkthroughs -->

## Listele {#the-lists}

Managerul are trei liste:

- **Instalate** arată suplimentele pe care le-ați instalat. Selectați **Arată suplimentele preinstalate** pentru a le vedea și pe cele care vin cu OpenDevelop.
- **Disponibile** arată suplimentele pe care le puteți instala.
- **Actualizări** arată versiunile mai noi ale suplimentelor pe care le aveți.

Tastați în caseta **Căutare** pentru a restrânge o listă.

## Instalați un supliment {#install-an-addin}

Selectați un supliment în **Disponibile** și alegeți **Instalează**. Pentru a instala un supliment dintr-un fișier, alegeți **Instalează din arhivă** și selectați fișierul lui `.odaddin` sau `.addin`. Când deschideți un fișier `.odaddin` cu **Fișier > Deschide > Fișier**, OpenDevelop întreabă și el dacă să îl instaleze; nu am încercat acest lucru. O modificare are efect după ce reporniți OpenDevelop. Un supliment se dezactivează cu **Dezactivează** și se elimină cu **Dezinstalează**.

## De unde vin suplimentele {#where-addins-come-from}

Managerul listează suplimentele care sunt lansate pe GitHub de depozitele în care aveți încredere. OpenDevelop 6.0 are de la început încredere în `lextudio/opendevelop-addins`. Adăugați altele în **Instrumente > Opțiuni > Suplimente > Depozite de încredere**, sub forma `owner/repository`. **Instrumente > Opțiuni > Suplimente > General** are opțiunea de a verifica automat actualizările.

Un supliment rulează în interiorul OpenDevelop cu toate drepturile dumneavoastră, așa că poate face orice puteți face dumneavoastră. Aveți încredere numai în depozitele ai căror autori îi cunoașteți.

Un supliment care nu acceptă sistemul dumneavoastră este refuzat la instalare, cu un mesaj care numește sistemele acceptate.

## Suplimentele din depozitul opendevelop-addins {#addins-from-the-opendevelop-addins-repository}

Depozitul `lextudio/opendevelop-addins` publică suplimentele care nu sunt livrate în pachetul OpenDevelop, cum ar fi un client HTTP, un profiler, acoperirea codului, proiecte C++ și Workflow Designer. Sunt mai puțin stabile și au mai puțin suport decât suplimentele care vin cu OpenDevelop. [Suplimente adiționale (previzualizare)](extra-addins.md) le listează și spune ce s-a observat când au fost încercate.

## Scrieți propriile suplimente {#write-your-own}

Consultați [ghidul de extensibilitate](../extensibility/README.md).
