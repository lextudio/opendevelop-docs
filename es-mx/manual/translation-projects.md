# Traducir muchos archivos a la vez

Un proyecto de traducción reúne todos los archivos con textos en un área de trabajo. Ve todos los textos de un idioma en una sola lista, con el archivo en el que están, y se usan los mismos términos en todas partes. El propio OpenDevelop se traduce con uno. Para editar un solo archivo, consulte [Traducir archivos .resx](translator.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir los pasos en el IDE, use una guía paso a paso: [Traducir un programa](walkthroughs/translate-a-program.md).
<!-- /walkthroughs -->

## Traducir OpenDevelop {#translate-opendevelop}

1. Obtenga el código fuente: clone `https://github.com/lextudio/OpenDevelop`.
2. Elija **Archivo > Abrir > Proyecto/solución** y abra `translations/OpenDevelop.transproj` dentro de él. No necesita compilar OpenDevelop.
3. Una pestaña enumera los idiomas y los archivos, y cuánto se ha avanzado en cada uno. Si no se abre sola, haga clic con el botón derecho en el proyecto en el panel **Proyectos** y elija **Traducir**.
4. Elija **Abrir** junto a su idioma.
5. Compruebe su nombre encima de la lista, en el cuadro con la imagen de una persona. Procede de su cuenta de GitHub cuando ha iniciado sesión, o si no de su configuración de Git, y puede escribir otro. Se escribe en los archivos de traducción con lo que traduzca o revise, así que cualquiera puede leerlo.
6. Seleccione un texto y lea el original y la traducción en los dos cuadros grandes de debajo de la lista. Corrija la traducción si es incorrecta. Después presione Ctrl+Entrar, o elija **Revisado, siguiente**: marca el texto como revisado y pasa al siguiente. Para dejar un texto a otra persona, presione Ctrl+Mayús+Entrar o elija **Omitir**.
7. Guarde con **Archivo > Guardar todo**. Esto escribe el archivo de traducción de su idioma, como `translations/xliff/fr.xlf`.
8. Confirme este archivo con Git, y `translations/OpenDevelop.tbx` si cambió términos, y abra una pull request.

Los archivos que lee OpenDevelop se crean a partir de los archivos de traducción cuando se compila, así que no hay nada más que cambiar. Los textos en inglés están en `StringResources.resx` y en los archivos `string-resources.json` de los complementos.

No tiene que terminar un idioma. Una pull request con unos pocos textos revisados también ayuda. Cuando vuelve a abrir el proyecto, el Traductor muestra el idioma, los filtros y el texto en el que se quedó.

### Si no usa Git {#if-you-do-not-use-git}

*Todavía no se ha probado: abrir en el IDE el proyecto desde un archivo ZIP extraído. Compilarlo de ese modo funcionó.*

Git y una pull request son la forma que recomendamos: vemos exactamente lo que cambió, y su nombre queda en el historial. Si no usa Git, puede enviar el archivo en su lugar:

1. En lugar del paso 1, descargue el [código fuente como archivo ZIP](https://github.com/lextudio/OpenDevelop/archive/refs/heads/master.zip) y extráigalo.
2. Siga los pasos 2 a 7.
3. Ponga el archivo de traducción de su idioma en un archivo ZIP. GitHub no acepta los archivos `.xlf` tal cual.
4. Adjunte el archivo ZIP a un comentario en la [incidencia de su idioma](https://github.com/lextudio/OpenDevelop/issues?q=is%3Aissue+label%3Afeature%3Alocalization+%22Translation+feedback%22), e indique qué día descargó el código fuente. Nosotros incorporamos sus cambios.

Envíe el archivo poco después de descargar el código fuente. Cuanto más espere, más textos habrán cambiado entretanto.

## Encontrar en qué trabajar {#find-what-to-work-on}

- **Comience aquí** muestra solo los textos que más ven los usuarios, como el menú principal y la Página de inicio. Es una buena primera ronda.
- **Ocultar las revisadas** excluye lo que ya está hecho. Funciona junto con los demás filtros.
- El primer cuadro muestra solo algunos textos, como los que no tienen traducción o tienen algún problema.
- **Sin revisar** en el primer cuadro muestra las traducciones que todavía no ha comprobado nadie.
- El segundo cuadro muestra solo los textos de un archivo.
- **Reference language** muestra otro idioma junto al original.

## Ver si una traducción encaja {#see-whether-a-translation-fits}

Un texto corto suele poder traducirse de varias maneras. Debajo de la lista ve lo que ayuda a decidir:

- **Where it appears** nombra los lugares del programa donde está el texto, hasta tres.
- Un texto de un menú se muestra en su menú, con las traducciones de los elementos de alrededor. Se marca una tecla de acceso que el menú tenga más de una vez. Haga clic en un elemento para ir a su texto.
- Un diagrama muestra los textos relacionados: los que tienen el mismo original o uno parecido, el mismo término o proceden de la misma zona. Señale una tarjeta para ver cómo está relacionada, y haga clic para ir allí. La flecha de la barra de herramientas vuelve atrás. El botón **Mostrar como diagrama** alterna entre el diagrama y una lista.

Una parte que no tiene nada que mostrar para un texto se oculta. El botón **Detalles de la entrada seleccionada** de la barra de herramientas lo oculta todo y lo vuelve a mostrar.

Algunos textos tienen una tecla de acceso, como `&Open`, o un marcador de posición, como `{0}`. Deje el mouse sobre el cuadro del original o de la traducción para leer qué hacer con él.

## Ver quién tradujo un texto y quién lo comprobó {#see-who-translated-a-text-and-who-checked-it}

La columna **Estado** muestra hasta dónde ha llegado cada texto, y por tanto qué queda por hacer:

| Estado | Qué hacer |
|---|---|
| **Sin traducir** | Escriba la traducción. |
| **Sin confirmar** | Compare la traducción con el original y corríjala, por ejemplo porque el texto original ha cambiado. |
| **Por revisar** | Lea la traducción y corríjala si es necesario. |
| **Revisado en parte** | Lo mismo. El texto llegó con una pull request de la que una persona comprobó solo una parte. |
| **Revisado** | Nada. Si cambia la traducción, hay que revisarla de nuevo. |

Después de cada uno de los cuatro primeros, presione Ctrl+Entrar. Haga clic en el encabezado **Estado** para ordenar la lista, con los textos que necesitan trabajo primero.

Deje el mouse sobre un estado para ver estos pasos como un pequeño diagrama. Marca el paso actual y nombra quién tradujo y quién revisó el texto, en la medida en que se sabe, y qué hacer a continuación.

**Mostrar todas las columnas** en la barra de herramientas muestra, en columnas separadas, lo que registra el archivo de traducción. Dos de ellas indican hasta qué punto puede confiar en una traducción:

| Columna | Qué indica |
|---|---|
| **Procedencia** | Quién hizo la traducción: el nombre de una persona o el nombre de una herramienta de IA. **Desconocida** significa que nada muestra quién la hizo. Una herramienta de IA cuyo modelo no se conoce se nombra como tal. |
| **Revisión** | Si la ha comprobado una persona: **Sin revisar**, **Revisado en parte** o **Revisado**, con el nombre del revisor. |

Una traducción por IA siempre se indica como tal. Normalmente permanece **Por revisar** hasta que una persona la haya leído y marcado.

La excepción: algunos textos están **Revisados** sin nombre de revisor. Son iguales a la traducción de Microsoft de la misma opción, comando o propiedad, y la nota del texto seleccionado tiene el vínculo correspondiente.

Cuando cambia el texto original, hay que volver a comprobar su traducción.

## Trabajar con los archivos de traducción {#work-with-the-translation-files}

Los traductores trabajan en un archivo por idioma, como `xliff/fr.xlf` en la carpeta del proyecto. Tiene los textos de todos los archivos del programa, y además lo que esos archivos no pueden contener: la procedencia, la revisión y las notas. El programa no lo lee. Lee sus propios archivos `.resx` y `string-resources.json`, que se escriben a partir del archivo de traducción.

En el proyecto del propio OpenDevelop los escribe la compilación, y en el repositorio solo están los archivos de traducción. Si agrega un texto en inglés a OpenDevelop, haga clic con el botón derecho en el proyecto en el panel **Proyectos**, elija **Actualizar archivos de traducción** y confirme con él los archivos `.xlf` modificados.

Los archivos de traducción son XLIFF 2.1, un formato estándar, así que una herramienta de traducción que lea XLIFF 2.1 también puede editarlos. La procedencia de un texto cambiado de ese modo es **Desconocida**, y cuenta como **Sin revisar** hasta que alguien lo marque en el Traductor.

## Usar los mismos términos {#use-the-same-terms}

Los términos están a la derecha. Cada uno tiene una traducción preferida, y puede tener otras permitidas, formas de la palabra y traducciones que no deben usarse.

- Seleccione un texto para ver los términos que contiene.
- Seleccione un término y elija el botón de filtro para ver todos los textos que lo usan. La lista indica además cuántos de ellos no siguen el término.
- Cambie la traducción preferida de un término y el Traductor enumera los textos que tienen la antigua, con el texto nuevo al lado. Desmarque la casilla de los que deban quedar como están y elija **Reemplazar seleccionados**.
- Para un idioma con desinencias, como el ruso o el finés, introduzca como forma de la palabra la parte de la palabra que nunca cambia.

Los términos están en un archivo TBX, un formato estándar que también leen otras herramientas de traducción. El botón de importación toma los términos de otro archivo TBX que usan sus textos.

## Crear un proyecto para su propia aplicación {#make-a-project-for-your-own-app}

Elija **Archivo > Nuevo > Solución** y seleccione **Translation Project**. El archivo `.transproj` nombra los archivos que se van a traducir:

```xml
<ItemGroup>
  <TranslationSource Include="**/*.resx" Exclude="**/bin/**;**/obj/**" />
</ItemGroup>
```

Nombra los archivos con los textos originales. Las traducciones, como `Text.fr.resx` para `Text.resx`, se encuentran por su nombre, y un archivo que falte se crea con su primera traducción. `<Languages>` enumera los idiomas, como `de;fr`. Cuando está vacío, el proyecto tiene los idiomas que tienen sus archivos.

`<XliffFolder>` nombra la carpeta de los archivos de traducción. Un proyecto nuevo ya la tiene. Agregue esta línea a un `<PropertyGroup>` de uno más antiguo:

```xml
<XliffFolder>xliff</XliffFolder>
```

Sin ella, el proyecto no tiene archivos de traducción y el Traductor no muestra quién tradujo y quién comprobó un texto.

### Mantener iguales ambos tipos de archivos {#keep-both-kinds-of-files-the-same}

En un proyecto creado a partir de la plantilla, ponga en el repositorio los archivos de traducción y los archivos del programa. Guardar un idioma en el Traductor escribe ambos. Para hacerlo a mano, haga clic con el botón derecho en el proyecto en el panel **Proyectos**:

- **Actualizar archivos de traducción** incorpora los textos que se han agregado, cambiado o quitado en los archivos del programa, por ejemplo después de traer nuevos commits.
- **Escribir archivos del programa** escribe los archivos del programa a partir de los archivos de traducción, por ejemplo después de editar un archivo `.xlf` con otra herramienta.

Si una traducción se cambió en ambos sitios, se conserva el texto del archivo del programa y hay que volver a comprobarlo. El otro está en la nota del texto.

### Conservar solo los archivos de traducción {#keep-only-the-translation-files}

Con el paquete [LeXtudio.Translation.Sdk](https://www.nuget.org/packages/LeXtudio.Translation.Sdk), la compilación crea los archivos `.resx` de los demás idiomas, como en el proyecto del propio OpenDevelop. En el repositorio quedan entonces solo los archivos `.xlf`. El paquete es una versión preliminar. La plantilla **Translation Project** no lo usa, así que cambie el proyecto a mano:

1. Si su programa ya tiene traducciones, elija primero **Actualizar archivos de traducción**, para que los archivos `.xlf` las tengan todas. Confirme los archivos `.xlf` y después elimine los archivos antiguos de los demás idiomas, como `Texts.fr.resx`. Si se quedan, la compilación del programa se detiene con el error MSB3577, porque cada idioma está dos veces.
2. Nombre el SDK y su versión en la primera línea del archivo `.transproj`, y enumere los idiomas. Este ejemplo está en una carpeta `translations` junto a la carpeta `App` del programa:

   ```xml
   <Project Sdk="LeXtudio.Translation.Sdk/0.1.0-preview.12.1">
     <PropertyGroup>
       <Languages>de;fr</Languages>
       <TranslationRoot>..</TranslationRoot>
     </PropertyGroup>
     <ItemGroup>
       <TranslationSource Include="../App/Resources/*.resx" />
     </ItemGroup>
   </Project>
   ```

   `<TranslationRoot>` es una carpeta que tiene debajo todos los archivos con los textos originales.
3. Agregue este destino al archivo de proyecto del programa. La carpeta de `Link` es la que tiene el archivo `.resx` original:

   ```xml
   <Target Name="AddTranslations" BeforeTargets="AssignTargetPaths">
     <MSBuild Projects="../translations/App.transproj" RemoveProperties="TargetFramework;RuntimeIdentifier;OutputPath">
       <Output TaskParameter="TargetOutputs" ItemName="Translation" />
     </MSBuild>
     <ItemGroup>
       <EmbeddedResource Include="@(Translation)" Link="Resources\%(Filename)%(Extension)" />
     </ItemGroup>
   </Target>
   ```

4. Compile el programa y compruebe que muestra las traducciones. La compilación escribe los archivos de los demás idiomas debajo de `obj/culture`, en la carpeta del proyecto de traducción.

OpenDevelop tiene el SDK incluido. `dotnet build` lo toma de nuget.org y necesita .NET 10 o posterior.

### Usar los términos de otro proyecto {#use-the-terms-of-another-project}

Una extensión debería usar las mismas palabras que el programa que amplía. Con el SDK, su proyecto de traducción puede hacer referencia al del programa:

```xml
<ItemGroup>
  <ProjectReference Include="../../App/translations/App.transproj" />
</ItemGroup>
```

- Los términos del otro proyecto cuentan aquí también. Solo se pueden cambiar allí.
- Un término pertenece a un solo proyecto. Si una palabra está en ambas listas, la compilación se detiene con el error LXTR005, que la nombra. Quítela de su propia lista.
- Sin `<Languages>`, el proyecto tiene los idiomas del otro.
- Los textos del otro proyecto se quedan allí. Aquí ni se compilan ni se cuentan.

Esto necesita la versión 0.1.0-preview.12.1 del SDK o una posterior.
