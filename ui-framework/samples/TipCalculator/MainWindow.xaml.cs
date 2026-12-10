using System.Windows;

namespace TipCalculator;

public partial class MainWindow : Window
{
    public MainWindow()
    {
        InitializeComponent();
        DataContext = new Tip();
    }

    void OnReset(object sender, RoutedEventArgs e) => DataContext = new Tip();
}
