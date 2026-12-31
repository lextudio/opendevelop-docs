<!-- Generado a partir de OpenDevelop por scripts/generate-walkthroughs.mjs. No lo edite: cambie el texto en el IDE. -->

# Abrir un proyecto que ya tiene

Traiga una solución o una carpeta de otro editor y después compile y ejecute el programa.

Esta es la guía paso a paso **Abrir un proyecto que ya tiene** del IDE. En él, **Ayuda > Guías paso a paso** muestra los mismos pasos y marca lo que ya ha hecho. No está en la versión web.

## 1. Abrirlo {#open}

Elija una solución (.sln o .slnx) o un archivo de proyecto. OpenDevelop trabaja con proyectos de estilo SDK: su primera línea indica un Sdk. Los proyectos más antiguos deben convertirse antes.

Botón en el IDE: **Abrir proyecto/solución**

## 2. Decidir si confía en él {#trust}

Al compilar un proyecto se puede ejecutar código de su carpeta, por eso OpenDevelop pregunta antes. Elija «Confiar en la carpeta» si sabe de dónde viene el código. En el modo restringido puede leer y editar, pero no compilar ni ejecutar. Herramientas > Confianza del área de trabajo cambia su decisión. Después marque este paso como hecho.

## 3. Compilarlo {#build}

Pulse F8. Si algo está mal, el panel «Lista de errores» lo muestra; haga doble clic en una entrada para ir al lugar. Si falta el SDK de .NET o no es el adecuado, elija otro en Herramientas > Opciones > .NET SDK. Después marque este paso como hecho.

## 4. Ejecútelo {#run}

Si la solución tiene varios programas, haga clic con el botón derecho en el que quiere iniciar en el panel «Proyectos» y elija «Establecer como Proyecto de Inicio». Después pulse F5.

Botón en el IDE: **Iniciar depuración**

## 5. O abrir una carpeta {#folder}

Archivo > Abrir > Abrir carpeta abre una carpeta sin solución, como hacen otros editores. El panel «Proyectos» muestra sus archivos y se puede iniciar un programa de Node.js o una página web de .vscode/launch.json. Después marque este paso como hecho.

## 6. Siga adelante {#more}

El manual cuenta más sobre soluciones, carpetas y proyectos antiguos.

[Abrir el manual](../projects.md)

## Más información {#read-more}

- [Su primer proyecto](../first-project.md)
- [Why OpenDevelop asks whether you trust a folder](../../../manual/workspace-trust.md)
- [The .NET runtime and the .NET SDK](../../../manual/dotnet-sdks.md)
