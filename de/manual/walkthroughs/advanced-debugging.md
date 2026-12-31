<!-- Von scripts/generate-walkthroughs.mjs aus OpenDevelop erzeugt. Nicht bearbeiten: Ändern Sie den Text in der IDE. -->

# Fortgeschrittenes Debuggen

Bedingungen, Logpunkte, Ausnahmen, Threads, Hot Reload und mehr.

Dies ist die Einführung **Fortgeschrittenes Debuggen** der IDE. Dort zeigt **Hilfe > Einführungen** dieselben Schritte und hakt ab, was Sie erledigt haben. In der Webversion gibt es sie nicht.

## 1. Ein Programm vorbereiten {#prepare}

Erstellen Sie ein C#-Konsolenprogramm und ersetzen Sie den Text von Program.cs durch diese Zeilen:

```csharp
int total = 0;
for (int i = 1; i <= 100; i++)
    total += Square(i);
Console.WriteLine(total);

static int Square(int n)
{
    return n * n;
}
```

## 2. Nur anhalten, wenn es darauf ankommt {#condition}

Klicken Sie in den Rand links neben der Zeile mit total += Square(i), um einen Haltepunkt zu setzen, und klicken Sie ihn dann mit der rechten Maustaste an. Wählen Sie „Bedingung“, geben Sie i == 50 ein und drücken Sie F5. Das Programm hält nur im 50. Durchlauf an.

## 3. Werte untersuchen und ändern {#inspect}

Setzen Sie die Einfügemarke auf total und drücken Sie Umschalt+F9. Die „Schnellüberwachung“ zeigt den Wert und wertet auch Ausdrücke wie total / i aus. Im Bereich „Lokale Variablen“ (Ansicht > Debuggen > Lokale Variablen) können Sie i einen anderen Wert geben; das Programm arbeitet damit weiter.

## 4. Schrittweise dorthin gehen, wohin Sie wollen {#step}

F11 springt in Square hinein, Umschalt+F11 wieder heraus, F10 überspringt einen Aufruf. Klicken Sie mit der rechten Maustaste auf eine Zeile und wählen Sie „Bis zum Cursor ausführen“, um sofort dorthin zu gelangen, oder „Aktive Anweisung festlegen“, um von dort fortzufahren, ohne die Zeilen dazwischen auszuführen.

## 5. In die Ausgabe schreiben statt anzuhalten {#log}

Klicken Sie mit der rechten Maustaste auf den Haltepunkt, löschen Sie die Bedingung, wählen Sie „Protokollieren“ und geben Sie diesen Text ein:

```text
{i}: {total}
```

Drücken Sie F5. Das Programm hält nicht an, und der Bereich „Ausgabe“ zeigt die Werte jedes Durchlaufs.

## 6. Bei Ausnahmen anhalten {#exceptions}

Der Debugger hält bei einer Ausnahme an, die niemand behandelt, und zeigt eine Karte mit ihrem Typ und ihrer Meldung. Um auch bei behandelten anzuhalten, aktivieren Sie „Ausführung bei behandelten Ausnahmen unterbrechen“ unter Extras > Optionen > Debugger. Mit „Ausnahmen auswählen“ legen Sie fest, bei welchen.

## 7. Threads und Aufgaben ansehen {#threads}

Während ein Programm angehalten ist, gibt es unter Ansicht > Debuggen Bereiche dafür: „Parallele Stapel“ zeichnet die Aufrufe aller Threads in ein Bild, „Aufgaben“ listet die noch nicht abgeschlossene asynchrone Arbeit auf, und unter „Threads“ können Sie zu einem Thread wechseln oder ihn einfrieren.

## 8. Code während der Ausführung ändern {#hot-reload}

Beenden Sie das Programm und ersetzen Sie die Zeilen über Square durch diese:

```csharp
while (true)
{
    Console.WriteLine(Square(3));
    Thread.Sleep(1000);
}
```

Drücken Sie F5. Ändern Sie dann n \* n in n + n und wählen Sie Debuggen > Hot Reload-Änderungen anwenden. Das laufende Programm gibt das neue Ergebnis aus.

## 9. Ein bereits laufendes Programm debuggen {#attach}

Debuggen > An Prozess anhängen verbindet sich mit einem laufenden .NET-Programm, und „Trennen“ lässt es weiterlaufen. Debuggen > Speicherabbild speichern unter hält den Zustand eines angehaltenen Programms in einer Datei fest, die „Speicherabbild debuggen“ später öffnet.

## 10. Wie es weitergeht {#more}

Das Handbuch beschreibt alle Fenster und Befehle des Debuggers.

[Handbuch öffnen](../debugging.md)
