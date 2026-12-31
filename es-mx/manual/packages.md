# Paquetes NuGet

Un paquete NuGet es una biblioteca que agrega a un proyecto. OpenDevelop agrega, actualiza y quita paquetes en la ventana **Administrar paquetes** y escribe el resultado en el archivo de proyecto.

Estos pasos se probaron en macOS con un proyecto de Windows Forms y el origen de paquetes nuget.org.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir los pasos en el IDE, use una guía paso a paso: [Use un paquete NuGet](walkthroughs/use-a-package.md).
<!-- /walkthroughs -->

## Agregar un paquete {#add-a-package}

1. Seleccione el proyecto en el panel **Proyectos**.
2. Elija **Proyecto > Administrar paquetes...**. La ventana se abre con la pestaña **Disponibles** y una lista de paquetes populares.
3. Escriba un nombre en el cuadro de búsqueda y presione Entrar, o elija un paquete de la lista. El panel de la derecha muestra los detalles del paquete seleccionado, como el autor, la versión, la licencia y las dependencias.
4. Haga clic en **Agregar** en la fila del paquete.

![La ventana Administrar paquetes con la pestaña Disponibles](../../manual/images/manage-packages.png)

OpenDevelop agrega una línea al archivo de proyecto, por ejemplo:

```xml
<PackageReference Include="Serilog" Version="4.4.2" />
```

El paquete se restaura la próxima vez que compile. **Proyecto > Restaurar paquetes** descarga los paquetes a los que hace referencia un proyecto sin compilar. Hasta entonces, la pestaña **Instalados** dice "Not restored yet" para el paquete.

**Restaurar paquetes** usa el SDK que eligió en **Herramientas > Opciones > General > .NET SDK**. No se ejecuta en [Modo restringido](workspace-trust.md). Probé ambas cosas en macOS.

## Quitar o actualizar un paquete {#remove-or-update-a-package}

La pestaña **Instalados** enumera los paquetes del proyecto. Haga clic en **Quitar** en una fila para sacar un paquete; su línea se elimina del archivo de proyecto. La pestaña **Actualizaciones** enumera los paquetes que tienen una versión más reciente. En la prueba estaba vacía, así que no se probó la actualización.

La ventana tiene más pestañas: **Recientes**, **Dependencias**, **Consolidar** y **Paquetes centrales**. No se probaron.

## Paquetes de toda la solución {#solution-packages}

A partir de la versión 6.0.1, **Administrar paquetes** también funciona en todos los proyectos a la vez. Seleccione la solución en el panel **Proyectos**, haga clic derecho en ella y elija **Administrar paquetes...**. Funciona en los proyectos de estilo SDK. Una solución con un solo proyecto cuenta como ese proyecto.

- **Instalados** tiene una fila por cada paquete, con la versión más alta que usa algún proyecto. Los detalles muestran los proyectos y sus versiones.
- **Actualizaciones** muestra un paquete en cuanto un proyecto está atrasado. **Actualizar todo** actualiza todos los proyectos atrasados.
- **Administrar** en una fila muestra los proyectos, cada uno con una casilla. En **Instalados** y **Disponibles**, una marca significa que el proyecto tiene el paquete: márquela para instalar el paquete, desmárquela para quitarlo. Un proyecto que tiene el paquete conserva su versión. Para cambiar la versión, use **Actualizaciones** o **Consolidar**. En **Actualizaciones**, solo puede marcar proyectos que tienen una versión anterior.

Si su solución mantiene las versiones en `Directory.Packages.props`, una actualización cambia la versión compartida. Entonces también se aplica a los proyectos que no marcó, y estos se restauran en su siguiente compilación. Un proyecto con `VersionOverride` cambia solo su propia versión. Estas versiones también se muestran en el administrador de paquetes, en el panel **Proyectos** y en el panel **Propiedades**.

Un proyecto con varias entradas `PackageReference` para un mismo paquete, por ejemplo una para cada marco de destino, no se actualiza. El mensaje indica que edite el archivo del proyecto. Aquí no se admite `packages.config`.

## Mientras se ejecuta una operación {#package-operations}

A partir de la versión 6.0.1, la línea de la parte inferior de la ventana indica lo que está ocurriendo, con una barra de progreso encima. Nombra cada cambio y su número, como **Actualizando Serilog a 4.4.2 en Lib (2 de 4)**. Primero se cambian todos los proyectos y después se restauran juntos. Durante la restauración, la línea muestra el tiempo y la última línea de la salida.

Presione **Cancelar** junto a la línea, o Escape, para detener. Lo que ya esté restaurado en ese momento se conserva y lo demás se revierte. Cerrar la ventana no cancela.

Si no se puede restaurar un proyecto, su archivo vuelve a ser como antes, igual que en Visual Studio. Los demás proyectos conservan los cambios. En `Directory.Packages.props`, las versiones que usa el proyecto con error se revierten, para todos los proyectos. OpenDevelop no sobrescribe un archivo que tenga otros cambios, y el mensaje lo indica.

## Orígenes de paquetes {#package-sources}

La lista desplegable situada sobre el cuadro de búsqueda elige dónde busca. La lista es la de **Herramientas > Opciones > Administración de paquetes > Orígenes de paquetes**. Marque **Incluir versiones preliminares** para ver versiones preliminares; esto no se probó.

## La comprobación de firmas {#signatures}

NuGet comprueba la firma de un paquete antes de instalarlo. Cuando esta comprobación falla en su computadora aunque el paquete sea bueno, puede desactivarla, en macOS y Linux: marque **No comprobar las firmas de los paquetes NuGet** en **Herramientas > Opciones > Administración de paquetes > General**. Sin la comprobación, nadie advierte un paquete falsificado o alterado, así que déjela activada a menos que necesite esto. En Windows, NuGet siempre comprueba. No probé esta opción.

## La Consola del administrador de paquetes {#the-package-manager-console}

**Ver > Consola del Administrador de paquetes** abre una pestaña del panel **Terminal** llamada "Package Manager Console" con el nombre del proyecto. Se abrió y mostró un símbolo del sistema vacío. No se probó qué acepta.
