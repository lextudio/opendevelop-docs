<!-- Generat din OpenDevelop de scripts/generate-walkthroughs.mjs. Nu editați: modificați textul în IDE. -->

# Rulați un program WPF sau Windows Forms pe orice sistem

Treceți un program de la WPF sau Windows Forms de la Microsoft la OpenAvalon. Pentru multe programe, este vorba de o singură linie.

Acesta este ghidul pas cu pas **Rulați un program WPF sau Windows Forms pe orice sistem** din IDE. Acolo, **Ajutor > Ghiduri pas cu pas** afișează aceiași pași și îi bifează pe cei făcuți. Nu există în versiunea web.

## 1. Pregătiți programul {#prepare}

Faceți un commit cu munca de până acum, ca să puteți reveni la ea. Proiectul trebuie să fie în stil SDK și să vizeze .NET 10 sau .NET 11. Dacă programul este mai vechi, actualizați-l întâi pe Windows și verificați că încă funcționează. Apoi marcați acest pas ca terminat.

## 2. Schimbați o linie {#line}

Deschideți soluția. În panoul „Proiecte”, faceți clic dreapta pe proiect și alegeți „Editează fișierul de proiect”. Înlocuiți prima linie cu aceasta, nu schimbați nimic altceva și salvați fișierul:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.244">
```

## 3. Compilați {#build}

Apăsați Ctrl+Shift+B. Prima compilare descarcă OpenAvalon. XAML-ul și codul rămân așa cum sunt. Dacă la compilare apare o eroare, căutați-o în ghidul de la ultimul pas. Apoi marcați acest pas ca terminat.

## 4. Priviți designul {#design}

Deschideți o fereastră sau un formular. Vizualizarea de design îl arată, și pe macOS și Linux. Apoi marcați acest pas ca terminat.

## 5. Rulați programul {#run}

Apăsați F5 și încercați fiecare fereastră. Dacă puteți, încercați programul și pe un al doilea sistem.

Buton în IDE: **Pornește depanarea**

## 6. Mergeți mai departe {#more}

Ghidul arată ce cere mai multă muncă, de exemplu apelurile către Windows însuși și controalele altor companii.

[Deschide ghidul](../../ui-framework/migrating.md)

## Mai multe informații {#read-more}

- [OpenAvalon](../../ui-framework/openavalon.md)
