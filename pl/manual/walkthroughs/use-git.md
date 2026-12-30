<!-- Wygenerowano z OpenDevelop przez scripts/generate-walkthroughs.mjs. Nie edytuj: zmień tekst w środowisku IDE. -->

# Przechowuj wersje w Git

Zobacz, co zostało zmienione, utwórz commit i odszukaj go w historii.

To jest przewodnik **Przechowuj wersje w Git** ze środowiska IDE. Tam **Pomoc > Przewodniki** pokazuje te same kroki i zaznacza te, które już wykonano.

## 1. Otwórz repozytorium {#open}

Otwórz rozwiązanie, którego folder jest repozytorium Git. W przypadku nowego rozwiązania najpierw uruchom te polecenia w panelu „Terminal”:

```bash
git init
dotnet new gitignore
```

## 2. Zmień plik {#change}

Zmień kilka wierszy w edytorze i zapisz plik. Margines pokazuje, które wiersze są nowe lub zmienione.

## 3. Obejrzyj zmiany {#changes}

Panel „Zmiany Git” zawiera listę zmienionych plików. Kliknij plik dwukrotnie, aby porównać go z ostatnim commitem.

Przycisk w środowisku IDE: **Pokaż zmiany Git**

## 4. Utwórz commit {#commit}

W panelu „Zmiany Git” przygotuj przyciskiem plus pliki, które do siebie należą. Napisz krótko, co zostało zrobione, i wybierz „Commit”. Następnie oznacz ten krok jako wykonany.

## 5. Obejrzyj historię {#history}

Git Workbench pokazuje wszystkie commity i gałęzie. Zaznacz commit, aby zobaczyć, co zmienił.

Przycisk w środowisku IDE: **Otwórz Git Workbench**

## 6. Pracuj na gałęzi {#branch}

Na gałęzi możesz coś wypróbować bez naruszania głównej wersji. W Git Workbench kliknij prawym przyciskiem najnowszy commit i utwórz gałąź. Aby wrócić do innej gałęzi, kliknij dwukrotnie jej nazwę. Następnie oznacz ten krok jako wykonany.

## Więcej informacji {#read-more}

- [Git](../../../manual/git.md)
