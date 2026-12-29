<!-- Generado a partir de OpenDevelop por scripts/generate-walkthroughs.mjs. No lo edite: cambie el texto en el IDE. -->

# Publicar un complemento

Empaquete su complemento, pruebe el paquete y permita que otros lo instalen desde GitHub.

Esta es la guía paso a paso **Publicar un complemento** del IDE. En él, **Ayuda > Guías paso a paso** muestra los mismos pasos y marca lo que ya ha hecho. No está en la versión web.

## 1. Abrir su complemento {#open}

Abra la solución de un complemento que funcione. La guía «Escriba un complemento sencillo» muestra cómo escribir uno.

## 2. Empaquetarlo {#pack}

Haga clic con el botón derecho en el proyecto, elija «Abrir en terminal» y escriba este comando:

```bash
dotnet build -c Release -t:PackOdAddin -p:OpenDevelopDistributionBuild=true -p:OpenDevelopAddinReleaseVersion=1.0.0
```

La carpeta bin/odaddin contiene ahora un archivo con el nombre del proyecto que termina en .odaddin.

Después marque este paso como hecho.

## 3. Probar el paquete {#test}

Abra Herramientas > Administrador de Complementos, elija «Instalar desde archivo» y seleccione el archivo. Reinicie OpenDevelop y pruebe su complemento como lo harán sus usuarios.

Después marque este paso como hecho.

## 4. Publicarlo en GitHub {#release}

Ponga el código en un repositorio público de GitHub. Cree allí una versión con la etiqueta v1.0.0 y adjunte el archivo, en el sitio web o con la CLI de GitHub:

```bash
gh release create v1.0.0 bin/odaddin/MyExtension.odaddin
```

La etiqueta debe coincidir con la versión del paquete.

Después marque este paso como hecho.

## 5. Explicar a otros cómo instalarlo {#users}

Los usuarios escriben su repositorio como owner/name en Herramientas > Opciones > Complementos > Repositorios de confianza. El Administrador de Complementos ofrece entonces su complemento y sus actualizaciones. Un complemento tiene todos los permisos de su usuario, así que diga quién es usted.

Después marque este paso como hecho.

## 6. Seguir aprendiendo {#more}

La guía enumera las reglas de las versiones y las otras formas de publicar.

[Abrir la guía](../../../extensibility/publishing.md)

## Más información {#read-more}

- [AddIns](../../../manual/addins.md)
