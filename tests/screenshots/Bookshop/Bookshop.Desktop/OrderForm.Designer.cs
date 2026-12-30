namespace Bookshop.Desktop;

partial class OrderForm
{
    System.ComponentModel.IContainer components = null;

    protected override void Dispose(bool disposing)
    {
        if (disposing)
            components?.Dispose();
        base.Dispose(disposing);
    }

    void InitializeComponent()
    {
        customerLabel = new Label();
        customerBox = new TextBox();
        bookGroup = new GroupBox();
        titleLabel = new Label();
        titleBox = new TextBox();
        quantityLabel = new Label();
        quantityBox = new NumericUpDown();
        priceLabel = new Label();
        priceBox = new NumericUpDown();
        addButton = new Button();
        linesList = new ListBox();
        totalLabel = new Label();
        bookGroup.SuspendLayout();
        ((System.ComponentModel.ISupportInitialize)quantityBox).BeginInit();
        ((System.ComponentModel.ISupportInitialize)priceBox).BeginInit();
        SuspendLayout();
        //
        // customerLabel
        //
        customerLabel.AutoSize = true;
        customerLabel.Location = new Point(16, 19);
        customerLabel.Name = "customerLabel";
        customerLabel.Size = new Size(59, 15);
        customerLabel.TabIndex = 0;
        customerLabel.Text = "Customer";
        //
        // customerBox
        //
        customerBox.Location = new Point(96, 16);
        customerBox.Name = "customerBox";
        customerBox.Size = new Size(288, 23);
        customerBox.TabIndex = 1;
        customerBox.Text = "Ada Lovelace";
        //
        // bookGroup
        //
        bookGroup.Controls.Add(titleLabel);
        bookGroup.Controls.Add(titleBox);
        bookGroup.Controls.Add(quantityLabel);
        bookGroup.Controls.Add(quantityBox);
        bookGroup.Controls.Add(priceLabel);
        bookGroup.Controls.Add(priceBox);
        bookGroup.Controls.Add(addButton);
        bookGroup.Location = new Point(16, 52);
        bookGroup.Name = "bookGroup";
        bookGroup.Size = new Size(368, 92);
        bookGroup.TabIndex = 2;
        bookGroup.TabStop = false;
        bookGroup.Text = "Book";
        //
        // titleLabel
        //
        titleLabel.AutoSize = true;
        titleLabel.Location = new Point(12, 27);
        titleLabel.Name = "titleLabel";
        titleLabel.Size = new Size(29, 15);
        titleLabel.TabIndex = 0;
        titleLabel.Text = "Title";
        //
        // titleBox
        //
        titleBox.Location = new Point(80, 24);
        titleBox.Name = "titleBox";
        titleBox.Size = new Size(276, 23);
        titleBox.TabIndex = 1;
        titleBox.Text = "Moby Dick";
        //
        // quantityLabel
        //
        quantityLabel.AutoSize = true;
        quantityLabel.Location = new Point(12, 59);
        quantityLabel.Name = "quantityLabel";
        quantityLabel.Size = new Size(53, 15);
        quantityLabel.TabIndex = 2;
        quantityLabel.Text = "Quantity";
        //
        // quantityBox
        //
        quantityBox.Location = new Point(80, 56);
        quantityBox.Name = "quantityBox";
        quantityBox.Size = new Size(48, 23);
        quantityBox.TabIndex = 3;
        quantityBox.Value = new decimal(new int[] { 2, 0, 0, 0 });
        //
        // priceLabel
        //
        priceLabel.AutoSize = true;
        priceLabel.Location = new Point(144, 59);
        priceLabel.Name = "priceLabel";
        priceLabel.Size = new Size(33, 15);
        priceLabel.TabIndex = 4;
        priceLabel.Text = "Price";
        //
        // priceBox
        //
        priceBox.DecimalPlaces = 2;
        priceBox.Location = new Point(188, 56);
        priceBox.Name = "priceBox";
        priceBox.Size = new Size(72, 23);
        priceBox.TabIndex = 5;
        priceBox.Value = new decimal(new int[] { 30, 0, 0, 0 });
        //
        // addButton
        //
        addButton.Location = new Point(276, 55);
        addButton.Name = "addButton";
        addButton.Size = new Size(80, 25);
        addButton.TabIndex = 6;
        addButton.Text = "Add";
        addButton.UseVisualStyleBackColor = true;
        addButton.Click += AddClicked;
        //
        // linesList
        //
        linesList.FormattingEnabled = true;
        linesList.Items.AddRange(new object[] { "2 x Moby Dick", "1 x Dracula" });
        linesList.Location = new Point(16, 156);
        linesList.Name = "linesList";
        linesList.Size = new Size(368, 79);
        linesList.TabIndex = 3;
        //
        // totalLabel
        //
        totalLabel.Font = new Font("Segoe UI", 12F, FontStyle.Bold);
        totalLabel.Location = new Point(208, 244);
        totalLabel.Name = "totalLabel";
        totalLabel.Size = new Size(176, 28);
        totalLabel.TabIndex = 4;
        totalLabel.Text = "Total: 90.00";
        totalLabel.TextAlign = ContentAlignment.MiddleRight;
        //
        // OrderForm
        //
        AcceptButton = addButton;
        AutoScaleDimensions = new SizeF(7F, 15F);
        AutoScaleMode = AutoScaleMode.Font;
        ClientSize = new Size(400, 284);
        Controls.Add(customerLabel);
        Controls.Add(customerBox);
        Controls.Add(bookGroup);
        Controls.Add(linesList);
        Controls.Add(totalLabel);
        Name = "OrderForm";
        StartPosition = FormStartPosition.CenterScreen;
        Text = "New order";
        bookGroup.ResumeLayout(false);
        bookGroup.PerformLayout();
        ((System.ComponentModel.ISupportInitialize)quantityBox).EndInit();
        ((System.ComponentModel.ISupportInitialize)priceBox).EndInit();
        ResumeLayout(false);
        PerformLayout();
    }

    Label customerLabel;
    TextBox customerBox;
    GroupBox bookGroup;
    Label titleLabel;
    TextBox titleBox;
    Label quantityLabel;
    NumericUpDown quantityBox;
    Label priceLabel;
    NumericUpDown priceBox;
    Button addButton;
    ListBox linesList;
    Label totalLabel;
}
