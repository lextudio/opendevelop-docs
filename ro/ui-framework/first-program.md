# Primul dumneavoastră program OpenAvalon {#your-first-librewpf-program}

<a id="第一个-librewpf-程序"></a><a id="你的第一個-librewpf-程式"></a>

Această pagină creează o mică fereastră și o rulează. Pașii sunt aceiași pe Windows, macOS și Linux.

Aveți nevoie de OpenDevelop 6.0.0 sau mai nou și de SDK-ul .NET 10 sau unul ulterior; consultați [Instalarea OpenDevelop](../manual/installation.md). Pachetele provin de pe nuget.org, așa că nu mai trebuie configurat nimic. [OpenAvalon](openavalon.md) spune ce este framework-ul.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pentru a urma pașii în IDE, folosiți un ghid pas cu pas: [Primul dumneavoastră program WPF](../manual/walkthroughs/first-wpf-program.md), [Afișați date într-o fereastră WPF](../manual/walkthroughs/wpf-data-and-styles.md).
<!-- /walkthroughs -->

## Creați proiectul {#create-the-project}

1. Alegeți **Fișier > Nou > Soluție**.
2. Tastați `openavalon` în caseta de căutare și selectați **Aplicație WPF** în C# de la OpenAvalon.
3. Introduceți numele de proiect `HelloWpf` și alegeți o locație.
4. Setați opțiunea **Framework** la versiunea .NET pe care o aveți.
5. Alegeți **Creează**.

## Folosiți în schimb un proiect Microsoft WPF {#switch-to-librewpf}

Celălalt șablon **Aplicație WPF** creează un proiect pentru WPF de la Microsoft, care rulează numai pe Windows. O singură linie schimbă acest lucru: faceți clic dreapta pe proiect în panoul **Proiecte**, alegeți **Editează fișierul de proiect** și schimbați prima linie din `<Project Sdk="Microsoft.NET.Sdk">` în:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

Numărul de după bară este versiunea. [nuget.org](https://www.nuget.org/packages/OpenAvalon.Sdk) listează versiuni mai noi. [Migrarea unui program](migrating.md) are mai multe despre acest lucru.

## Adăugați ceva text {#add-some-text}

Deschideți `MainWindow.xaml` și înlocuiți ultimele linii, de la `Title` încolo, cu acestea:

```xml
        Title="MainWindow" Height="200" Width="360">
    <Grid>
        <TextBlock Text="Hello from OpenAvalon" FontSize="24"
                   HorizontalAlignment="Center" VerticalAlignment="Center" />
    </Grid>
</Window>
```

## Compilați și rulați {#build-and-run}

1. Alegeți **Compilare > Compilează soluția**. Prima compilare descarcă pachetele, ceea ce poate dura câteva minute.
2. Selectați fila **Proiectare** a `MainWindow.xaml`. Arată fereastra cu textul dumneavoastră:

   ![Vizualizarea de design arată fereastra cu textul ei](../../ui-framework/images/first-program.png)

3. Alegeți **Depanare > Rulează fără depanator**. Fereastra se deschide.

Până la prima compilare, editorul poate marca tipurile WPF și alte nume ca erori. Compilarea descarcă pachetele și creează codul lipsă, iar apoi marcajele dispar.

## Pașii următori {#next-steps}

- [Migrați un program pe care îl aveți deja](migrating.md).
- [Editarea codului](../manual/editor.md) și [Depanarea](../manual/debugging.md) funcționează ca la orice alt proiect.

Am încercat un proiect din acest șablon într-o versiune de test 6.0.0 pe macOS cu Apple silicon și .NET 11, prin automatizarea IDE-ului: s-a deschis în designer și a pornit. Am creat proiectul din linia de comandă, nu din dialog. Cu OpenAvalon 12.0.0-preview.242 doar l-am compilat pe macOS. Pe Windows, un proiect nou a fost compilat și pornit cu 12.0.0-preview.225. Nu am încercat Linux.
