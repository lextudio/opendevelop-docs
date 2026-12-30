<!-- Generado a partir de OpenDevelop por scripts/generate-walkthroughs.mjs. No lo edite: cambie el texto en el IDE. -->

# Publique una aplicación OpenAvalon

Cree un paquete de su programa que otros puedan instalar.

Esta es la guía paso a paso **Publique una aplicación OpenAvalon** del IDE. En él, **Ayuda > Guías paso a paso** muestra los mismos pasos y marca lo que ya ha hecho. No está en la versión web.

## 1. Abra o cree el programa {#create}

Abra su proyecto OpenAvalon, o elija Archivo > Nuevo > Solución y después «OpenAvalon WPF Application».

## 2. Compruebe que funciona {#run}

Pulse F5 y pruebe el programa. Después ciérrelo.

## 3. Inicie el asistente {#wizard}

Seleccione el proyecto en el panel «Proyectos» y pulse este botón, o haga clic con el botón derecho en el proyecto y elija «Publicar». Elija qué reciben los demás: un paquete .msix se crea en Windows, un .app o .dmg en macOS y un paquete .deb en Linux y macOS.

Botón en el IDE: **Publicar**

## 4. Describa la aplicación {#about}

Escriba el nombre, el ID de la aplicación y la versión. El ID es el mismo en todas las versiones, por ejemplo com.example.myapp. Estos valores se guardan en el archivo del proyecto. Para un paquete de Linux, escriba también el mantenedor.

## 5. Decida sobre la firma {#sign}

Un paquete firmado se instala sin advertencias. Para ello necesita un certificado para Windows o un Developer ID de Apple para macOS. Puede omitir la firma mientras prueba el asistente.

## 6. Obtenga el paquete {#result}

La última página crea el paquete. «Mostrar en la carpeta» lleva al archivo. La página muestra también el comando, que puede usar en sus propios scripts.

## 7. Pruébelo en otro equipo {#try}

Instale el paquete en un equipo que no tenga el SDK de .NET. Antes de volver a publicar, aumente la versión.

## Más información {#read-more}

- [Publish a program](../../../manual/publishing.md)
