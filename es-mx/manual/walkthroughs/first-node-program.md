<!-- Generado a partir de OpenDevelop por scripts/generate-walkthroughs.mjs. No lo edite: cambie el texto en el IDE. -->

# Escribir un programa en TypeScript

Cree, ejecute y depure un programa para Node.js. Node.js debe estar instalado.

Esta es la guía paso a paso **Escribir un programa en TypeScript** del IDE. En él, **Ayuda > Guías paso a paso** muestra los mismos pasos y marca lo que ya hizo. No está en la versión web.

## 1. Crear un programa {#create}

Elija Archivo > Nuevo > Solución. En la ventana, elija "Node Project", ponga el lenguaje en TypeScript, escriba un nombre y cree la solución.

## 2. Escriba el programa {#write}

Abra index.ts en la carpeta src y reemplace su texto con estas líneas:

```typescript
const words = ["pear", "apple", "fig"];

function longest(list: string[]): string {
    return list.reduce((a, b) => (b.length > a.length ? b : a));
}

console.log(longest(words));
```

Los nombres completados y las marcas de error vienen del servidor de lenguaje de TypeScript, que se instala una sola vez. Guarde el archivo, abra el panel "Terminal", ejecute esta línea y reinicie OpenDevelop:

```bash
npm install -g typescript
```

Sin el servidor, el editor solo colorea el texto. En ese caso, omita el paso siguiente.

## 3. Dejar que el compilador encuentre un error {#type}

Agregue el número 7 a la lista words. El editor marca un error donde words se pasa a longest, porque la función solo acepta textos. Quite el número de nuevo.

Después marque este paso como hecho.

## 4. Ejecutar el programa {#run}

Presione F5. La primera compilación descarga el compilador de TypeScript con npm, por eso tarda más. El programa muestra apple en el panel "Salida".

## 5. Detenerse en un punto de interrupción {#breakpoint}

Haga clic en el margen a la izquierda de la línea con return para poner un punto de interrupción y presione F5. El programa se detiene allí y el panel "Variables locales" (Ver > Depurar > Variables locales) muestra list. F5 continúa.

## Más información {#read-more}

- [Proyectos y soluciones](../projects.md#node-projects)
- [Depuración](../debugging.md)
