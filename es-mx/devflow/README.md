# DevFlow

DevFlow permite que un programa o un script examine una aplicación de escritorio en ejecución y la maneje: leer el árbol de sus controles, hacer una captura de pantalla, hacer clic, escribir y llamar a las funciones que la aplicación ofrece para este fin. OpenDevelop lo usa para probarse a sí mismo, y puede hacer lo mismo con su propia aplicación.

## Cómo funciona {#how-it-works}

Una aplicación que incluye un **agente** de DevFlow inicia un pequeño servidor web en la computadora local. El servidor responde a solicitudes HTTP con JSON. Cualquier cosa que pueda enviar solicitudes HTTP puede usarlo entonces: un script de shell, una prueba o un asistente de programación con IA. El servidor escucha en `localhost`; no está pensado para ser accesible desde otras computadoras.

Las partes son:

| Parte | Qué hace |
|---|---|
| Agente | Un paquete NuGet que usted agrega a su aplicación. Hospeda el servidor web y conoce su marco de interfaz de usuario. |
| API HTTP | Las solicitudes a las que responde un agente. Consulte [La API HTTP](http-api.md). |
| Acciones personalizadas | Funciones de su propio código que usted marca para que quien llama pueda invocarlas por su nombre. |
| Controlador | Una biblioteca cliente de .NET para la API HTTP. |
| Herramientas de línea de comandos | Un comando `devflow` que envuelve la API. Cada marco de interfaz de usuario tiene su propia herramienta. |
| Inspector e intermediario | Una vista en el navegador de una aplicación en ejecución, y un servicio en segundo plano que encuentra los agentes de una computadora. |

Las páginas indican, para cada solicitud, si se ejecutó para ellas. Las herramientas de línea de comandos, el inspector y el intermediario no se probaron en absoluto.

## Los agentes {#the-agents}

Hay un paquete de agente para cada marco de interfaz de usuario. El código fuente está en el [repositorio ui-labs](https://github.com/lextudio/ui-labs).

| Paquete | Para |
|---|---|
| `LeXtudio.DevFlow.Agent.WPF` | Microsoft WPF |
| `LeXtudio.DevFlow.Agent.WinForms` | Microsoft Windows Forms |
| `LeXtudio.DevFlow.Agent.Wpf.OpenAvalon` | OpenAvalon (WPF) |
| `LeXtudio.DevFlow.Agent.WinForms.OpenAvalon` | OpenAvalon (Windows Forms) |
| `LeXtudio.DevFlow.Agent.Uno` | Uno Platform y WinUI 3 |
| `LeXtudio.DevFlow.Agent.MewUI` | MewUI |
| `LeXtudio.DevFlow.Agent.Jalium` | Jalium |

Todos responden a las mismas solicitudes, por lo que un script que funciona con uno funciona con los demás.

## Adónde ir después {#where-to-go-next}

- [Agregar DevFlow a su aplicación](add-to-your-app.md): el paquete, tres líneas de código y una primera solicitud.
- [La API HTTP](http-api.md): todas las solicitudes, y la concesión que quien llama necesita antes de cambiar algo.
- [Automatizar OpenDevelop](opendevelop.md): inicie el IDE para un script y use las acciones que ofrece.
