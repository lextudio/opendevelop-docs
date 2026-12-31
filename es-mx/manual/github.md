# GitHub

OpenDevelop puede mostrar sus repositorios de GitHub, y clonar y abrir uno de ellos. Esta página trata de la versión de escritorio. La [versión web](web.md#git) inicia sesión de forma distinta.

No necesita una cuenta de GitHub para usar OpenDevelop, y este nunca le pide que inicie sesión por sí solo.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir los pasos en el IDE, use una guía paso a paso: [Trabajar con GitHub](walkthroughs/use-github.md).
<!-- /walkthroughs -->

## Qué agrega el inicio de sesión {#what-a-sign-in-adds}

| Para hacer esto | Sin iniciar sesión | Con la sesión iniciada |
|---|---|---|
| Crear, editar, compilar y depurar proyectos | Sí | Sí |
| Clonar repositorios públicos | Sí | Sí |
| Ver y buscar sus repositorios | No | Sí |
| Clonar repositorios privados | Si Git puede iniciar sesión | Sí |
| Hacer push de cambios a GitHub | Si Git puede iniciar sesión | Si Git puede iniciar sesión |

El inicio de sesión sirve para la lista y para clonar. Cuando hace pull o push más tarde, `git` usa su propio inicio de sesión, como en un terminal.

## Clonar y abrir un repositorio {#clone-and-open-a-repository}

Necesita `git` en su computadora.

1. Elija **Archivo > Abrir repositorio de GitHub**, o el botón de la Página de inicio.
2. Seleccione uno de sus repositorios. **Buscar repositorios** y la lista de propietarios acortan la lista. Para cualquier otro repositorio, escriba `owner/name` o su dirección de github.com en **Repositorio**.
3. Elija otra **Rama** o **Carpeta** si quiere.
4. Elija **Clonar**.

**Cancelar** detiene una clonación en curso y elimina su carpeta nueva.

OpenDevelop obtiene también los submódulos. Después abre la solución o, si no, un proyecto o el `README.md`. Si el repositorio ya está en la carpeta, el botón es **Abrir**.

Una carpeta nueva para OpenDevelop puede pedirle antes su [confianza](workspace-trust.md).

## Iniciar sesión {#sign-in}

1. Elija **Iniciar sesión** en el extremo derecho de la fila de menús. Una tabla muestra lo que agrega el inicio de sesión.
2. Elija allí **Iniciar sesión**. OpenDevelop muestra un código.
3. Elija **Copiar código y abrir GitHub**. Se abre su navegador.
4. Escriba el código en GitHub y autorice la aplicación **OpenDevelop Desktop**. Solo puede leer sus repositorios. La versión web usa otra aplicación.

Su imagen y su nombre sustituyen entonces a **Iniciar sesión**. Escriba solo un código que le muestre OpenDevelop, nunca uno que le envíe alguien.

OpenDevelop nunca obtiene su contraseña. Conserva el inicio de sesión en el almacén de secretos de su sistema, así que sigue con la sesión iniciada después de reiniciar:

| Sistema | Almacén |
|---|---|
| Windows | Administrador de credenciales |
| macOS | Llavero |
| Linux | El llavero de su escritorio, mediante el programa `secret-tool`. Sin ese programa, el inicio de sesión termina al cerrar OpenDevelop |

## Si falta un repositorio privado {#if-a-private-repository-is-missing}

OpenDevelop solo ve los repositorios privados a los que ha dado acceso a la aplicación:

1. Haga clic en su nombre en la fila de menús y elija **Administrar el acceso a repositorios**.
2. En GitHub, elija la cuenta u organización y después los repositorios. Es posible que una organización tenga que aprobarlo.
3. Vuelva a **Abrir repositorio de GitHub** y elija **Actualizar**.

## Cerrar sesión {#sign-out}

Haga clic en su nombre y elija **Cerrar sesión**. Esto elimina el inicio de sesión de su computadora. Para retirar además el permiso, quite **OpenDevelop Desktop** en [su configuración de GitHub](https://github.com/settings/apps/authorizations).

Esta página se escribió a partir del código fuente. Nadie ha iniciado sesión todavía con una cuenta real en la versión de escritorio, y yo tampoco he probado los demás pasos.
