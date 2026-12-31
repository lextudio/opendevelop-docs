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
<PackageReference Include="Newtonsoft.Json" Version="13.0.4" />
```

El paquete se restaura la próxima vez que compile. **Proyecto > Restaurar paquetes** descarga los paquetes a los que hace referencia un proyecto sin compilar. Hasta entonces, la pestaña **Instalados** dice "Not restored yet" para el paquete.

**Restaurar paquetes** usa el SDK que eligió en **Herramientas > Opciones > General > .NET SDK**. No se ejecuta en [Modo restringido](workspace-trust.md). Probé ambas cosas en macOS.

## Quitar o actualizar un paquete {#remove-or-update-a-package}

La pestaña **Instalados** enumera los paquetes del proyecto. Haga clic en **Quitar** en una fila para sacar un paquete; su línea se elimina del archivo de proyecto. La pestaña **Actualizaciones** enumera los paquetes que tienen una versión más reciente. En la prueba estaba vacía, así que no se probó la actualización.

La ventana tiene más pestañas: **Recientes**, **Dependencias**, **Consolidar** y **Paquetes centrales**. No se probaron.

## Orígenes de paquetes {#package-sources}

La lista desplegable situada sobre el cuadro de búsqueda elige dónde busca. La lista es la de **Herramientas > Opciones > Administración de paquetes > Orígenes de paquetes**. Marque **Incluir versiones preliminares** para ver versiones preliminares; esto no se probó.

## La comprobación de firmas {#signatures}

NuGet comprueba la firma de un paquete antes de instalarlo. Cuando esta comprobación falla en su computadora aunque el paquete sea bueno, puede desactivarla, en macOS y Linux: marque **No comprobar las firmas de los paquetes NuGet** en **Herramientas > Opciones > Administración de paquetes > General**. Sin la comprobación, nadie advierte un paquete falsificado o alterado, así que déjela activada a menos que necesite esto. En Windows, NuGet siempre comprueba. No probé esta opción.

## La Consola del administrador de paquetes {#the-package-manager-console}

**Ver > Consola del Administrador de paquetes** abre una pestaña del panel **Terminal** llamada "Package Manager Console" con el nombre del proyecto. Se abrió y mostró un símbolo del sistema vacío. No se probó qué acepta.
