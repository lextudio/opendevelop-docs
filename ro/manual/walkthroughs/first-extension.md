<!-- Generat din OpenDevelop de scripts/generate-walkthroughs.mjs. Nu editați: modificați textul în IDE. -->

# Scrieți un supliment simplu

Adăugați o comandă proprie în meniul „Instrumente” din OpenDevelop.

Acesta este ghidul pas cu pas **Scrieți un supliment simplu** din IDE. Acolo, **Ajutor > Ghiduri pas cu pas** afișează aceiași pași și îi bifează pe cei făcuți. Nu există în versiunea web.

## 1. Creați proiectul suplimentului {#create}

Alegeți „OpenDevelop Extension”, introduceți un nume și creați soluția.

Buton în IDE: **Soluție nouă**

## 2. Priviți comanda {#look}

Deschideți HelloCommand.cs din panoul „Proiecte”. \[Contribution\] îi spune compilării că această clasă adaugă ceva la IDE. CommandConfiguration conține numele comenzii și meniul ei. ExecuteCommandAsync rulează când utilizatorul alege comanda.

## 3. Schimbați mesajul {#change}

În ExecuteCommandAsync, înlocuiți "Hello from" cu un text propriu.

## 4. Încercați suplimentul {#run}

Apăsați F5. Pornește un al doilea OpenDevelop, cu suplimentul dumneavoastră și cu setări proprii. Alegeți comanda din meniul lui, „Instrumente”.

Buton în IDE: **Pornește depanarea**

## 5. Depanați suplimentul {#breakpoint}

Faceți clic pe marginea din stânga liniei care începe cu "string document" pentru a pune un punct de întrerupere și alegeți din nou comanda în al doilea OpenDevelop. Primul arată unde s-a oprit.

## 6. Mergeți mai departe {#more}

Ghidul arată cum să adăugați ferestre de instrumente, opțiuni, funcții ale editorului și texte în mai multe limbi și cum să vă publicați suplimentul.

[Deschide ghidul](../../../extensibility/getting-started.md)
