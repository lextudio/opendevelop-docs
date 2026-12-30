<!-- Wygenerowano z OpenDevelop przez scripts/generate-walkthroughs.mjs. Nie edytuj: zmień tekst w środowisku IDE. -->

# Napisz prosty dodatek

Dodaj własne polecenie do menu „Narzędzia” w OpenDevelop.

To jest przewodnik **Napisz prosty dodatek** ze środowiska IDE. Tam **Pomoc > Przewodniki** pokazuje te same kroki i zaznacza te, które już wykonano. Nie ma go w wersji internetowej.

## 1. Utwórz projekt dodatku {#create}

Wybierz „OpenDevelop Extension”, podaj nazwę i utwórz rozwiązanie.

Przycisk w środowisku IDE: **Nowe rozwiązanie**

## 2. Przyjrzyj się poleceniu {#look}

Otwórz HelloCommand.cs z panelu „Projekty”. \[Contribution\] informuje kompilację, że klasa dodaje coś do IDE. CommandConfiguration zawiera nazwę polecenia i jego menu. ExecuteCommandAsync działa, gdy użytkownik wybierze polecenie.

## 3. Zmień komunikat {#change}

W ExecuteCommandAsync zastąp "Hello from" własnym tekstem.

## 4. Wypróbuj dodatek {#run}

Naciśnij F5. Uruchomi się drugi OpenDevelop z Twoim dodatkiem i z własnymi ustawieniami. Wybierz swoje polecenie w jego menu „Narzędzia”.

Przycisk w środowisku IDE: **Rozpocznij debugowanie**

## 5. Debuguj dodatek {#breakpoint}

Kliknij margines po lewej stronie wiersza zaczynającego się od "string document", aby ustawić punkt przerwania, i ponownie wybierz swoje polecenie w drugim OpenDevelop. Pierwszy pokaże, gdzie program się zatrzymał.

## 6. Co dalej {#more}

Przewodnik pokazuje, jak dodawać okna narzędzi, opcje, funkcje edytora i teksty w wielu językach oraz jak opublikować dodatek.

[Otwórz przewodnik](../../../extensibility/getting-started.md)
