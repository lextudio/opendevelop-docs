<!-- Wygenerowano z OpenDevelop przez scripts/generate-walkthroughs.mjs. Nie edytuj: zmień tekst w środowisku IDE. -->

# Scalaj gałęzie w Git

Pracuj na dwóch gałęziach, scal je i rozwiąż konflikt.

To jest przewodnik **Scalaj gałęzie w Git** ze środowiska IDE. Tam **Pomoc > Przewodniki** pokazuje te same kroki i zaznacza te, które już wykonano. Nie ma go w wersji internetowej.

## 1. Otwórz repozytorium do ćwiczeń {#open}

Otwórz rozwiązanie w repozytorium Git, w którym możesz próbować różnych rzeczy i w którym wszystkie zmiany są już w commitach. Przewodnik „Przechowuj wersje w Git” pokazuje, jak je utworzyć.

## 2. Utwórz gałąź {#branch}

Kliknij prawym przyciskiem myszy najnowszy commit, wybierz „Utwórz gałąź” i nazwij gałąź idea. OpenDevelop pokazuje w grafie gałąź, na której jesteś.

Przycisk w środowisku IDE: **Otwórz Git Workbench**

## 3. Utwórz commit na gałęzi {#first}

Upewnij się, że jesteś na gałęzi idea: jeśli nie, kliknij dwukrotnie jej nazwę w grafie. Zmień jeden wiersz pliku, zapisz go i utwórz commit w panelu „Zmiany Git”.

Następnie oznacz ten krok jako wykonany.

## 4. Zmień ten sam wiersz na głównej gałęzi {#second}

Kliknij dwukrotnie nazwę głównej gałęzi w grafie. Plik ma znowu stary tekst. Zmień ten sam wiersz w inny sposób, zapisz i utwórz commit.

Następnie oznacz ten krok jako wykonany.

## 5. Scal {#merge}

Kliknij prawym przyciskiem myszy idea w grafie i wybierz „Scal z bieżącą gałęzią”. Obie gałęzie zmieniły ten sam wiersz, więc Git nie może zdecydować, a panel „Zmiany Git” pokazuje konflikt. „Przerwij” przywróciłoby stan sprzed scalania.

Następnie oznacz ten krok jako wykonany.

## 6. Rozwiąż konflikt {#resolve}

Kliknij dwukrotnie plik w panelu „Zmiany Git”. U góry są dwie wersje, a na dole wynik. Wybierz „Lewa”, „Prawa” lub „Obie” albo napisz ten wiersz samodzielnie. Potem wybierz „Oznacz jako rozwiązany”, a w panelu „Zmiany Git” wybierz „Kontynuuj”.

Następnie oznacz ten krok jako wykonany.

## 7. Obejrzyj wynik {#look}

Graf pokazuje, jak obie gałęzie się łączą. Gałąź idea nie jest już potrzebna: kliknij jej nazwę prawym przyciskiem myszy, aby ją usunąć. Twoje commity pozostaną.

Przycisk w środowisku IDE: **Otwórz Git Workbench**

## Więcej informacji {#read-more}

- [Git](../../../manual/git.md)
