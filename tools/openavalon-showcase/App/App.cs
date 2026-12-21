using System;
using System.Windows;
using XsgApp.Ui;
namespace PhoneHello;
public sealed class App : Application
{
    protected override void OnStartup(StartupEventArgs e)
    {
        base.OnStartup(e);
        MainView.EnsureTheme();
        var view = new MainView();
        var window = new Window { Title = "OpenAvalon", Width = 960, Height = 720, Content = view };
        window.ContentRendered += (_, _) => Console.WriteLine($"POSTER rendered {window.ActualWidth}x{window.ActualHeight}");
        MainWindow = window;
        window.Show();
    }
}
