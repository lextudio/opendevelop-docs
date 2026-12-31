# OpenWharf {#openwharf}

OpenWharf administra contenedores. Es el complemento Container Manager de OpenDevelop por sí solo, sin el IDE. Lea primero [Herramientas independientes](README.md) para saber en qué estado está: se compiló y probó solo en macOS con Apple silicon, y todavía no hay nada que descargar.

## Qué puede hacer {#what-you-can-do}

- Ver y administrar contenedores, imágenes, volúmenes y redes.
- Ver cuánto espacio usan y limpiar lo que ya no necesite.
- Abrir una carpeta con archivos Dockerfile y Compose y editarlos en el editor de código. El editor admite los mismos nombres de archivo que [el IDE](../manual/dockerfile.md#which-files).
- Seguir las líneas de un archivo Dockerfile o Compose hasta las imágenes y los contenedores que nombran. Se hace con CodeLens encima de las líneas.

## Lo que no tiene {#what-it-does-not-have}

OpenWharf muestra solo las ventanas que necesitan estas tareas: el editor, la vista de carpetas, un terminal, las opciones y los temas. No hay proyectos, ni compilaciones, ni depurador.

## No probado {#not-tried}

- Windows y Linux.
- Cómo se comporta con un motor de contenedores distinto del que yo usé. Esta página todavía no nombra ningún requisito.

## Consulte también {#see-also}

- [Resaltado y finalización de Dockerfile](../manual/dockerfile.md): la misma compatibilidad del editor dentro del IDE.
