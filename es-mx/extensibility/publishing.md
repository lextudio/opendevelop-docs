# Empaquetado y publicación

Las extensiones se publican como archivos `.odaddin` en GitHub Releases. No hay registro ni aprobación central.

Las extensiones necesitan OpenDevelop 6.0.0 o posterior, así que indíquelo en su README y en sus notas de la versión.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir los pasos en el IDE, use una guía paso a paso: [Publicar un complemento](../manual/walkthroughs/publish-extension.md).
<!-- /walkthroughs -->

## Crear el paquete {#create-the-package}

```bash
dotnet build -c Release -t:PackOdAddin \
  -p:OpenDevelopDistributionBuild=true \
  -p:OpenDevelopAddinReleaseVersion=1.2.3
```

El resultado es `bin/odaddin/<project name>.odaddin`. La versión se escribe en el manifiesto automáticamente. Debe ser una [versión semántica](https://semver.org/) como `1.2.3` o `1.2.3-rc.1`.

Para probar el paquete, elija **Instalar desde archivo...** en el Administrador de complementos.

## Publicarlo {#publish-it}

Cree una versión (release) en un repositorio **público** de GitHub. Su etiqueta es `v` seguida de la versión del paquete:

```bash
gh release create v1.2.3 bin/odaddin/MyExtension.odaddin
```

- La etiqueta y la versión del paquete deben coincidir. De lo contrario, OpenDevelop no lo instala.
- Mantenga el mismo nombre de archivo en todas las versiones. OpenDevelop lo usa para reconocer la extensión.
- Una versión puede contener varias extensiones. En ese caso comparten su número de versión.
- Marque las versiones de prueba como versiones preliminares. Una versión final de OpenDevelop solo las muestra cuando **Mostrar versiones preliminares** está marcado en el Administrador de complementos.

## Cómo la instalan los usuarios {#how-users-install-it}

Los usuarios agregan su repositorio, como `owner/repo`, en **Herramientas > Opciones > Complementos > Repositorios de confianza**. Después, el Administrador de complementos ofrece sus extensiones y las actualizaciones. Diga a los usuarios por qué pueden confiar en usted, porque una extensión se ejecuta con todos los permisos de estos, incluso en un proceso propio.

## Otras formas de publicar {#other-ways-to-publish}

Las extensiones útiles con licencia MIT se pueden proponer para [opendevelop-addins](https://github.com/lextudio/opendevelop-addins), que es de confianza de forma predeterminada. Proponga una con una incidencia "New add-in proposal" en [lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose). La aprobación no está garantizada. La [guía de contribución de OpenDevelop](https://github.com/lextudio/OpenDevelop/blob/master/CONTRIBUTING.md) compara las opciones.
