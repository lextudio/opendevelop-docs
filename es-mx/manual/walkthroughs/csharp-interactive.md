<!-- Generado a partir de OpenDevelop por scripts/generate-walkthroughs.mjs. No lo edite: cambie el texto en el IDE. -->

# Probar C# al momento

Ejecute líneas sueltas de C# sin proyecto y envíe código desde un archivo.

Esta es la guía paso a paso **Probar C# al momento** del IDE. En él, **Ayuda > Guías paso a paso** muestra los mismos pasos y marca lo que ya hizo. No está en la versión web.

## 1. Abrir C# Interactive {#open}

C# Interactive se abre en el panel "Terminal" y ejecuta cada línea a medida que la escribe.

Botón en el IDE: **C# Interactive**

## 2. Ver valores {#values}

Escriba estas líneas y presione Entrar después de cada una:

```csharp
var numbers = Enumerable.Range(1, 5);
numbers.Sum(n => n * n)
```

La segunda línea muestra 55. Sin punto y coma al final, C# Interactive muestra el valor de la línea.

Después marque este paso como hecho.

## 3. Escribir una función {#function}

Escriba estas líneas. Una entrada incompleta sigue en la línea siguiente:

```csharp
string Reverse(string text)
{
    return new string(text.Reverse().ToArray());
}
Reverse("abc")
```

La última línea muestra "cba". Lo que define sigue disponible para las líneas siguientes.

Después marque este paso como hecho.

## 4. Enviar código desde un archivo {#send}

Abra un archivo de C#, seleccione algunas líneas y presione Alt+Entrar. C# Interactive las ejecuta. No conoce los demás archivos del proyecto ni sus paquetes.

Después marque este paso como hecho.

## 5. Conocer los comandos {#commands}

\#help enumera los comandos, #reset lo olvida todo, Tab completa un nombre, Alt+Flecha arriba recupera una entrada anterior y Ctrl+C detiene código que tarda demasiado.

Después marque este paso como hecho.

## Más información {#read-more}

- [C# and F# Interactive](../../../manual/interactive.md)
