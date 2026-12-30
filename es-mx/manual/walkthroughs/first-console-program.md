<!-- Generado a partir de OpenDevelop por scripts/generate-walkthroughs.mjs. No lo edite: cambie el texto en el IDE. -->

# Su primer programa de consola

Escriba un juego en el que se adivina un número, juegue y mire en su interior.

Esta es la guía paso a paso **Su primer programa de consola** del IDE. En él, **Ayuda > Guías paso a paso** muestra los mismos pasos y marca lo que ya hizo.

## 1. Crear un programa de consola {#create}

Elija "Aplicación de consola" (Console App), escriba un nombre y cree la solución.

Botón en el IDE: **Nueva solución**

## 2. Escribir el juego {#write}

Abra Program.cs desde el panel "Proyectos" y sustituya su texto por estas líneas:

```csharp
int secret = Random.Shared.Next(1, 11);
int guess = 0;
while (guess != secret)
{
    Console.Write("Un número del 1 al 10: ");
    int.TryParse(Console.ReadLine(), out guess);
    Console.WriteLine(guess < secret ? "Demasiado pequeño" : guess > secret ? "Demasiado grande" : "¡Correcto!");
}
```

## 3. Ejecutar el programa {#run}

Presione F5. El programa pide un número en el panel "Terminal". Haga clic allí, escriba un número y presione Entrar, hasta dar con el correcto.

Botón en el IDE: **Iniciar depuración**

## 4. Detenerse en un punto de interrupción {#breakpoint}

Haga clic en el margen a la izquierda de la línea con int.TryParse para poner un punto de interrupción y presione F5. El programa se detiene en esa línea. Señale secret y sabrá el número antes de adivinar. F5 continúa, F10 pasa a la línea siguiente.

## Más información {#read-more}

- [Su primer proyecto](../first-project.md)
- [Depuración](../debugging.md)
