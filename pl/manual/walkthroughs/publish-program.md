<!-- Wygenerowano z OpenDevelop przez scripts/generate-walkthroughs.mjs. Nie edytuj: zmień tekst w środowisku IDE. -->

# Opublikuj aplikację OpenAvalon

Utwórz pakiet swojego programu, który inni mogą zainstalować.

To jest przewodnik **Opublikuj aplikację OpenAvalon** ze środowiska IDE. Tam **Pomoc > Przewodniki** pokazuje te same kroki i zaznacza te, które już wykonano. Nie ma go w wersji internetowej.

## 1. Otwórz lub utwórz program {#create}

Otwórz swój projekt OpenAvalon albo wybierz Plik > Nowy > Rozwiązanie, a następnie „OpenAvalon WPF Application”.

## 2. Sprawdź, czy działa {#run}

Naciśnij F5 i wypróbuj program. Potem go zamknij.

## 3. Uruchom kreatora {#wizard}

Zaznacz projekt w panelu „Projekty” i naciśnij ten przycisk albo kliknij projekt prawym przyciskiem myszy i wybierz „Publikuj”. Wybierz, co dostaną inni: pakiet .msix powstaje w Windows, .app lub .dmg w macOS, a pakiet .deb w systemach Linux i macOS.

Przycisk w środowisku IDE: **Publikuj**

## 4. Opisz aplikację {#about}

Wpisz nazwę, identyfikator aplikacji i wersję. Identyfikator pozostaje taki sam we wszystkich wersjach, na przykład com.example.myapp. Te wartości są zapisywane w pliku projektu. W przypadku pakietu dla Linuksa wpisz też opiekuna pakietu.

## 5. Zdecyduj o podpisie {#sign}

Podpisany pakiet instaluje się bez ostrzeżenia. Potrzebujesz do tego certyfikatu dla Windows albo Developer ID firmy Apple dla macOS. Podczas wypróbowywania kreatora możesz pominąć podpis.

## 6. Odbierz pakiet {#result}

Ostatnia strona buduje pakiet. „Pokaż w folderze” prowadzi do pliku. Strona pokazuje też polecenie, którego możesz użyć we własnych skryptach.

## 7. Wypróbuj go na innym komputerze {#try}

Zainstaluj pakiet na komputerze bez .NET SDK. Przed ponowną publikacją podnieś numer wersji.

## Więcej informacji {#read-more}

- [Publish a program](../../../manual/publishing.md)
