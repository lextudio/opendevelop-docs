<!-- Wygenerowano z OpenDevelop przez scripts/generate-walkthroughs.mjs. Nie edytuj: zmień tekst w środowisku IDE. -->

# Opublikuj dodatek

Spakuj swój dodatek, przetestuj pakiet i pozwól innym zainstalować go z GitHuba.

To jest przewodnik **Opublikuj dodatek** ze środowiska IDE. Tam **Pomoc > Przewodniki** pokazuje te same kroki i zaznacza te, które już wykonano. Nie ma go w wersji internetowej.

## 1. Otwórz swój dodatek {#open}

Otwórz rozwiązanie działającego dodatku. Przewodnik „Napisz prosty dodatek” pokazuje, jak go napisać.

## 2. Spakuj go {#pack}

Kliknij projekt prawym przyciskiem myszy, wybierz „Otwórz w terminalu” i wpisz to polecenie:

```bash
dotnet build -c Release -t:PackOdAddin -p:OpenDevelopDistributionBuild=true -p:OpenDevelopAddinReleaseVersion=1.0.0
```

W folderze bin/odaddin jest teraz plik o nazwie projektu z końcówką .odaddin.

Następnie oznacz ten krok jako wykonany.

## 3. Przetestuj pakiet {#test}

Otwórz Narzędzia > Menedżer dodatków, wybierz „Zainstaluj z archiwum” i wskaż plik. Uruchom ponownie OpenDevelop i wypróbuj dodatek tak, jak zrobią to Twoi użytkownicy.

Następnie oznacz ten krok jako wykonany.

## 4. Opublikuj go na GitHubie {#release}

Umieść kod w publicznym repozytorium GitHub. Utwórz tam wydanie z tagiem v1.0.0 i dołącz plik, na stronie internetowej lub za pomocą GitHub CLI:

```bash
gh release create v1.0.0 bin/odaddin/MyExtension.odaddin
```

Tag musi odpowiadać wersji pakietu.

Następnie oznacz ten krok jako wykonany.

## 5. Powiedz innym, jak go zainstalować {#users}

Użytkownicy wpisują Twoje repozytorium w postaci owner/name w Narzędzia > Opcje > Dodatki > Zaufane repozytoria. Menedżer dodatków zaproponuje wtedy Twój dodatek i jego aktualizacje. Dodatek ma wszystkie uprawnienia użytkownika, więc napisz, kim jesteś.

Następnie oznacz ten krok jako wykonany.

## 6. Ucz się dalej {#more}

Przewodnik wymienia zasady dotyczące wersji i inne sposoby publikowania.

[Otwórz przewodnik](../../../extensibility/publishing.md)

## Więcej informacji {#read-more}

- [AddIns](../../../manual/addins.md)
