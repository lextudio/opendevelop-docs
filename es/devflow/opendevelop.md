# Automatizar OpenDevelop

OpenDevelop hospeda un agente de DevFlow. Un script puede iniciar el IDE, abrir un proyecto, compilarlo y leer el resultado. La documentación de OpenDevelop lo usa para hacer sus capturas de pantalla y para comprobar que existen todos los comandos de menú y métodos abreviados que nombra el manual. Los scripts están en la carpeta `tests` del [repositorio de documentación](https://github.com/lextudio/opendevelop-docs).

## Iniciar el IDE para un script {#start-the-ide-for-a-script}

Inicie el programa con estos valores:

| Valor | Por qué |
|---|---|
| Variable de entorno `DEVFLOW_AGENT_PORT=<port>` | El puerto del agente. El valor predeterminado es 9299. |
| Variable de entorno `OD_TEST_MODE=1` | Omite la pantalla de presentación y las preguntas del primer inicio. |
| Argumento `-configdir:<folder>` | Una carpeta nueva para la configuración, de modo que su propia configuración no se lee ni se cambia. |
| Argumento `-addindir:<folder>` | Carga un complemento más desde una carpeta. Opcional. |

Elija un puerto libre, espere hasta que el agente responda a `GET /api/v1/agent/status` y espere unos segundos más: una solicitud durante el inicio puede bloquear el IDE.

## Acciones del IDE {#actions-of-the-ide}

El IDE ofrece más de 500 acciones personalizadas. `GET /api/v1/invoke/actions` las enumera. Sus nombres empiezan por `od.`. Algunas de las que usaron estas páginas:

| Acción | Qué hace |
|---|---|
| `od.new-solution-dialog`, `od.new-solution-dialog.create` | Abren la ventana Nuevo proyecto, y la rellenan y envían. |
| `od.open-solution`, `od.open-file` | Abren una solución y un archivo. |
| `od.build-solution` | Compila y devuelve los errores. |
| `od.run-project`, `od.run-output` | Ejecutan el proyecto de inicio y leen la salida de su consola. |
| `od.debug.set-breakpoint`, `od.debug.start`, `od.debug.locals` | Depuran. |
| `od.menu.describe-path` | Enumera los elementos de menú bajo una ruta del árbol de complementos, como `/SharpDevelop/Workbench/MainMenu/Build`. |
| `od.unit-test.tree`, `od.unit-test.run` | El panel Pruebas unitarias. |
| `od.forms-designer.*`, `od.wpf-designer.*` | Manejan los diseñadores visuales. |

Una acción se llama con `POST /api/v1/invoke/actions/<name>` y el cuerpo `{"args":[...]}`. En la respuesta, compruebe `success` y `returnValue`; el silencio no significa que haya tenido éxito.

El árbol de ventanas y controles del IDE está en `GET /api/v1/ui/tree`. Sus límites son relativos al contenido de la ventana. Los menús y otras ventanas emergentes son nodos independientes de tipo `PopupRoot`. `GET /api/v1/ui/screenshot?id=<id>` hace una captura de una ventana a partir de su id. En macOS solo muestra las ventanas del propio programa, y una pantalla bloqueada produce imágenes en blanco.

## La concesión en el IDE {#the-lease-in-the-ide}

El IDE exige la concesión como cualquier otro agente: una solicitud que haga cambios sin una concesión que usted tenga recibe la respuesta "Another DevFlow session is driving this app", aunque nadie más la tenga. Consulte [La API HTTP](http-api.md#lease). El IDE desactiva la comprobación solo cuando se inicia con `OD_TEST_MODE=1`, que es lo que usan los scripts de la documentación, por lo que nunca solicitan una concesión. Sin esa variable, solicite primero la concesión.
