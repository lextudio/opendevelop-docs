---
title: 'Instrumente OpenDevelop: aplicații independente construite pe IDE'
description: OpenWharf, OpenDecompile și OpenProbe sunt aplicații cu un singur scop care rulează o extensie OpenDevelop fără IDE. Această pagină spune ce este fiecare și în ce stare este.
---

# Instrumente independente {#standalone-tools}

OpenWharf, OpenDecompile și OpenProbe sunt mici aplicații, fiecare pentru o singură sarcină. Fiecare este un supliment OpenDevelop care se încarcă și în IDE, pornit de sine stătător, cu nume și pictogramă proprii și numai cu ferestrele de care are nevoie. Nu aveți nevoie de IDE, iar aplicațiile nu partajează setări cu el.

| Aplicație | Ce face |
|---|---|
| [OpenWharf](openwharf.md) | Gestionează containere, imagini, volume și rețele și editează fișiere Dockerfile și Compose |
| [OpenDecompile](opendecompile.md) | Deschide ansambluri .NET și le citește ca C#, ca în ILSpy |
| [OpenProbe](openprobe.md) | Face profilarea unui program .NET, ia instantanee ale heap-ului și dumpuri de memorie și deschide capturi |

## Starea acestor aplicații {#state-of-these-apps}

Aceste aplicații sunt noi și le-am rulat numai local:

- Au fost compilate și încercate numai pe macOS cu Apple silicon. Windows și Linux nu au fost încercate.
- Nicio lansare nu le compilează încă și nu există nimic de descărcat. Această pagină o va spune când se va schimba.
- O compilare are aproximativ 180 până la 200 MB despachetată, deoarece fiecare aplicație își aduce propriul runtime .NET. Împachetată, are aproximativ 50 MB.

Aceleași funcții sunt în OpenDevelop 6.0, ca suplimente. Paginile [Evidențierea și completarea Dockerfile](../manual/dockerfile.md), [OpenDevelop ca înlocuitor pentru ILSpy](../manual/ilspy.md) și [Suplimente adiționale](../manual/extra-addins.md) le descriu acolo.

## Cum sunt făcute {#how-they-are-made}

O aplicație de acest fel este fereastra OpenDevelop și încărcătorul de suplimente cu un fișier de produs, care numește aplicația, pictograma și părțile IDE-ului pe care le arată. Funcțiile provin din extensie, aceeași pe care o încarcă IDE-ul. Proiectarea este în [keystone-shell.md](https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/keystone-shell.md) și este experimentală. Caseta Despre a fiecărei aplicații numește OpenDevelop drept gazdă.
