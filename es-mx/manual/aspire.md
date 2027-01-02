# Aspire

[Aspire](https://aspire.dev/) inicia un conjunto de servicios desde un proyecto de C#, el **AppHost**. El complemento Aspire crea este tipo de aplicaciones y las ejecuta desde OpenDevelop, con su propia herramienta de línea de comandos `aspire`.

> **Nuevo y en versión preliminar.** El complemento forma parte de la versión `v6.0.2` de [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) y funciona con OpenDevelop 6.0.0 y posteriores. Instálelo desde el **Administrador de complementos**, como describe [Complementos adicionales](extra-addins.md).

## Qué necesita {#what-you-need}

- La **CLI de Aspire**. Consulte [cómo instalarla](https://aspire.dev/get-started/install-cli/). Usé la versión 17.0.2.
- El SDK de .NET.
- Docker o Podman solo para los recursos que se ejecutan en contenedores, como una caché Redis.

OpenDevelop busca `aspire` en la ruta de **Herramientas > Opciones > Herramientas > Aspire**, después en la variable `OD_ASPIRE` y después en `PATH` y en las carpetas de instalación habituales. La CLI usa el SDK de .NET que eligió en **Herramientas > Opciones > .NET SDK**. En una carpeta en la que no confía, **Agregar compatibilidad con Aspire**, **Ejecutar** y **Agregar una integración** no se ejecutan.

## Empezar con Aspire {#start-with-aspire}

**Una aplicación nueva.** Elija **Archivo > Nueva aplicación Aspire...**, o el mismo botón en la ventana Aspire. Indique una carpeta y un nombre. OpenDevelop crea la solución inicial de Aspire (un AppHost, los valores predeterminados de servicio, un front-end web y una API), la abre y convierte el AppHost en el proyecto de inicio. La primera vez también descarga las plantillas.

**Una solución existente.** Elija **Agregar compatibilidad con Aspire...** en el menú contextual de la solución, o de un proyecto web, y seleccione los proyectos que inicia Aspire. Se agrega un nuevo proyecto AppHost a la solución, que pasa a ser el proyecto de inicio. Si la solución ya tiene un AppHost, los proyectos se agregan a él. Sus proyectos de servicio no se cambian. Para conectar un servicio con otro, use usted mismo `WithReference` en el código fuente del AppHost.

## Ejecutar con F5 {#run-with-f5}

Con el AppHost como proyecto de inicio, **F5** inicia el AppHost y sus servicios .NET desde el IDE, sin el comando `aspire`. Los contenedores y los demás programas los sigue iniciando Aspire.

- El depurador se asocia a cada servicio que tenga un punto de interrupción, o que use una biblioteca que lo tenga, desde el inicio del programa. Depura el AppHost si este tiene un punto de interrupción. Sin ningún punto de interrupción, no se depura nada y la ventana Aspire lo indica.
- Para depurar un solo proyecto, haga clic con el botón derecho en él en la ventana Aspire y elija **Depurar este proyecto con F5**.
- Cuando se depura más de un programa, consulte [Depurar varios programas](debugging.md#debug-several-programs).
- **Ctrl+F5** ejecuta todo sin el depurador. **Mayús+F5** detiene el AppHost y todos los servicios.
- Un servicio que está fuera de la solución, o un único archivo de C#, se ejecuta pero no se depura.
- El navegador no se abre solo. Use **Abrir el panel de Aspire** en la ventana Aspire.
- La salida del AppHost está en el panel Salida, categoría **Aspire**. Si depura el AppHost, también está en la salida de Depurar, con el token de inicio de sesión del panel de Aspire. Quite el token antes de compartir esa salida.

## La ventana Aspire {#the-aspire-window}

Ábrala con **Herramientas > Aspire...**. La línea situada bajo la barra de herramientas muestra la versión de la CLI, el AppHost y si se está ejecutando.

| Botón o elemento de menú | Qué hace |
|---|---|
| **Ejecutar** | Ejecuta `aspire run` en el Terminal. La lista muestra entonces los recursos con su estado, su situación de mantenimiento y sus puntos de conexión. |
| **Detener** | Detiene el AppHost y sus recursos. |
| **Asociar el depurador** | Se asocia al proyecto .NET seleccionado. Los puntos de interrupción funcionan a partir de ese momento, no desde el inicio del programa. |
| **Seguir los registros del recurso seleccionado** | Abre una pestaña del Terminal con los registros. |
| **Agregar una integración** | Ejecuta `aspire add` en el Terminal. |
| **Comprobar el entorno** | Ejecuta `aspire doctor` y muestra el resultado en un mensaje. |
| **Abrir el panel de Aspire** | Abre el panel de Aspire en su navegador. |

El menú contextual de un recurso también puede abrirlo en el navegador e iniciarlo, detenerlo, reiniciarlo o volver a compilarlo.

## El certificado de desarrollo HTTPS {#the-https-development-certificate}

**Ejecutar** nunca cambia aquello en lo que confía su computadora. Si el Terminal indica que el certificado de desarrollo HTTPS no es de confianza y quiere confiar en él, ejecute esto usted mismo. El sistema le pedirá la contraseña.

```bash
aspire certs trust
```

## Secretos {#secrets}

El comando `aspire describe` imprime todo el entorno de cada recurso, incluidos los secretos. Lea su salida antes de copiarla en un reporte de errores.

## Qué se probó {#what-was-tried}

En macOS con Apple silicon, una versión de prueba de 6.0.0 y la CLI de Aspire 17.0.2, sin un runtime de contenedores, mediante la automatización del IDE. Las comprobaciones están en `tests/check-aspire.py`.

- **Agregar compatibilidad con Aspire** en una solución con dos proyectos web, **Ejecutar**, asociar el depurador y detenerse en un punto de interrupción, y **Detener**.
- **Archivo > Nueva aplicación Aspire**, ejecutado como comando y sin hacer clic con el mouse.
- **Seguir los registros** y **Agregar una integración** abrieron sus pestañas del Terminal. No leí los registros ni agregué una integración.

Con una versión de prueba posterior, también se probó F5 con un punto de interrupción en cada uno de dos servicios: ambos se depuraron y se detuvieron en su línea, y **Detener** los finalizó. El resto de [Ejecutar con F5](#run-with-f5) no se probó.

No probado: el botón para una aplicación nueva, el menú de un solo proyecto, los botones del panel de Aspire y de los puntos de conexión, el resultado de **Comprobar el entorno**, iniciar y detener recursos individuales, la página de opciones, los recursos en contenedores, Windows y Linux.
