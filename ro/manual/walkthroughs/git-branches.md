<!-- Generat din OpenDevelop de scripts/generate-walkthroughs.mjs. Nu editați: modificați textul în IDE. -->

# Îmbinați ramuri în Git

Lucrați pe două ramuri, îmbinați-le și rezolvați un conflict.

Acesta este ghidul pas cu pas **Îmbinați ramuri în Git** din IDE. Acolo, **Asistență > Ghiduri pas cu pas** afișează aceiași pași și îi bifează pe cei făcuți. Nu există în versiunea web.

## 1. Deschideți un depozit pentru exersare {#open}

Deschideți o soluție dintr-un depozit Git în care puteți face încercări și în care toate modificările sunt deja în commituri. Ghidul „Păstrați versiuni cu Git” arată cum se creează unul.

## 2. Creați o ramură {#branch}

Faceți clic dreapta pe cel mai nou commit, alegeți „Creează un branch” și dați ramurii numele idea. OpenDevelop arată în graf ramura pe care vă aflați.

Buton în IDE: **Deschide Git Workbench**

## 3. Faceți un commit pe ramură {#first}

Verificați că vă aflați pe ramura idea: dacă nu, faceți dublu clic pe numele ei în graf. Modificați o linie dintr-un fișier, salvați-l și faceți un commit în panoul „Modificări Git”.

Apoi marcați acest pas ca terminat.

## 4. Modificați aceeași linie pe ramura principală {#second}

Faceți dublu clic pe numele ramurii principale în graf. Fișierul are din nou textul vechi. Modificați aceeași linie în alt fel, salvați și faceți un commit.

Apoi marcați acest pas ca terminat.

## 5. Îmbinați ramurile {#merge}

Faceți clic dreapta pe idea în graf și alegeți „Merge în branch-ul curent”. Ambele ramuri au modificat aceeași linie, așa că Git nu poate decide, iar panoul „Modificări Git” arată un conflict. „Abandonează” v-ar duce înapoi unde erați.

Apoi marcați acest pas ca terminat.

## 6. Rezolvați conflictul {#resolve}

Faceți dublu clic pe fișier în panoul „Modificări Git”. Cele două versiuni sunt sus, iar rezultatul este jos. Alegeți „Stânga”, „Dreapta” sau „Ambele” ori scrieți linia chiar dumneavoastră. Apoi alegeți „Marchează ca rezolvat”, iar în panoul „Modificări Git” alegeți „Continuă”.

Apoi marcați acest pas ca terminat.

## 7. Priviți rezultatul {#look}

Graful arată cum se unesc cele două ramuri. Nu mai aveți nevoie de ramura idea: faceți clic dreapta pe numele ei pentru a o șterge. Commiturile rămân.

Buton în IDE: **Deschide Git Workbench**

## Mai multe informații {#read-more}

- [Git](../../../manual/git.md)
