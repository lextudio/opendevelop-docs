<!-- Generat din OpenDevelop de scripts/generate-walkthroughs.mjs. Nu editați: modificați textul în IDE. -->

# Publicați o aplicație OpenAvalon

Faceți un pachet al programului pe care alții îl pot instala.

Acesta este ghidul pas cu pas **Publicați o aplicație OpenAvalon** din IDE. Acolo, **Asistență > Ghiduri pas cu pas** afișează aceiași pași și îi bifează pe cei făcuți. Nu există în versiunea web.

## 1. Deschideți sau creați programul {#create}

Deschideți proiectul OpenAvalon sau alegeți Fișier > Nou > Soluție și apoi „OpenAvalon WPF Application”.

## 2. Verificați că funcționează {#run}

Apăsați F5 și încercați programul. Apoi închideți-l.

## 3. Porniți expertul {#wizard}

Selectați proiectul în panoul „Proiecte” și apăsați acest buton sau faceți clic dreapta pe proiect și alegeți „Publică”. Alegeți ce primesc ceilalți: un pachet .msix se face pe Windows, un .app sau .dmg pe macOS, un pachet .deb pe Linux și macOS.

Buton în IDE: **Publică**

## 4. Descrieți aplicația {#about}

Introduceți numele, ID-ul aplicației și versiunea. ID-ul rămâne același pentru toate versiunile, de exemplu com.example.myapp. Aceste valori se salvează în fișierul de proiect. Pentru un pachet Linux, introduceți și responsabilul pachetului.

## 5. Hotărâți asupra semnăturii {#sign}

Un pachet semnat se instalează fără avertisment. Pentru aceasta aveți nevoie de un certificat pentru Windows sau de un Developer ID de la Apple pentru macOS. Puteți omite semnătura cât timp încercați expertul.

## 6. Obțineți pachetul {#result}

Ultima pagină construiește pachetul. „Afișează în folder” duce la fișier. Pagina arată și comanda, pe care o puteți folosi în propriile scripturi.

## 7. Încercați-l pe alt computer {#try}

Instalați pachetul pe un computer fără .NET SDK. Înainte de a publica din nou, măriți versiunea.

## Mai multe informații {#read-more}

- [Publish a program](../../../manual/publishing.md)
