# Tipos de letra, cores e temas

## Tema do IDE {#theme-of-the-ide}

Escolha o tema das janelas e menus em **Ferramentas > Opções > Geral > Tema do IDE**: Visual Studio Light, Dark ou Blue.

As barras de título da janela e das caixas de diálogo seguem o tema em Windows. No Windows 10 são apenas claras ou escuras. Em Linux seguem-no onde o ambiente de trabalho permite que o programa escolha. Não experimentei isto.

A barra de título de uma caixa de diálogo em macOS também é clara ou escura consoante o tema.

Em macOS, **Ferramentas > Opções > Geral > macOS Window** decide se o menu está na barra de menus do macOS e se a janela é translúcida.

## Perguntas e avisos {#message-boxes}

As caixas com perguntas e avisos seguem o tema. Prima Y ou N para responder a uma pergunta de sim ou não e Ctrl+C para copiar o texto, por exemplo para um relatório de erros. Escape cancela, mas uma pergunta que só tenha **Sim** e **Não** fica aberta. Ainda não experimentei isto.

## Tipo de letra do editor {#editor-font}

Escolha o tipo de letra e o respetivo tamanho em **Ferramentas > Opções > Editor de texto > Geral**. A mesma página ativa as ligaturas. O tipo de letra do editor não altera os menus nem os painéis.

O predefinido é o OpenMono, que vem com o OpenDevelop, pelo que não precisa de ser instalado. O terminal tem o seu próprio tipo de letra, em **Ferramentas > Opções > Geral > Terminal**.

Para utilizar outro tipo de letra, instale-o primeiro no sistema operativo:

- Windows: escolha **Instalar** no menu de contexto do ficheiro do tipo de letra.
- macOS: abra o ficheiro no Font Book.
- Linux: copie o ficheiro para `~/.local/share/fonts` e execute `fc-cache`.

Reinicie o OpenDevelop se o tipo de letra não estiver na lista. Escolha um tipo de letra monoespaçado, ou as colunas do código não ficam alinhadas. Os carateres que o tipo de letra não tem, como chinês ou emoji, são mostrados noutro tipo de letra.

Note que

- Em Windows, o OpenDevelop utiliza o ClearType.
- Em macOS, o OpenDevelop utiliza o Core Text para o texto pequeno no editor, menus e painéis.
- Em Linux, o OpenDevelop utiliza o FreeType. Se faltar a biblioteca FreeType do sistema, o OpenDevelop utiliza o mecanismo de composição incorporado.

## Cores do código {#colors-of-the-code}

**Ferramentas > Opções > Editor de texto > Tema de sintaxe** escolhe as cores do código em todos os ficheiros com cores, incluindo C#. Escolhe um tema para os temas claros do IDE e um para os escuros. O editor alterna entre eles com o IDE, e uma nova escolha aplica-se de imediato.

| Para | Temas |
|---|---|
| Temas claros do IDE | AtomOneLight, HighContrastLight, Light, LightPlus (o predefinido), QuietLight, SolarizedLight, VisualStudioLight |
| Tema escuro do IDE | Abbys, AtomOneDark, Dark, DarkPlus (o predefinido), DimmedMonokai, Dracula, HighContrastDark, KimbieDark, Monokai, OneDark, Red, SolarizedDark, TomorrowNightBlue, VisualStudioDark |

O tema também colore os nomes que o serviço de linguagem conhece, como classes, métodos, parâmetros e campos.

### Os seus próprios temas de sintaxe {#your-own-syntax-themes}

Os temas de sintaxe personalizados são novos na 6.0.0. Estão na página **Ferramentas > Opções > Editor de texto > Temas de sintaxe personalizados**. Cada tema tem um nome e é mantido até o eliminar. Aparece em **Tema de sintaxe** como "*name* (custom)", no lado claro ou no escuro.

Para alterar algumas cores de um tema de que gosta:

1. Escolha o tema em **Tema de sintaxe**.
2. Em **Temas de sintaxe personalizados**, escolha **Copiar o atual** e dê um nome à cópia.
3. Escolha **Editar cores**. Cada item, como Comment, Keyword ou o nome de classe, tem uma cor (`#RRGGBB`), uma caixa **Negrito** e **Repor**. Uma cor vazia mantém a cor do tema.
4. Escolha a cópia em **Tema de sintaxe**.

Para trazer um tema de outro editor, escolha **Importar** em **Temas de sintaxe personalizados** e dê um nome ao tema. Cada importação cria um novo tema. A importação aceita:

| Ficheiro | Notas |
|---|---|
| Visual Studio `.vssettings` | As cores do código. O fundo de Plain Text decide se é claro ou escuro. As cores definidas como automáticas vêm do tema Visual Studio Light ou Dark. |
| Visual Studio `.vstheme` | Apenas as cores do Editor de texto. O formato não tem negrito, pelo que nada fica a negrito. |
| Tema de cores do VS Code `.json` | O respetivo `type` decide se é claro ou escuro. Um tipo de código que o tema deixe sem cor recebe a cor de Light+ ou Dark+, não a cor do texto simples. |

Uma extensão do VS Code (`.vsix`) não é lida. Descompacte-a e importe o ficheiro `.json` da respetiva pasta `themes`. Um ficheiro `.tmTheme` também não é lido.

**Renomear** e **Eliminar** estão na mesma página; Eliminar pergunta primeiro. Se eliminar o tema em uso, o editor volta a LightPlus ou DarkPlus.

Estes passos foram verificados numa versão de teste da 6.0.0 em macOS através da automação do IDE, não à mão. A própria janela **Editar cores** não foi aberta.

**Ferramentas > Opções > Editor de texto > Realce** altera as cores em torno do código: o fundo e o texto normal, a seleção, os números de linha, os marcadores e a régua de colunas. O seu botão de importação obtém estas cores de um ficheiro `.vssettings` do Visual Studio e ignora as cores do código. A importação não foi experimentada.

Estas definições só alteram cores. A conclusão, os erros e a navegação não dependem delas.

## Se um ficheiro não tiver cores {#if-a-file-has-no-colors}

A linguagem de um ficheiro é reconhecida pela extensão, por isso verifique-a primeiro. Uma solução em modo restrito só tem cores básicas; consulte [O seu primeiro projeto](first-project.md#open-a-project-you-already-have).
