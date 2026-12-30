<!-- Generado a partir de OpenDevelop por scripts/generate-walkthroughs.mjs. No lo edite: cambie el texto en el IDE. -->

# Su primera página web

Escriba un pequeño servidor web y abra su página en el navegador.

Esta es la guía paso a paso **Su primera página web** del IDE. En él, **Ayuda > Guías paso a paso** muestra los mismos pasos y marca lo que ya hizo. No está en la versión web.

## 1. Crear un proyecto web {#create}

Elija "ASP.NET Core Empty", escriba un nombre y cree la solución.

Botón en el IDE: **Nueva solución**

## 2. Escribir la página {#write}

Abra Program.cs desde el panel "Proyectos". Sustituya la línea con app.MapGet por esta:

```csharp
app.MapGet("/", () => Results.Content("<h1>Hello!</h1>", "text/html; charset=utf-8"));
```

## 3. Ejecutar el programa {#run}

Presione F5. El servidor web se inicia y su página se abre en el navegador.

Botón en el IDE: **Iniciar depuración**

## 4. Agregar una segunda dirección {#address}

Detenga el programa con Mayús+F5 y agregue esta línea encima de app.Run:

```csharp
app.MapGet("/time", () => DateTime.Now.ToString());
```

Presione F5 otra vez y agregue /time a la dirección en el navegador. Cada vez que cargue la página, mostrará la nueva hora. Después marque este paso como hecho.

## Más información {#read-more}

- [Web projects](../../../manual/web-projects.md)
