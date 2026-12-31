---
title: Prezentare de aplicații OpenAvalon
description: Aplicații reale construite cu OpenAvalon, distribuția open source a WPF și Windows Forms, cum ar fi un IDE și un designer de fluxuri de lucru.
---

# Prezentare de aplicații OpenAvalon

Aceste aplicații folosesc OpenAvalon. Ambele au început ca programe WPF pentru Windows și ambele sunt open source, așa că puteți citi cum au făcut-o.

| Aplicație | Ce este | Înainte | Cu OpenAvalon |
|---|---|---|---|
| [OpenDevelop](#opendevelop) | Un IDE pentru C# și .NET | SharpDevelop, pentru Windows | Windows, macOS și Linux |
| [Rehosted Workflow Designer](#rehosted-workflow-designer) | Un designer de fluxuri de lucru | .NET Framework 4.5.2, pentru Windows | .NET 10, pentru Linux, macOS și Windows |

## OpenDevelop {#opendevelop}

[OpenDevelop](/ro/) este IDE-ul care continuă SharpDevelop, dezvoltat de LeXtudio. SharpDevelop rula numai pe Windows. Cu OpenAvalon, același tip de interfață WPF rulează pe Windows, macOS și Linux: andocare, editor de cod, designere, depanator, terminal și multe ferestre de instrumente.

![OpenDevelop cu designerul lui WPF](../../manual/images/designer.png)

Este și cel mai mare test al OpenAvalon: [propriile lui teste pornesc IDE-ul real și îl controlează](../ui-framework/openavalon.md#used-every-day-by-a-large-program).

[Funcții](../features/README.md) · [Cod sursă](https://github.com/lextudio/OpenDevelop)

## Rehosted Workflow Designer {#rehosted-workflow-designer}

[Rehosted Workflow Designer](https://github.com/orosandrei/Rehosted-Workflow-Designer) de Andrei Oros arată cum să puneți un designer pentru Windows Workflow Foundation în propria aplicație. Originalul din 2014 are nevoie de .NET Framework și Windows. În decembrie 2026, autorul l-a mutat pe .NET 10 și OpenAvalon, cu [CoreWF](https://github.com/UiPath/CoreWF) ca runtime de fluxuri de lucru.

![Rehosted Workflow Designer, oprit la un punct de întrerupere într-o diagramă de flux](/openavalon/showcase/rehosted-workflow-designer.png)

*Imagine: Andrei Oros, din depozitul proiectului, [licența MIT](https://github.com/orosandrei/Rehosted-Workflow-Designer/blob/master-crossplatform/License.txt).*

- **Mai mult decât înainte:** noua versiune poate depana un flux de lucru, cu puncte de întrerupere, pași unici și o stivă de apeluri. Originalul nu putea.
- **Open source ajută:** designerul de fluxuri de lucru propriu al Microsoft nu a fost portat niciodată. Acesta se bazează pe designerul din [suplimentele OpenDevelop](https://github.com/lextudio/opendevelop-addins).
- **Unde rulează:** Linux, macOS și Windows, după cum spune autorul în descrierea proiectului.

[Cod sursă](https://github.com/orosandrei/Rehosted-Workflow-Designer) · [Ce s-a schimbat față de versiunea Windows](https://github.com/orosandrei/Rehosted-Workflow-Designer#differences-from-master-windows)

## Arătați-vă aplicația {#show-your-application}

Folosiți OpenAvalon sau mutați un program pe el? Sunt binevenite pull request-urile care adaugă mai multe aplicații pe această pagină, și pentru lucrări încă neterminate.

Editați [această pagină](https://github.com/lextudio/opendevelop-docs/blob/master/openavalon/showcase.md) în [depozitul documentației](https://github.com/lextudio/opendevelop-docs) și spuneți:

- ce este aplicația, cu un link către ea
- pe ce rula înainte și pe ce sisteme ați încercat-o cu OpenAvalon
- ce nu funcționează încă, dacă știți ceva

Puteți adăuga o imagine pe care o putem arăta, în `public/openavalon/showcase/`. Engleza este suficientă; noi traducem textul în chineză.

Dacă preferați să nu faceți un pull request, [deschideți o problemă (issue)](https://github.com/lextudio/openavalon/issues) cu aceleași informații.

Pentru a aduce un program WPF propriu, începeți cu [Migrarea unui program WPF sau Windows Forms](../ui-framework/migrating.md).
