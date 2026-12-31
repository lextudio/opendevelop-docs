<!-- Generat din OpenDevelop de scripts/generate-walkthroughs.mjs. Nu editați: modificați textul în IDE. -->

# Deschideți un proiect pe care îl aveți deja

Aduceți o soluție sau un folder din alt editor, apoi compilați și rulați.

Acesta este ghidul pas cu pas **Deschideți un proiect pe care îl aveți deja** din IDE. Acolo, **Ajutor > Ghiduri pas cu pas** afișează aceiași pași și îi bifează pe cei făcuți. Nu există în versiunea web.

## 1. Deschideți proiectul {#open}

Alegeți o soluție (.sln sau .slnx) sau un fișier de proiect. OpenDevelop lucrează cu proiecte în stil SDK: prima lor linie indică un Sdk. Proiectele mai vechi trebuie întâi convertite.

Buton în IDE: **Deschide proiect/soluție**

## 2. Hotărâți dacă aveți încredere în el {#trust}

Compilarea unui proiect poate rula cod din folderul lui, așa că OpenDevelop întreabă întâi. Alegeți „Acordă încredere folderului” dacă știți de unde vine codul. În „Mod restricționat” puteți citi și edita, dar nu puteți compila sau rula. Din „Instrumente > Încredere în spațiul de lucru” vă puteți schimba decizia. Apoi marcați acest pas ca terminat.

## 3. Compilați {#build}

Apăsați F8. Dacă ceva este greșit, apare în panoul „Lista erorilor”; faceți dublu clic pe o intrare pentru a merge la locul respectiv. Dacă .NET SDK lipsește sau nu este cel potrivit, alegeți altul în „Instrumente > Opțiuni > .NET SDK”. Apoi marcați acest pas ca terminat.

## 4. Rulați-l {#run}

Dacă soluția are mai multe programe, faceți clic dreapta pe cel care trebuie pornit, în panoul „Proiecte”, și alegeți „Setează ca proiect de pornire”. Apoi apăsați F5.

Buton în IDE: **Pornește depanarea**

## 5. Sau deschideți un folder {#folder}

„Fișier > Deschide > Deschide folderul” deschide un folder fără soluție, ca în alte editoare. Panoul „Proiecte” îi arată fișierele, iar un program Node.js sau o pagină web din .vscode/launch.json poate fi pornită. Apoi marcați acest pas ca terminat.

## 6. Mergeți mai departe {#more}

Manualul spune mai multe despre soluții, foldere și proiecte mai vechi.

[Deschide manualul](../projects.md)

## Mai multe informații {#read-more}

- [Primul dumneavoastră proiect](../first-project.md)
- [Why OpenDevelop asks whether you trust a folder](../../../manual/workspace-trust.md)
- [The .NET runtime and the .NET SDK](../../../manual/dotnet-sdks.md)
