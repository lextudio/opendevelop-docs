<!-- Generado a partir de OpenDevelop por scripts/generate-walkthroughs.mjs. No lo edite: cambie el texto en el IDE. -->

# Depuración avanzada

Condiciones, puntos de registro, excepciones, hilos, Hot Reload y más.

Esta es la guía paso a paso **Depuración avanzada** del IDE. En él, **Ayuda > Guías paso a paso** muestra los mismos pasos y marca lo que ya ha hecho. No está en la versión web.

## 1. Prepare un programa {#prepare}

Cree un programa de consola en C# y sustituya el texto de Program.cs por estas líneas:

```csharp
int total = 0;
for (int i = 1; i <= 100; i++)
    total += Square(i);
Console.WriteLine(total);

static int Square(int n)
{
    return n * n;
}
```

## 2. Deténgase solo cuando importe {#condition}

Haga clic en el margen a la izquierda de la línea con total += Square(i) para poner un punto de interrupción y después haga clic en él con el botón derecho. Elija «Condicional», escriba i == 50 y pulse F5. El programa se detiene solo en la vuelta 50.

## 3. Examine y cambie valores {#inspect}

Ponga el cursor en total y pulse Mayús+F9. «Inspección rápida» muestra su valor y también evalúa expresiones como total / i. En el panel «Variables locales» (Ver > Depurar > Variables locales) puede dar otro valor a i; el programa sigue con él.

## 4. Avance hasta donde quiera {#step}

F11 entra en Square, Mayús+F11 vuelve a salir y F10 pasa por encima de una llamada. Haga clic con el botón derecho en una línea y elija «Ejecutar hasta el cursor» para llegar allí de una vez, o «Establecer la instrucción siguiente» para continuar desde allí sin ejecutar las líneas intermedias.

## 5. Escriba en la salida en lugar de detenerse {#log}

Haga clic con el botón derecho en el punto de interrupción, borre la condición, elija «Registrar» y escriba este texto:

```text
{i}: {total}
```

Pulse F5. El programa no se detiene y el panel «Salida» muestra los valores de cada vuelta.

## 6. Deténgase en las excepciones {#exceptions}

El depurador se detiene en una excepción que nadie controla y muestra una ficha con su tipo y su mensaje. Para detenerse también en las controladas, active «Pausar en excepciones controladas» en Herramientas > Opciones > Depuración. «Seleccione excepciones» determina en cuáles.

## 7. Vea los hilos y las tareas {#threads}

Mientras un programa está en pausa, Ver > Depurar tiene paneles para ello: «Pilas paralelas» dibuja las llamadas de todos los hilos en una sola imagen, «Tareas» enumera el trabajo asincrónico sin terminar e «Hilos» permite cambiar a un hilo o inmovilizarlo.

## 8. Cambie el código mientras se ejecuta {#hot-reload}

Detenga el programa y sustituya las líneas que están encima de Square por estas:

```csharp
while (true)
{
    Console.WriteLine(Square(3));
    Thread.Sleep(1000);
}
```

Pulse F5. Después cambie n \* n por n + n y elija Depurar > Aplicar cambios de Hot Reload. El programa en ejecución muestra el nuevo resultado.

## 9. Depure un programa que ya se ejecuta {#attach}

Depurar > Asociar al proceso se conecta a un programa .NET en ejecución, y «Desasociar» deja que siga. Depurar > Guardar volcado como conserva el estado de un programa en pausa en un archivo, que «Depurar volcado de memoria» abre más tarde.

## 10. Siga adelante {#more}

El manual describe todas las ventanas y comandos del depurador.

[Abrir el manual](../debugging.md)
