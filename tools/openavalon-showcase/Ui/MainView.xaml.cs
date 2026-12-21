using System.Windows;
using System.Windows.Controls;
using System.Windows.Media;

namespace XsgApp.Ui;

public partial class MainView : UserControl
{
    private static readonly double[] Activity = [0.48, 0.72, 0.58, 0.88, 0.66, 0.81, 0.56];
    private bool? _wide;

    public MainView()
    {
        InitializeComponent();
        PlatformText.Text = OperatingSystem.IsIOS() ? "iOS" : OperatingSystem.IsAndroid() ? "Android"
            : OperatingSystem.IsBrowser() ? "WebAssembly" : OperatingSystem.IsMacOS() ? "macOS"
            : OperatingSystem.IsWindows() ? "Windows" : OperatingSystem.IsLinux() ? "Linux" : "Desktop";
        foreach (var level in Activity)
        {
            var column = new Grid { Margin = new Thickness(7, 0, 7, 0) };
            column.RowDefinitions.Add(new RowDefinition { Height = new GridLength(1 - level, GridUnitType.Star) });
            column.RowDefinitions.Add(new RowDefinition { Height = new GridLength(level, GridUnitType.Star) });
            var bar = new Border { CornerRadius = new CornerRadius(6, 6, 2, 2), Background = (Brush)Resources["BarBrush"] };
            Grid.SetRow(bar, 1);
            column.Children.Add(bar);
            Bars.Children.Add(column);
        }
        if (OperatingSystem.IsIOS() || OperatingSystem.IsAndroid())
            Scroller.VerticalScrollBarVisibility = ScrollBarVisibility.Hidden;
        ApplyLayout(false);
        Scroller.SizeChanged += (_, e) => ApplyLayout(e.NewSize.Width >= 720);
    }

    private void ApplyLayout(bool wide)
    {
        if (_wide == wide) return;
        _wide = wide;
        Panes.ColumnDefinitions.Clear();
        Panes.RowDefinitions.Clear();
        if (wide)
        {
            Panes.ColumnDefinitions.Add(new ColumnDefinition { Width = new GridLength(1.35, GridUnitType.Star) });
            Panes.ColumnDefinitions.Add(new ColumnDefinition { Width = new GridLength(14) });
            Panes.ColumnDefinitions.Add(new ColumnDefinition { Width = new GridLength(1, GridUnitType.Star) });
            Grid.SetRow(RightPane, 0);
            Grid.SetColumn(RightPane, 2);
        }
        else
        {
            Panes.RowDefinitions.Add(new RowDefinition { Height = GridLength.Auto });
            Panes.RowDefinitions.Add(new RowDefinition { Height = GridLength.Auto });
            Grid.SetRow(RightPane, 1);
            Grid.SetColumn(RightPane, 0);
        }
    }

    private void OnAddNote(object sender, RoutedEventArgs e)
    {
        var note = CheckinText.Text.Trim();
        if (note.Length == 0)
        {
            CheckinStatus.Text = "ENTER A NOTE";
            return;
        }
        var time = (CheckinTime.SelectedItem as ComboBoxItem)?.Content?.ToString() ?? "Today";
        SavedNote.Text = $"{time}: {note}" + (IncludeSummary.IsChecked == true ? "  ·  included in summary" : "  ·  private note");
        CheckinStatus.Text = "SAVED FOR THIS SESSION";
    }

    public static void EnsureTheme()
    {
#pragma warning disable WPF0001
        Application.Current.ThemeMode = ThemeMode.Light;
#pragma warning restore WPF0001
    }
}
