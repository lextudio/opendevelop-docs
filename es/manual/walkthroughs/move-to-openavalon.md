<!-- Generado a partir de OpenDevelop por scripts/generate-walkthroughs.mjs. No lo edite: cambie el texto en el IDE. -->

# Ejecutar un programa WPF o Windows Forms en todos los sistemas

Pase un programa de WPF o Windows Forms de Microsoft a OpenAvalon. En muchos programas es una sola línea.

Esta es la guía paso a paso **Ejecutar un programa WPF o Windows Forms en todos los sistemas** del IDE. En él, **Ayuda > Guías paso a paso** muestra los mismos pasos y marca lo que ya ha hecho. No está en la versión web.

## 1. Preparar el programa {#prepare}

Haga commit de su trabajo para poder volver atrás. El proyecto debe ser de estilo SDK y tener como destino .NET 10 o .NET 11. Si el programa es más antiguo, actualícelo primero en Windows y compruebe que sigue funcionando. Después marque este paso como hecho.

## 2. Cambiar una línea {#line}

Abra la solución. En el panel «Proyectos», haga clic con el botón derecho en el proyecto y elija «Editar archivo de proyecto». Sustituya la primera línea por esta, no cambie nada más y guarde el archivo:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.244">
```

## 3. Compilarlo {#build}

Pulse Ctrl+Mayús+B. La primera compilación descarga OpenAvalon. Su XAML y su código quedan como están. Si la compilación informa de un error, búsquelo en la guía del último paso. Después marque este paso como hecho.

## 4. Ver el diseño {#design}

Abra una ventana o un formulario. La vista de diseño lo muestra, también en macOS y Linux. Después marque este paso como hecho.

## 5. Ejecutar el programa {#run}

Pulse F5 y pruebe cada ventana. Si puede, pruebe el programa también en un segundo sistema.

Botón en el IDE: **Iniciar depuración**

## 6. Siga adelante {#more}

La guía enumera lo que necesita más trabajo, como las llamadas directas a Windows y los controles de otras empresas.

[Abrir la guía](../../ui-framework/migrating.md)

## Más información {#read-more}

- [OpenAvalon](../../ui-framework/openavalon.md)
