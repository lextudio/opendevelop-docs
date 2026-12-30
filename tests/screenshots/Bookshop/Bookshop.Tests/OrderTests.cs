using Xunit;

namespace Bookshop.Tests;

public class OrderTests
{
    static Order OrderOf(params OrderLine[] lines)
    {
        var order = new Order("Ada Lovelace");
        order.Lines.AddRange(lines);
        return order;
    }

    [Fact]
    public void Small_order_pays_shipping()
        => Assert.Equal(24.90m, OrderOf(new OrderLine("Emma", 2, 10)).Total());

    [Fact]
    public void Shipping_is_free_from_50()
        => Assert.Equal(50m, OrderOf(new OrderLine("Middlemarch", 2, 25)).Total());

    [Fact]
    public void Discount_starts_at_100()
        => Assert.Equal(90m, OrderOf(new OrderLine("Moby Dick", 2, 30), new OrderLine("Dracula", 1, 40)).Total());

    [Fact]
    public void Large_order_gets_discount()
        => Assert.Equal(180m, OrderOf(new OrderLine("Ulysses", 5, 40)).Total());
}
