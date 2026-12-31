---
title: OpenAvalons exempelgalleri
description: Riktiga program byggda med OpenAvalon, distributionen med öppen källkod av WPF och Windows Forms, till exempel en utvecklingsmiljö och en arbetsflödesdesigner.
---

# OpenAvalons exempelgalleri

Dessa program använder OpenAvalon. Båda började som WPF-program för Windows, och båda har öppen källkod, så du kan läsa hur de gjorde.

| Program | Vad det är | Före | Med OpenAvalon |
|---|---|---|---|
| [OpenDevelop](#opendevelop) | En utvecklingsmiljö för C# och .NET | SharpDevelop, för Windows | Windows, macOS och Linux |
| [Rehosted Workflow Designer](#rehosted-workflow-designer) | En designer för arbetsflöden | .NET Framework 4.5.2, för Windows | .NET 10, för Linux, macOS och Windows |

## OpenDevelop {#opendevelop}

[OpenDevelop](/sv/) är utvecklingsmiljön som för SharpDevelop vidare, utvecklad av LeXtudio. SharpDevelop kördes bara på Windows. Med OpenAvalon körs samma slags WPF-gränssnitt på Windows, macOS och Linux: dockning, kodredigerare, designers, felsökare, terminal och många verktygsfönster.

![OpenDevelop med dess WPF-designer](../../manual/images/designer.png)

Det är också det största testet av OpenAvalon: [dess egna tester startar den riktiga utvecklingsmiljön och styr den](../ui-framework/openavalon.md#used-every-day-by-a-large-program).

[Funktioner](../features/README.md) · [Källkod](https://github.com/lextudio/OpenDevelop)

## Rehosted Workflow Designer {#rehosted-workflow-designer}

[Rehosted Workflow Designer](https://github.com/orosandrei/Rehosted-Workflow-Designer) av Andrei Oros visar hur man lägger in en designer för Windows Workflow Foundation i sitt eget program. Originalet från 2014 kräver .NET Framework och Windows. I december 2026 flyttade upphovspersonen det till .NET 10 och OpenAvalon, med [CoreWF](https://github.com/UiPath/CoreWF) som körmiljö för arbetsflöden.

![Rehosted Workflow Designer, stoppad vid en brytpunkt i ett flödesschema](/openavalon/showcase/rehosted-workflow-designer.png)

*Bild: Andrei Oros, från projektets lagringsplats, [MIT-licensen](https://github.com/orosandrei/Rehosted-Workflow-Designer/blob/master-crossplatform/License.txt).*

- **Mer än förut:** den nya versionen kan felsöka ett arbetsflöde, med brytpunkter, stegning och en anropsstack. Det kunde inte originalet.
- **Öppen källkod hjälper:** Microsofts egen arbetsflödesdesigner portades aldrig. Den här bygger på designern i [OpenDevelops tillägg](https://github.com/lextudio/opendevelop-addins).
- **Var den körs:** Linux, macOS och Windows, enligt upphovspersonens beskrivning av projektet.

[Källkod](https://github.com/orosandrei/Rehosted-Workflow-Designer) · [Vad som har ändrats jämfört med Windows-versionen](https://github.com/orosandrei/Rehosted-Workflow-Designer#differences-from-master-windows)

## Visa upp ditt program {#show-your-application}

Använder du OpenAvalon, eller håller du på att flytta ett program till det? Pull requests som lägger till fler program på den här sidan är välkomna, även för arbete som inte är färdigt ännu.

Redigera [den här sidan](https://github.com/lextudio/opendevelop-docs/blob/master/openavalon/showcase.md) i [dokumentationens lagringsplats](https://github.com/lextudio/opendevelop-docs) och berätta:

- vad programmet är, med en länk till det
- vad det kördes på förut, och på vilka system du har provat det med OpenAvalon
- vad som inte fungerar ännu, om du vet något

Du kan lägga till en bild som vi får visa, i `public/openavalon/showcase/`. Engelska räcker; vi översätter texten till kinesiska.

Om du hellre inte vill göra en pull request kan du [öppna ett ärende](https://github.com/lextudio/openavalon/issues) med samma information.

För att ta över ett eget WPF-program börjar du med [Migrera ett WPF- eller Windows Forms-program](../ui-framework/migrating.md).
