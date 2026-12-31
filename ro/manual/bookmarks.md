# Marcaje

Un marcaj semnalează o linie la care doriți să reveniți. Panoul **Marcaje** le listează pe toate, iar butoanele lui sar de la unul la altul.

Acești pași au fost încercați pe macOS în OpenDevelop 5.9.8 cu exemplul TipCalculator din [Primul dumneavoastră program OpenAvalon](../ui-framework/first-program.md). Unde textul spune 6.0, am încercat din nou într-o versiune de test 6.0.0.

## Puneți un marcaj {#set-a-bookmark}

Puneți cursorul pe o linie și apăsați Ctrl+M sau alegeți **Căutare > Comută marcajul**. O pictogramă de marcaj apare în margine, la stânga numărului liniei. Apăsați din nou Ctrl+M pe aceeași linie pentru a-l elimina.

![Două marcaje în Tip.cs și panoul Marcaje](../../manual/images/bookmarks.png)

În test, s-au pus marcaje pe liniile 10 și 21 din `Tip.cs` cu Ctrl+M. Pictograma a apărut pe linia 10, iar panoul **Marcaje** a listat `Tip.cs @line 10` și `Tip.cs @line 21`.

## Panoul Marcaje {#the-bookmarks-pad}

Panoul se deschide din elementul **Instrumente** al meniului Ferestre. Bara lui de instrumente are cinci butoane, de la stânga la dreapta:

| Buton | Ce face |
|---|---|
| Setează/elimină marcajul de la linia curentă | La fel ca Ctrl+M. |
| Mergi la marcajul anterior | Mută cursorul la marcajul anterior. |
| Mergi la următorul marcaj | Mută cursorul la următorul marcaj. |
| Șterge marcajul | Elimină marcajul selectat. |
| Șterge toate marcajele din toate fișierele | Elimină toate marcajele, din toate fișierele deschise. |

Cu cursorul pe linia 1, **Mergi la următorul marcaj** l-a mutat la linia 10 și apoi la linia 21, iar **Mergi la marcajul anterior** l-a mutat înapoi la linia 10. Bara de stare a arătat linia. **Șterge marcajul** a eliminat marcajul selectat și l-a păstrat pe celălalt. **Șterge toate marcajele din toate fișierele** a golit lista. Ctrl+M pe o linie care are deja un marcaj l-a eliminat.

Când am adăugat trei linii la începutul fișierului în 6.0, pictograma din margine s-a mutat în jos odată cu linia ei. Panoul **Marcaje** a urmat: marcajele care erau pe liniile 12 și 21 au fost listate ca `@line 15` și `@line 24` după editare. În 5.9.8 panoul păstra vechile numere de linie. În test, panoul a listat mai întâi linia mai de jos, `@line 21` înainte de `@line 12` și `@line 24` înainte de `@line 15`. Dublul clic pe o intrare din panou nu a fost încercat după o asemenea editare.

Meniul **Căutare** are aceleași comenzi: **Comută marcajul**, **Marcajul anterior**, **Următorul marcaj** și **Șterge toate marcajele**. Meniul arată Ctrl+virgulă și Ctrl+punct pentru marcajul anterior și următorul. În 6.0 am trimis Ctrl+punct de două ori și Ctrl+virgulă o dată ca apăsări de taste dintr-un instrument de test, cu cursorul pe o linie cu marcaj și cu un alt marcaj sub el. Cursorul nu s-a mutat la celălalt marcaj; caracterele `.` și `,` au fost tastate în fișier. Nu pot spune dacă tastele funcționează pe o tastatură reală, deoarece instrumentul de test poate să nu le trimită așa cum o face o tastatură.
