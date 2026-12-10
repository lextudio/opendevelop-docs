using System.ComponentModel;

namespace TipCalculator;

public class Tip : INotifyPropertyChanged
{
    double bill = 50;
    double percent = 15;

    public event PropertyChangedEventHandler? PropertyChanged;

    public double Bill
    {
        get => bill;
        set { bill = value; Changed(nameof(Bill)); }
    }

    public double Percent
    {
        get => percent;
        set { percent = value; Changed(nameof(Percent)); }
    }

    public double Total => Bill * (1 + Percent / 100);

    void Changed(string name)
    {
        PropertyChanged?.Invoke(this, new PropertyChangedEventArgs(name));
        PropertyChanged?.Invoke(this, new PropertyChangedEventArgs(nameof(Total)));
    }
}
