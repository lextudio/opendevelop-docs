<!-- Generado a partir de OpenDevelop por scripts/generate-walkthroughs.mjs. No lo edite: cambie el texto en el IDE. -->

# Escriba un complemento sencillo

Agregue un comando propio al menú Herramientas de OpenDevelop.

Esta es la guía paso a paso **Escriba un complemento sencillo** del IDE. En él, **Ayuda > Guías paso a paso** muestra los mismos pasos y marca lo que ya hizo. No está en la versión web.

## 1. Cree el proyecto del complemento {#create}

Elija "OpenDevelop Extension", escriba un nombre y cree la solución.

Botón en el IDE: **Nueva solución**

## 2. Revise el comando {#look}

Abra HelloCommand.cs desde el panel "Proyectos". \[Contribution\] le indica a la compilación que la clase agrega algo al IDE. CommandConfiguration tiene el nombre del comando y su menú. ExecuteCommandAsync se ejecuta cuando el usuario lo elige.

## 3. Cambie el mensaje {#change}

En ExecuteCommandAsync, reemplace "Hello from" por un texto propio.

## 4. Pruebe el complemento {#run}

Presione F5. Se inicia un segundo OpenDevelop con su complemento y con su propia configuración. Elija su comando en su menú Herramientas.

Botón en el IDE: **Iniciar depuración**

## 5. Depure el complemento {#breakpoint}

Haga clic en el margen a la izquierda de la línea que empieza con "string document" para poner un punto de interrupción y vuelva a elegir su comando en el segundo OpenDevelop. El primero muestra dónde se detuvo.

## 6. Siga adelante {#more}

La guía muestra cómo agregar ventanas de herramientas, opciones, funciones del editor y textos en varios idiomas, y cómo publicar su complemento.

[Abrir la guía](../../../extensibility/getting-started.md)
