# Traducir archivos .resx

El Traductor edita las traducciones de una aplicación. Abre un archivo de referencia cultural, como `Text.fr.resx`, que está junto al archivo con los textos originales, `Text.resx`. Elija la pestaña **Traductor** del archivo. También edita archivos `.po` de gettext.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir los pasos en el IDE, use una guía paso a paso: [Traducir un programa](walkthroughs/translate-a-program.md).
<!-- /walkthroughs -->

## Qué muestra {#what-it-shows}

Cada fila es un texto, con el original, su traducción y un estado. Un texto sin traducción está **Sin traducir**.

El Traductor además comprueba las traducciones: marcadores de posición rotos, como un `{0}` perdido, las palabras de un glosario y las traducciones que difieren entre sí. Mantiene un estado de revisión, reemplaza texto tras una vista previa, muestra otro idioma junto al original como referencia y puede traducir las entradas que faltan con el agente que haya elegido en [Chat](chat.md). Al traducir se envían los textos al servicio de ese agente. Lea las traducciones automáticas antes de publicarlas.

## Qué se probó {#what-was-tried}

En macOS con Apple silicon, con una versión de prueba de 6.0.0, mediante la automatización del IDE: un archivo en francés con uno de dos textos traducidos se contó como tal, se informó del `{0}` perdido y el Traductor planificó la traducción del texto que faltaba. No ejecuté la traducción. No se probaron el glosario, la revisión, el reemplazo ni las funciones de referencia, ni tampoco Windows y Linux.
