<!-- Generado a partir de OpenDevelop por scripts/generate-walkthroughs.mjs. No lo edite: cambie el texto en el IDE. -->

# Leer y mejorar código

Oriéntese en el código, cambie el nombre de un método en todas partes y deje que el editor cambie código por usted.

Esta es la guía paso a paso **Leer y mejorar código** del IDE. En él, **Ayuda > Guías paso a paso** muestra los mismos pasos y marca lo que ya hizo.

## 1. Crear un programa {#create}

Cree un programa de consola en C# y reemplace el texto de Program.cs con estas líneas:

```csharp
var cart = new Cart();
cart.Add("Tea", 4.50m);
cart.Add("Mug", 9.00m);
Console.WriteLine(cart.Sum());

class Cart
{
    readonly List<(string Name, decimal Price)> items = new();

    public void Add(string name, decimal price) => items.Add((name, price));

    public decimal Sum()
    {
        decimal result = 0;
        foreach (var item in items)
            result += item.Price;
        return result;
    }
}
```

## 2. Ir a la definición {#definition}

Mantenga presionada la tecla Ctrl y haga clic en Sum en la línea que empieza por Console. El cursor va al método. Ctrl+Entrar hace lo mismo.

Después marque este paso como hecho.

## 3. Encontrar dónde se usa algo {#references}

Ponga el cursor en items y presione F12. El panel "Resultados de la búsqueda" muestra cada uso en la solución. Un doble clic lleva hasta él.

Después marque este paso como hecho.

## 4. Cambiar el nombre de un método {#rename}

Ponga el cursor en Sum, presione Ctrl+R y escriba Total. La llamada también cambia, en todos los archivos de la solución.

Después marque este paso como hecho.

## 5. Usar la bombilla {#bulb}

Ponga el cursor en foreach. Aparece una bombilla; haga clic en ella para ver qué puede cambiar el editor por usted, por ejemplo convertir el bucle en un bucle for. Ctrl+Z deshace el cambio.

Después marque este paso como hecho.

## 6. Poner orden {#format}

Quite algunos espacios al principio de las líneas y presione Ctrl+Mayús+I. El editor vuelve a ponerlos. En Herramientas > Opciones > Editor de texto > Comportamiento puede hacer que esto ocurra cada vez que guarda.

Después marque este paso como hecho.

## Más información {#read-more}

- [Editing code](../../../manual/editor.md)
