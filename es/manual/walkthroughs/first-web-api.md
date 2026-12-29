<!-- Generado a partir de OpenDevelop por scripts/generate-walkthroughs.mjs. No lo edite: cambie el texto en el IDE. -->

# Escribir una API web

Responda con JSON a las solicitudes de otros programas y depure una solicitud.

Esta es la guía paso a paso **Escribir una API web** del IDE. En él, **Ayuda > Guías paso a paso** muestra los mismos pasos y marca lo que ya ha hecho. No está en la versión web.

## 1. Crear una API web {#create}

Elija «ASP.NET Core Web API», escriba un nombre y cree la solución.

Botón en el IDE: **Nueva solución**

## 2. Añadir una dirección {#write}

Abra Program.cs desde el panel «Proyectos» y añada esta línea encima de app.Run:

```csharp
app.MapGet("/hello/{name}", (string name) => new { Greeting = $"Hello, {name}!", Time = DateTime.Now });
```

La parte entre llaves se toma de la dirección, y lo que usted devuelve se convierte en JSON.

## 3. Probarla {#run}

Pulse F5. El panel «Terminal» muestra la dirección del servidor, por ejemplo `http://localhost:5241`. Ábrala en el navegador con /hello/Ada al final. La respuesta contiene un saludo y la hora.

Botón en el IDE: **Iniciar depuración**

## 4. Depurar una solicitud {#breakpoint}

Detenga el programa con Mayús+F5. Haga clic en new en su línea, pulse F9 para poner allí un punto de interrupción y pulse F5. Vuelva a cargar la dirección en el navegador: el programa se detiene y el panel «Variables locales» muestra el nombre. F5 envía la respuesta.

## 5. Describir la API a los demás {#openapi}

Mientras el programa se ejecuta, abra /openapi/v1.json en el navegador. Este documento enumera todas las direcciones con sus parámetros, y otras herramientas pueden leerlo. El archivo que termina en .http contiene solicitudes de ejemplo.

Después marque este paso como hecho.

## Más información {#read-more}

- [Web projects](../../../manual/web-projects.md)
