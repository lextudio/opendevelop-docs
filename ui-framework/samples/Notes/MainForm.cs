namespace Notes;

public partial class MainForm : Form
{
    public MainForm()
    {
        InitializeComponent();
    }

    void OnAdd(object? sender, EventArgs e)
    {
        if (textBox.Text.Length == 0)
            return;
        listBox.Items.Add(textBox.Text);
        textBox.Clear();
    }
}
