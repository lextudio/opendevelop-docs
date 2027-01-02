# AWS Lambda

Dodatek AWS Lambda pokazuje stan narzędzia wiersza polecenia AWS (`aws`), wymienia Twoje funkcje Lambda i ich dzienniki oraz wdraża projekt w Lambda. Jest interfejsem dla `aws` i `dotnet lambda`: nie zawiera żadnego z nich i nigdy nie prosi o hasło, klucz ani token ani ich nie przechowuje.

> **Nowość, wersja zapoznawcza.** Dodatek jest częścią wydania `v6.0.2` repozytorium [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) i działa z OpenDevelop 6.0.0 i nowszymi. Zainstaluj go z **Menedżera dodatków**, jak opisuje strona [Dodatkowe dodatki](extra-addins.md).

## Czego potrzebujesz najpierw {#what-you-need-first}

- [AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html), zalogowane (na przykład poleceniem `aws sso login`) i z domyślnym regionem. Dodatek szuka `aws` w `PATH` i w zwykłych folderach instalacyjnych.
- Do wdrażania globalne narzędzie **Amazon.Lambda.Tools** (`dotnet tool install -g Amazon.Lambda.Tools`), istniejąca rola IAM dla funkcji oraz projekt otwarty jako zaufany folder. Lambda to usługa płatna, nawet gdy użycie mieści się w bezpłatnym limicie.

## Wskaż OpenDevelop, gdzie jest aws {#tell-opendevelop-where-aws-is}

Jeśli `aws` zainstalowano tam, gdzie dodatek nie szuka, wskaż go w obszarze **Narzędzia > Opcje > Narzędzia > AWS Lambda**. Strona pokazuje, co znajduje wyszukiwanie automatyczne. Wskazany plik jest używany jako jedyny: jeśli nie istnieje, okno o tym informuje.

## Przeglądanie funkcji {#look-at-your-functions}

1. Wybierz polecenie **Narzędzia > AWS Lambda...**. Okno pokazuje wersję `aws`, konto, region i to, jako kto masz zalogowaną sesję.
2. Jeśli nie ma tożsamości, wybierz **Zaloguj się (SSO)...**. Uruchamia to `aws sso login` w panelu **Terminal**.
3. Lista pokazuje funkcje Lambda w regionie. Zaznacz jedną, aby zobaczyć jej środowisko uruchomieniowe, stan, pamięć i ARN, użyj **Dzienniki**, aby wypisać ostatnią godzinę dziennika w oknie **Dane wyjściowe**, albo **Kopiuj ARN**.

Gdy `aws` zgłasza błąd, na przykład brak uprawnień, okno pokazuje jego komunikat na dole.

## Wdrażanie projektu {#deploy-a-project}

Zaznacz projekt w panelu **Projekty** i wybierz polecenie **Narzędzia > Wdróż w Lambda...**. Dodatek pyta o nazwę funkcji, region i **nazwę** roli IAM (nie jej ARN), pokazuje dokładne polecenie `dotnet lambda deploy-function` oraz konto, którego użyje, i po potwierdzeniu uruchamia je w panelu **Terminal**. Dodatek nie tworzy roli i nie widzi wyniku: potem wybierz **Odśwież**.

## Co wypróbowano {#what-was-tried}

Okno, listę funkcji, dzienniki i wiersz błędu wypróbowano w OpenDevelop 6.0 w systemie macOS z zastępnikiem `aws`, który daje stałe odpowiedzi. Danych wyjściowych prawdziwego `aws` i `dotnet lambda` **nie** sprawdzono: nie były zainstalowane na komputerze, więc ich przetwarzanie opiera się na dokumentacji AWS. **Wdróż w Lambda...** nie uruchomiono z AWS. Systemów Windows i Linux nie wypróbowano.
