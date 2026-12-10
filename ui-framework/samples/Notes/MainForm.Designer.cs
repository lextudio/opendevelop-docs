namespace Notes;

partial class MainForm
{
    private System.ComponentModel.IContainer components = null;
    private System.Windows.Forms.TextBox textBox;
    private System.Windows.Forms.Button addButton;
    private System.Windows.Forms.ListBox listBox;

    protected override void Dispose(bool disposing)
    {
        if (disposing && components != null)
            components.Dispose();
        base.Dispose(disposing);
    }

    private void InitializeComponent()
    {
        this.textBox = new System.Windows.Forms.TextBox();
        this.addButton = new System.Windows.Forms.Button();
        this.listBox = new System.Windows.Forms.ListBox();
        this.SuspendLayout();
        //
        // textBox
        //
        this.textBox.Location = new System.Drawing.Point(12, 12);
        this.textBox.Name = "textBox";
        this.textBox.Size = new System.Drawing.Size(230, 23);
        this.textBox.TabIndex = 0;
        //
        // addButton
        //
        this.addButton.Location = new System.Drawing.Point(252, 11);
        this.addButton.Name = "addButton";
        this.addButton.Size = new System.Drawing.Size(75, 25);
        this.addButton.TabIndex = 1;
        this.addButton.Text = "Add";
        this.addButton.Click += new System.EventHandler(this.OnAdd);
        //
        // listBox
        //
        this.listBox.Location = new System.Drawing.Point(12, 48);
        this.listBox.Name = "listBox";
        this.listBox.Size = new System.Drawing.Size(315, 154);
        this.listBox.TabIndex = 2;
        //
        // MainForm
        //
        this.ClientSize = new System.Drawing.Size(340, 215);
        this.Controls.Add(this.listBox);
        this.Controls.Add(this.addButton);
        this.Controls.Add(this.textBox);
        this.Name = "MainForm";
        this.Text = "Notes";
        this.ResumeLayout(false);
        this.PerformLayout();
    }
}
