<!-- Generado a partir de OpenDevelop por scripts/generate-walkthroughs.mjs. No lo edite: cambie el texto en el IDE. -->

# Probar su código

Escriba pruebas, ejecútelas, vea cómo falla una y averigüe por qué.

Esta es la guía paso a paso **Probar su código** del IDE. En él, **Ayuda > Guías paso a paso** muestra los mismos pasos y marca lo que ya ha hecho. No está en la versión web.

## 1. Crear un proyecto de pruebas {#create}

Elija Archivo > Nuevo > Solución. En la ventana, elija «Proyecto de prueba de xUnit» (xUnit Test Project) con el lenguaje C# o Visual Basic y pulse «Siguiente». Escriba el nombre Shop.Tests, ponga la versión de xUnit en v3 y cree la solución. La versión v2, más antigua, no puede ejecutarse en OpenDevelop.

## 2. Escribir dos pruebas {#write}

Abra UnitTest1.cs (UnitTest1.vb) y sustituya su texto por estas líneas. AddTax es el código que se prueba; en una solución real está en otro proyecto.

C#:

```csharp
public class PriceTests
{
    static int AddTax(int price, int percent) => price + price * percent / 100;

    [Fact]
    public void AddsTheTax() => Assert.Equal(110, AddTax(100, 10));

    [Fact]
    public void WithoutTaxThePriceStays() => Assert.Equal(100, AddTax(100, 0));
}
```

Visual Basic:

```vb
Imports Xunit

Public Class PriceTests
    Shared Function AddTax(price As Integer, percent As Integer) As Integer
        Return price + price * percent \ 100
    End Function

    <Fact>
    Public Sub AddsTheTax()
        Assert.Equal(110, AddTax(100, 10))
    End Sub

    <Fact>
    Public Sub WithoutTaxThePriceStays()
        Assert.Equal(100, AddTax(100, 0))
    End Sub
End Class
```

## 3. Ejecutar las pruebas {#run}

Elija Análisis > Prueba > Ejecutar Todas las Pruebas, o use este botón. OpenDevelop compila el proyecto y ejecuta las pruebas. El panel «Pruebas unitarias» muestra un círculo verde por cada prueba superada.

Botón en el IDE: **Ejecutar Todas las Pruebas**

## 4. Ver fallar una prueba {#fail}

En AddTax, cambie el + por un - y ejecute las pruebas otra vez. AddsTheTax recibe un círculo rojo, y el panel «Salida» dice que se esperaba 110 y se obtuvo 90. Vuelva a poner el +. Después marque este paso como hecho.

## 5. Depurar una prueba {#debug}

Ponga un punto de interrupción en la línea con price \* percent. En el panel «Pruebas unitarias», haga clic con el botón derecho en AddsTheTax y elija «Ejecutar con depurador». El programa se detiene allí y puede ver price y percent.

## 6. Probar muchos valores a la vez {#values}

Añada estas líneas al final de la clase y ejecute las pruebas. Cada línea InlineData es una prueba propia.

C#:

```csharp
    [Theory]
    [InlineData(50, 55)]
    [InlineData(200, 220)]
    public void WorksForManyPrices(int price, int expected) => Assert.Equal(expected, AddTax(price, 10));
```

Visual Basic:

```vb
    <Theory>
    <InlineData(50, 55)>
    <InlineData(200, 220)>
    Public Sub WorksForManyPrices(price As Integer, expected As Integer)
        Assert.Equal(expected, AddTax(price, 10))
    End Sub
```

Después marque este paso como hecho.

## 7. Seguir aprendiendo {#more}

El manual explica cómo usar el panel con MSTest y NUnit, y cómo cambiar un proyecto de pruebas antiguo.

[Abrir el manual](../../../manual/unit-testing.md)
