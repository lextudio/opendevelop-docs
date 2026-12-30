namespace Bookshop.Desktop;

public partial class OrderForm : Form
{
    readonly Order order = new("Ada Lovelace");

    public OrderForm()
    {
        InitializeComponent();
        customerBox.Text = order.Customer;
    }

    void AddClicked(object? sender, EventArgs e)
    {
        order.Lines.Add(new OrderLine(titleBox.Text, (int)quantityBox.Value, priceBox.Value));
        linesList.Items.Add($"{quantityBox.Value} x {titleBox.Text}");
        totalLabel.Text = $"Total: {order.Total():0.00}";
    }
}
