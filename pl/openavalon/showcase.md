---
title: Przykłady zastosowań OpenAvalon
description: Prawdziwe aplikacje zbudowane z OpenAvalon, dystrybucją WPF i Windows Forms z otwartym kodem źródłowym, takie jak środowisko IDE i projektant przepływów pracy.
---

# Przykłady zastosowań OpenAvalon

Te aplikacje używają OpenAvalon. Obie zaczęły jako programy WPF dla Windows i obie są open source, więc można przeczytać, jak to zrobiły.

| Aplikacja | Czym jest | Przedtem | Z OpenAvalon |
|---|---|---|---|
| [OpenDevelop](#opendevelop) | Środowisko IDE dla C# i .NET | SharpDevelop, dla Windows | Windows, macOS i Linux |
| [Rehosted Workflow Designer](#rehosted-workflow-designer) | Projektant przepływów pracy | .NET Framework 4.5.2, dla Windows | .NET 10, dla Linux, macOS i Windows |

## OpenDevelop {#opendevelop}

[OpenDevelop](/pl/) to środowisko IDE będące kontynuacją SharpDevelop, rozwijane przez LeXtudio. SharpDevelop działał tylko w Windows. Dzięki OpenAvalon ten sam rodzaj interfejsu WPF działa w Windows, macOS i Linux: dokowanie, edytor kodu, projektanci, debuger, terminal i wiele okien narzędziowych.

![OpenDevelop z projektantem WPF](../../manual/images/designer.png)

Jest to też największy test OpenAvalon: [jego własne testy uruchamiają prawdziwe środowisko IDE i nim sterują](../ui-framework/openavalon.md#used-every-day-by-a-large-program).

[Funkcje](../features/README.md) · [Kod źródłowy](https://github.com/lextudio/OpenDevelop)

## Rehosted Workflow Designer {#rehosted-workflow-designer}

[Rehosted Workflow Designer](https://github.com/orosandrei/Rehosted-Workflow-Designer) autorstwa Andreia Orosa pokazuje, jak umieścić projektanta Windows Workflow Foundation we własnej aplikacji. Oryginał z 2014 roku wymaga .NET Framework i Windows. W grudniu 2026 roku jego autor przeniósł go na .NET 10 i OpenAvalon, z [CoreWF](https://github.com/UiPath/CoreWF) jako środowiskiem uruchomieniowym przepływów pracy.

![Rehosted Workflow Designer zatrzymany w punkcie przerwania w schemacie blokowym](/openavalon/showcase/rehosted-workflow-designer.png)

*Zdjęcie: Andrei Oros, z repozytorium projektu, [licencja MIT](https://github.com/orosandrei/Rehosted-Workflow-Designer/blob/master-crossplatform/License.txt).*

- **Więcej niż przedtem:** nowa wersja potrafi debugować przepływ pracy, z punktami przerwania, pojedynczymi krokami i stosem wywołań. Oryginał tego nie potrafił.
- **Open source pomaga:** własnego projektanta przepływów pracy Microsoft nigdy nie przeniesiono. Ten opiera się na projektancie z [dodatków OpenDevelop](https://github.com/lextudio/opendevelop-addins).
- **Gdzie działa:** Linux, macOS i Windows, jak mówi autor w opisie projektu.

[Kod źródłowy](https://github.com/orosandrei/Rehosted-Workflow-Designer) · [Co zmieniło się względem wersji Windows](https://github.com/orosandrei/Rehosted-Workflow-Designer#differences-from-master-windows)

## Pokaż swoją aplikację {#show-your-application}

Używasz OpenAvalon lub przenosisz na niego program? Mile widziane są pull requesty dodające kolejne aplikacje do tej strony, także dla prac jeszcze nieukończonych.

Edytuj [tę stronę](https://github.com/lextudio/opendevelop-docs/blob/master/openavalon/showcase.md) w [repozytorium dokumentacji](https://github.com/lextudio/opendevelop-docs) i napisz:

- czym jest aplikacja, z linkiem do niej
- na czym działała przedtem i na których systemach wypróbowałeś ją z OpenAvalon
- co jeszcze nie działa, jeśli o czymś wiesz

Możesz dodać zdjęcie, które wolno nam pokazać, w `public/openavalon/showcase/`. Wystarczy angielski; tekst przetłumaczymy na chiński.

Jeśli wolisz nie tworzyć pull requesta, [otwórz zgłoszenie](https://github.com/lextudio/openavalon/issues) z tymi samymi informacjami.

Aby przenieść własny program WPF, zacznij od [Migrowania programu WPF lub Windows Forms](../ui-framework/migrating.md).
