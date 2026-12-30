namespace Bookshop;

/// <summary>One title of an order.</summary>
public sealed record OrderLine(string Title, int Quantity, decimal Price)
{
    public decimal Amount => Quantity * Price;
}
