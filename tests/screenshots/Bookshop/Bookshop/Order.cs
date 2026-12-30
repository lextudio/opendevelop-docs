namespace Bookshop;

/// <summary>The books that a customer buys together.</summary>
public sealed class Order(string customer)
{
    public string Customer { get; } = customer;

    public List<OrderLine> Lines { get; } = [];

    /// <summary>From 100 on there is a discount of 10 %, and from 50 on the shipping is free.</summary>
    public decimal Total()
    {
        decimal subtotal = 0;
        foreach (OrderLine line in Lines)
            subtotal += line.Amount;

        decimal discount = subtotal > 100 ? subtotal * 0.10m : 0;
        decimal shipping = subtotal >= 50 ? 0 : 4.90m;

        return subtotal - discount + shipping;
    }
}
