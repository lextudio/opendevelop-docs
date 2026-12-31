# Complementos

Los complementos agregan características a OpenDevelop, como un diseñador o un lenguaje. OpenDevelop incluye muchos. El **Administrador de complementos** instala más, y también puede actualizarlos y quitarlos.

Ábralo con **Herramientas > Administrador de complementos**.

![El Administrador de complementos](../../manual/images/addin-manager.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir los pasos en el IDE, use una guía paso a paso: [Publicar un complemento](walkthroughs/publish-extension.md).
<!-- /walkthroughs -->

## Las listas {#the-lists}

El administrador tiene tres listas:

- **Instalados** muestra los complementos que usted instaló. Seleccione **Mostrar complementos preinstalados** para ver también los que vienen con OpenDevelop.
- **Disponibles** muestra los complementos que puede instalar.
- **Actualizaciones** muestra versiones más recientes de los complementos que tiene.

Escriba en el cuadro **Buscar** para filtrar una lista.

## Instalar un complemento {#install-an-addin}

Seleccione un complemento en **Disponibles** y elija **Instalar**. Para instalar un complemento desde un archivo, elija **Instalar desde archivo** y seleccione su archivo `.odaddin` o `.addin`. Cuando abre un archivo `.odaddin` con **Archivo > Abrir > Archivo**, OpenDevelop pregunta también si quiere instalarlo; no lo he probado. Un cambio surte efecto después de reiniciar OpenDevelop. Un complemento se desactiva con **Deshabilitar** y se quita con **Desinstalar**.

## De dónde vienen los complementos {#where-addins-come-from}

El administrador enumera los complementos que publican en GitHub los repositorios en los que usted confía. OpenDevelop 6.0 confía desde el principio en `lextudio/opendevelop-addins`. Agregue otros en **Herramientas > Opciones > Complementos > Repositorios de confianza**, como `owner/repository`. **Herramientas > Opciones > Complementos > General** tiene la opción de buscar actualizaciones automáticamente.

Un complemento se ejecuta dentro de OpenDevelop con todos sus permisos, así que puede hacer todo lo que usted puede hacer. Confíe solo en repositorios cuyos autores conozca.

Un complemento que no es compatible con su sistema se rechaza al instalarlo, con un mensaje que indica los sistemas compatibles.

## Complementos del repositorio opendevelop-addins {#addins-from-the-opendevelop-addins-repository}

El repositorio `lextudio/opendevelop-addins` publica los complementos que no vienen en el paquete de OpenDevelop, como un cliente HTTP, un generador de perfiles, cobertura de código, proyectos de C++ y el Diseñador de flujos de trabajo. Son menos estables y reciben menos soporte que los complementos que vienen con OpenDevelop. [Complementos adicionales (versión preliminar)](extra-addins.md) los enumera e indica lo que se observó al probarlos.

## Escriba el suyo {#write-your-own}

Consulte la [guía de extensibilidad](../extensibility/README.md).
