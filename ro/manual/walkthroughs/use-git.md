<!-- Generat din OpenDevelop de scripts/generate-walkthroughs.mjs. Nu editați: modificați textul în IDE. -->

# Păstrați versiuni cu Git

Vedeți ce ați modificat, faceți un commit și regăsiți-l în istoric.

Acesta este ghidul pas cu pas **Păstrați versiuni cu Git** din IDE. Acolo, **Asistență > Ghiduri pas cu pas** afișează aceiași pași și îi bifează pe cei făcuți.

## 1. Deschideți un depozit {#open}

Deschideți o soluție al cărei folder este un depozit Git. Pentru o soluție nouă, rulați întâi aceste comenzi în panoul „Terminal”:

```bash
git init
dotnet new gitignore
```

## 2. Modificați un fișier {#change}

Modificați câteva linii în editor și salvați fișierul. Marginea arată ce linii sunt noi sau modificate.

## 3. Priviți modificările {#changes}

Panoul „Modificări Git” listează fișierele modificate. Faceți dublu clic pe unul pentru a-l compara cu ultimul commit.

Buton în IDE: **Arată modificările Git**

## 4. Faceți un commit {#commit}

În panoul „Modificări Git”, pregătiți cu butonul plus fișierele care merg împreună. Scrieți pe scurt ce ați făcut și alegeți „Commit”. Apoi marcați acest pas ca terminat.

## 5. Vedeți istoricul {#history}

Git Workbench arată toate commiturile și ramurile. Selectați un commit pentru a vedea ce a modificat.

Buton în IDE: **Deschide Git Workbench**

## 6. Lucrați pe o ramură {#branch}

Pe o ramură puteți încerca ceva fără să atingeți versiunea principală. În Git Workbench, faceți clic dreapta pe cel mai nou commit și creați o ramură. Pentru a reveni la altă ramură, faceți dublu clic pe numele ei. Apoi marcați acest pas ca terminat.

## Mai multe informații {#read-more}

- [Git](../../../manual/git.md)
