<!-- Generado a partir de OpenDevelop por scripts/generate-walkthroughs.mjs. No lo edite: cambie el texto en el IDE. -->

# Escribir una aplicación web con Blazor

Cree una página que reacciona al usuario, en C# y sin JavaScript.

Esta es la guía paso a paso **Escribir una aplicación web con Blazor** del IDE. En él, **Ayuda > Guías paso a paso** muestra los mismos pasos y marca lo que ya hizo. No está en la versión web.

## 1. Crear una aplicación Blazor {#create}

Elija "Aplicación web Blazor" (Blazor Web App), escriba un nombre y cree la solución.

Botón en el IDE: **Nueva solución**

## 2. Ver las páginas de ejemplo {#run}

Presione F5. La aplicación se abre en el navegador. El botón de la página Counter ejecuta el método de C# que está en Components/Pages/Counter.razor.

Botón en el IDE: **Iniciar depuración**

## 3. Agregar una página {#page}

Detenga el programa con Mayús+F5. En la carpeta Components/Pages, cree un archivo vacío llamado Greeting.razor y escriba en él estas líneas:

```razor
@page "/greeting"
@rendermode InteractiveServer

<h1>Greeting</h1>

<input @bind="name" @bind:event="oninput" />
<p>Hello, @name!</p>

@code {
    string name = "world";
}
```

@bind conecta el cuadro de texto con la variable en ambos sentidos.

## 4. Agregar un vínculo a la página {#link}

Abra Components/Layout/NavMenu.razor y agregue estas líneas encima de \</nav>:

```xml
<div class="nav-item px-3">
    <NavLink class="nav-link" href="greeting">Greeting</NavLink>
</div>
```

Presione F5, elija Greeting y escriba un nombre. El texto de abajo cambia con cada tecla.

Después marque este paso como hecho.

## 5. Detenerse en un punto de interrupción {#breakpoint}

En Counter.razor, haga clic en el margen a la izquierda de la línea con currentCount++ para poner un punto de interrupción. Presione F5 y haga clic en el botón de la página Counter: el programa se detiene en esta línea. F5 continúa.

## Más información {#read-more}

- [Web projects](../../../manual/web-projects.md)
