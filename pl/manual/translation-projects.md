# Tłumaczenie wielu plików razem

Projekt tłumaczeniowy gromadzi wszystkie pliki z tekstami w jednym obszarze roboczym. Widzisz wszystkie teksty danego języka na jednej liście, wraz z plikiem, w którym są, a wszędzie używane są te same terminy. Sam OpenDevelop jest tak tłumaczony. Aby edytować pojedynczy plik, zobacz [Tłumaczenie plików .resx](translator.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Aby wykonywać kroki w środowisku IDE, użyj przewodnika: [Przetłumacz program](walkthroughs/translate-a-program.md).
<!-- /walkthroughs -->

## Tłumaczenie OpenDevelop {#translate-opendevelop}

1. Pobierz kod źródłowy: sklonuj `https://github.com/lextudio/OpenDevelop`.
2. Wybierz **Plik > Otwórz > Projekt/Rozwiązanie** i otwórz w nim `translations/OpenDevelop.transproj`. Nie musisz budować OpenDevelop.
3. Karta wymienia języki i pliki oraz postęp każdego z nich. Jeśli nie otworzy się sama, kliknij projekt w panelu **Projekty** prawym przyciskiem myszy i wybierz **Przetłumacz**.
4. Wybierz **Otwórz** obok swojego języka.
5. Sprawdź swoje imię i nazwisko nad listą, w polu z obrazkiem osoby. Pochodzi z Twojego konta GitHub, gdy jesteś zalogowany, lub z ustawień Git, i możesz wpisać inne. Jest zapisywane w plikach tłumaczeń przy tym, co tłumaczysz lub weryfikujesz, więc każdy może je przeczytać.
6. Zaznacz tekst i przeczytaj oryginał i tłumaczenie w dwóch dużych polach pod listą. Popraw tłumaczenie, jeśli jest błędne. Następnie naciśnij Ctrl+Enter lub wybierz **Zweryfikowane, dalej**: oznacza to tekst jako zweryfikowany i przechodzi do następnego. Aby zostawić tekst komuś innemu, naciśnij Ctrl+Shift+Enter lub wybierz **Pomiń**.
7. Zapisz poleceniem **Plik > Zapisz wszystko**. Zapisuje ono plik tłumaczeń Twojego języka, taki jak `translations/xliff/fr.xlf`.
8. Zatwierdź ten plik w Git, a także `translations/OpenDevelop.tbx`, jeśli zmieniłeś terminy, i otwórz pull request.

Pliki czytane przez OpenDevelop są tworzone z plików tłumaczeń podczas budowania, więc niczego więcej nie trzeba zmieniać. Teksty angielskie są w `StringResources.resx` i w plikach `string-resources.json` dodatków.

Nie musisz kończyć całego języka. Pull request z kilkoma zweryfikowanymi tekstami też pomaga. Gdy ponownie otworzysz projekt, Tłumacz pokazuje język, filtry i tekst, na którym skończyłeś.

### Jeśli nie używasz Git {#if-you-do-not-use-git}

*Jeszcze nie wypróbowano: otwierania w środowisku IDE projektu z rozpakowanego pliku ZIP. Zbudowanie go w ten sposób działało.*

Zalecamy Git i pull request: widzimy dokładnie, co zmieniłeś, a Twoje nazwisko jest w historii. Jeśli nie używasz Git, możesz zamiast tego przesłać plik:

1. Zamiast kroku 1 pobierz [kod źródłowy jako plik ZIP](https://github.com/lextudio/OpenDevelop/archive/refs/heads/master.zip) i rozpakuj go.
2. Wykonaj kroki od 2 do 7.
3. Umieść plik tłumaczeń swojego języka w pliku ZIP. GitHub nie przyjmuje plików `.xlf` w oryginalnej postaci.
4. Dołącz plik ZIP do komentarza w [zgłoszeniu swojego języka](https://github.com/lextudio/OpenDevelop/issues?q=is%3Aissue+label%3Afeature%3Alocalization+%22Translation+feedback%22) i podaj, którego dnia pobrałeś kod źródłowy. Dodamy Twoje zmiany za Ciebie.

Prześlij plik wkrótce po pobraniu kodu źródłowego. Im dłużej czekasz, tym więcej tekstów zmieniło się w międzyczasie.

## Znajdowanie tego, nad czym pracować {#find-what-to-work-on}

- **Zacznij tutaj** pokazuje tylko teksty, które użytkownicy widzą najczęściej, takie jak menu główne i Strona startowa. To dobra pierwsza runda.
- **Ukryj zweryfikowane** pomija to, co już zrobione. Działa razem z pozostałymi filtrami.
- Pierwsze pole pokazuje tylko część tekstów, na przykład te bez tłumaczenia lub z problemem.
- **Niezweryfikowane** w pierwszym polu pokazuje tłumaczenia, których nikt jeszcze nie sprawdził.
- Drugie pole pokazuje tylko teksty z jednego pliku.
- **Reference language** pokazuje inny język obok oryginału.

## Sprawdzanie, czy tłumaczenie pasuje {#see-whether-a-translation-fits}

Krótki tekst często można przetłumaczyć na kilka sposobów. Pod listą widać to, co pomaga zdecydować:

- **Where it appears** wymienia miejsca tekstu w programie, do trzech.
- Tekst z menu jest pokazywany w swoim menu, wraz z tłumaczeniami otaczających go pozycji. Klawisz dostępu, który w menu występuje więcej niż raz, jest oznaczony. Kliknij pozycję, aby przejść do jej tekstu.
- Diagram pokazuje powiązane teksty: z takim samym lub podobnym oryginałem, z tym samym terminem albo z tego samego obszaru. Wskaż kartę, aby zobaczyć, jak jest powiązana, i kliknij ją, aby tam przejść. Strzałka na pasku narzędzi wraca. Przycisk **Pokaż jako diagram** przełącza między diagramem a listą.

Część, która nie ma nic do pokazania dla tekstu, jest ukryta. Przycisk **Szczegóły wybranego wpisu** na pasku narzędzi ukrywa całość i pokazuje ją ponownie.

Niektóre teksty mają klawisz dostępu, taki jak `&Open`, lub symbol zastępczy, taki jak `{0}`. Zatrzymaj mysz na polu oryginału lub tłumaczenia, aby przeczytać, co z nim zrobić.

## Kto przetłumaczył tekst i kto go sprawdził {#see-who-translated-a-text-and-who-checked-it}

Kolumna **Stan** pokazuje, jak daleko doszedł każdy tekst, a więc co jest do zrobienia:

| Stan | Co zrobić |
|---|---|
| **Nieprzetłumaczone** | Napisz tłumaczenie. |
| **Do sprawdzenia** | Porównaj tłumaczenie z oryginałem i popraw je, na przykład dlatego, że tekst oryginału się zmienił. |
| **Do weryfikacji** | Przeczytaj tłumaczenie i w razie potrzeby popraw. |
| **Częściowo zweryfikowane** | To samo. Tekst przyszedł z pull requestem, z którego człowiek sprawdził tylko część. |
| **Zweryfikowane** | Nic. Jeśli zmienisz tłumaczenie, trzeba je zweryfikować ponownie. |

Po każdym z pierwszych czterech naciśnij Ctrl+Enter. Kliknij nagłówek **Stan**, aby posortować listę z tekstami wymagającymi pracy na początku.

Zatrzymaj mysz na stanie, aby zobaczyć te kroki jako mały diagram. Zaznacza bieżący krok i podaje, kto przetłumaczył i kto zweryfikował tekst, o ile to wiadomo, oraz co zrobić dalej.

**Pokaż wszystkie kolumny** na pasku narzędzi pokazuje w osobnych kolumnach to, co zapisuje plik tłumaczeń. Dwie z nich mówią, jak bardzo można ufać tłumaczeniu:

| Kolumna | Co mówi |
|---|---|
| **Pochodzenie** | Kto wykonał tłumaczenie: imię i nazwisko osoby lub nazwa narzędzia AI. **Nieznane** oznacza, że nic nie wskazuje autora. Narzędzie AI, którego model nie jest znany, jest tak nazwane. |
| **Weryfikacja** | Czy człowiek je sprawdził: **Niezweryfikowane**, **Częściowo zweryfikowane** lub **Zweryfikowane**, wraz z nazwą weryfikującego. |

Tłumaczenie wykonane przez AI zawsze jest tak oznaczone. Zwykle pozostaje **Do weryfikacji**, dopóki człowiek go nie przeczyta i nie oznaczy.

Wyjątek: niektóre teksty są **Zweryfikowane** bez nazwy weryfikującego. Są takie same jak tłumaczenie Microsoftu tej samej opcji, polecenia lub właściwości, a uwaga zaznaczonego tekstu zawiera do niego link.

Gdy tekst oryginału się zmienia, jego tłumaczenie trzeba sprawdzić ponownie.

## Praca z plikami tłumaczeń {#work-with-the-translation-files}

Tłumacze pracują nad jednym plikiem dla każdego języka, takim jak `xliff/fr.xlf` w folderze projektu. Zawiera on teksty wszystkich plików programu, a także to, czego te pliki nie mogą pomieścić: pochodzenie, weryfikację i uwagi. Program go nie czyta. Czyta własne pliki `.resx` i `string-resources.json`, które są zapisywane na podstawie pliku tłumaczeń.

W projekcie samego OpenDevelop zapisuje je budowanie, a w repozytorium są tylko pliki tłumaczeń. Jeśli dodajesz do OpenDevelop tekst angielski, kliknij projekt w panelu **Projekty** prawym przyciskiem myszy, wybierz **Aktualizuj pliki tłumaczeń** i zatwierdź zmienione pliki `.xlf` wraz z nim.

Pliki tłumaczeń to XLIFF 2.1, standardowy format, więc można je też edytować narzędziem do tłumaczeń czytającym XLIFF 2.1. Pochodzenie tekstu zmienionego w ten sposób to **Nieznane** i liczy się on jako **Niezweryfikowane**, dopóki ktoś nie oznaczy go w Tłumaczu.

## Używanie tych samych terminów {#use-the-same-terms}

Terminy są po prawej. Każdy ma preferowane tłumaczenie i może mieć inne dozwolone, formy słowa oraz tłumaczenia, których nie wolno używać.

- Zaznacz tekst, aby zobaczyć zawarte w nim terminy.
- Zaznacz termin i wybierz przycisk filtra, aby zobaczyć wszystkie teksty, które go używają. Lista mówi też, ile z nich nie stosuje terminu.
- Zmień preferowane tłumaczenie terminu, a Tłumacz wymieni teksty zawierające stare, z nowym tekstem obok. Odznacz pole przy tych, które mają zostać bez zmian, i wybierz **Zamień zaznaczone**.
- Dla języka z końcówkami, takiego jak rosyjski lub fiński, wpisz jako formę słowa tę jego część, która się nie zmienia.

Terminy są w pliku TBX, standardowym formacie, który czytają też inne narzędzia do tłumaczeń. Przycisk importu przejmuje terminy z innego pliku TBX, których używają Twoje teksty.

## Projekt dla własnej aplikacji {#make-a-project-for-your-own-app}

Wybierz **Plik > Nowy > Rozwiązanie** i wskaż **Translation Project**. Plik `.transproj` wymienia pliki do przetłumaczenia:

```xml
<ItemGroup>
  <TranslationSource Include="**/*.resx" Exclude="**/bin/**;**/obj/**" />
</ItemGroup>
```

Wymienia pliki z tekstami oryginalnymi. Tłumaczenia, takie jak `Text.fr.resx` dla `Text.resx`, są znajdowane po nazwach, a brakujący plik jest tworzony przy pierwszym tłumaczeniu w nim. `<Languages>` wymienia języki, na przykład `de;fr`. Gdy jest pusty, projekt ma te języki, które mają jego pliki.

`<XliffFolder>` wskazuje folder plików tłumaczeń. Nowy projekt go ma. Dodaj ten wiersz do `<PropertyGroup>` starszego:

```xml
<XliffFolder>xliff</XliffFolder>
```

Bez niego projekt nie ma plików tłumaczeń, a Tłumacz nie pokazuje, kto przetłumaczył i kto sprawdził tekst.

### Utrzymywanie obu rodzajów plików w zgodzie {#keep-both-kinds-of-files-the-same}

W projekcie z szablonu umieść w repozytorium pliki tłumaczeń i pliki programu. Zapisanie języka w Tłumaczu zapisuje oba. Aby zrobić to ręcznie, kliknij projekt w panelu **Projekty** prawym przyciskiem myszy:

- **Aktualizuj pliki tłumaczeń** przejmuje teksty dodane, zmienione lub usunięte w plikach programu, na przykład po pobraniu nowych commitów.
- **Zapisz pliki programu** zapisuje pliki programu na podstawie plików tłumaczeń, na przykład po edycji pliku `.xlf` innym narzędziem.

Jeśli tłumaczenie zmieniono w obu miejscach, zachowywany jest tekst z pliku programu i trzeba go sprawdzić ponownie. Drugi trafia do uwagi tekstu.

### Przechowywanie tylko plików tłumaczeń {#keep-only-the-translation-files}

Z pakietem [LeXtudio.Translation.Sdk](https://www.nuget.org/packages/LeXtudio.Translation.Sdk) budowanie tworzy pliki `.resx` pozostałych języków, jak w projekcie samego OpenDevelop. W repozytorium są wtedy tylko pliki `.xlf`. Pakiet to wersja zapoznawcza. Szablon **Translation Project** go nie używa, więc zmień projekt ręcznie:

1. Jeśli Twój program ma już tłumaczenia, najpierw wybierz **Aktualizuj pliki tłumaczeń**, aby pliki `.xlf` miały je wszystkie. Zatwierdź pliki `.xlf`, a potem usuń stare pliki pozostałych języków, takie jak `Texts.fr.resx`. Jeśli zostaną, budowanie programu zatrzyma się z błędem MSB3577, ponieważ każdy język jest tam dwa razy.
2. Podaj SDK i jego wersję w pierwszym wierszu pliku `.transproj` i wymień języki. Ten przykład jest w folderze `translations` obok folderu `App` programu:

   ```xml
   <Project Sdk="LeXtudio.Translation.Sdk/0.1.0-preview.12.1">
     <PropertyGroup>
       <Languages>de;fr</Languages>
       <TranslationRoot>..</TranslationRoot>
     </PropertyGroup>
     <ItemGroup>
       <TranslationSource Include="../App/Resources/*.resx" />
     </ItemGroup>
   </Project>
   ```

   `<TranslationRoot>` to folder, pod którym znajdują się wszystkie pliki z tekstami oryginalnymi.
3. Dodaj ten cel do pliku projektu programu. Folder w `Link` to ten, który zawiera oryginalny plik `.resx`:

   ```xml
   <Target Name="AddTranslations" BeforeTargets="AssignTargetPaths">
     <MSBuild Projects="../translations/App.transproj" RemoveProperties="TargetFramework;RuntimeIdentifier;OutputPath">
       <Output TaskParameter="TargetOutputs" ItemName="Translation" />
     </MSBuild>
     <ItemGroup>
       <EmbeddedResource Include="@(Translation)" Link="Resources\%(Filename)%(Extension)" />
     </ItemGroup>
   </Target>
   ```

4. Zbuduj program i sprawdź, czy pokazuje tłumaczenia. Budowanie zapisuje pliki pozostałych języków pod `obj/culture` w folderze projektu tłumaczeniowego.

OpenDevelop ma to SDK w sobie. `dotnet build` pobiera je z nuget.org i wymaga .NET 10 lub nowszego.

### Używanie terminów innego projektu {#use-the-terms-of-another-project}

Rozszerzenie powinno używać tych samych słów co program, który rozszerza. Z SDK jego projekt tłumaczeniowy może odwoływać się do projektu programu:

```xml
<ItemGroup>
  <ProjectReference Include="../../App/translations/App.transproj" />
</ItemGroup>
```

- Terminy innego projektu liczą się też tutaj. Można je zmieniać tylko tam.
- Termin należy tylko do jednego projektu. Jeśli słowo jest na obu listach, budowanie zatrzymuje się z błędem LXTR005, który je wymienia. Usuń je z własnej listy.
- Bez `<Languages>` projekt ma języki tego drugiego.
- Teksty innego projektu pozostają tam. Tutaj nie są ani budowane, ani liczone.

Wymaga to wersji 0.1.0-preview.12.1 SDK lub nowszej.
