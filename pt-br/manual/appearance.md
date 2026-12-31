# Fontes, cores e temas

## Tema do IDE {#theme-of-the-ide}

Escolha o tema das janelas e dos menus em **Ferramentas > Opções > Geral > Tema do IDE**: Visual Studio Claro, Escuro ou Azul.

As barras de título da janela e das caixas de diálogo seguem o tema no Windows. No Windows 10, elas são apenas claras ou escuras. No Linux, elas o seguem onde o ambiente de área de trabalho permite que o programa escolha. Não testei isso.

A barra de título de uma caixa de diálogo no macOS também é clara ou escura conforme o tema.

No macOS, **Ferramentas > Opções > Geral > macOS Window** decide se o menu fica na barra de menus do macOS e se a janela é translúcida.

## Perguntas e avisos {#message-boxes}

As caixas com perguntas e avisos seguem o tema. Pressione Y ou N para responder a uma pergunta de sim ou não, e Ctrl+C para copiar o texto, por exemplo para um relato de erro. Escape cancela, mas uma pergunta que tem apenas **Sim** e **Não** permanece aberta. Ainda não testei isso.

## Fonte do editor {#editor-font}

Escolha a fonte e o tamanho dela em **Ferramentas > Opções > Editor de Texto > Geral**. A mesma página ativa as ligaduras. A fonte do editor não altera os menus nem os painéis.

O padrão é a OpenMono, que vem com o OpenDevelop, portanto não precisa ser instalada. O terminal tem a própria fonte, em **Ferramentas > Opções > Geral > Terminal**.

Para usar outra fonte, instale-a primeiro no sistema operacional:

- Windows: escolha **Instalar** no menu de contexto do arquivo de fonte.
- macOS: abra o arquivo no Catálogo de Fontes.
- Linux: copie o arquivo para `~/.local/share/fonts` e execute `fc-cache`.

Reinicie o OpenDevelop se a fonte não estiver na lista. Escolha uma fonte monoespaçada, ou as colunas do código não ficarão alinhadas. Os caracteres que a fonte não tem, como chineses ou emojis, são mostrados em outra fonte.

Observe que

- No Windows, o OpenDevelop usa o ClearType.
- No macOS, o OpenDevelop usa o Core Text para texto pequeno no editor, nos menus e nos painéis.
- No Linux, o OpenDevelop usa o FreeType. Se a biblioteca FreeType do sistema estiver faltando, o OpenDevelop usa o renderizador interno.

## Cores do código {#colors-of-the-code}

**Ferramentas > Opções > Editor de Texto > Tema de Sintaxe** escolhe as cores do código em todos os arquivos que têm cores, inclusive C#. Você escolhe um tema para os temas claros do IDE e um para os escuros. O editor alterna entre eles junto com o IDE, e uma nova escolha se aplica imediatamente.

| Para | Temas |
|---|---|
| Temas claros do IDE | AtomOneLight, HighContrastLight, Light, LightPlus (o padrão), QuietLight, SolarizedLight, VisualStudioLight |
| Tema escuro do IDE | Abbys, AtomOneDark, Dark, DarkPlus (o padrão), DimmedMonokai, Dracula, HighContrastDark, KimbieDark, Monokai, OneDark, Red, SolarizedDark, TomorrowNightBlue, VisualStudioDark |

O tema também colore os nomes que o serviço de linguagem conhece, como classes, métodos, parâmetros e campos.

### Seus próprios temas de sintaxe {#your-own-syntax-themes}

Os temas de sintaxe personalizados são novos na 6.0.0. Eles estão na página **Ferramentas > Opções > Editor de Texto > Temas de Sintaxe Personalizados**. Cada tema tem um nome e é mantido até que você o exclua. Ele aparece em **Tema de Sintaxe** como "*name* (custom)", no lado claro ou no escuro.

Para alterar algumas cores de um tema de que você gosta:

1. Escolha o tema em **Tema de Sintaxe**.
2. Em **Temas de Sintaxe Personalizados**, escolha **Copiar atual...** e dê um nome à cópia.
3. Escolha **Editar cores...**. Cada item, como Comment, Keyword ou nome de classe, tem uma cor (`#RRGGBB`), uma caixa **Negrito** e **Redefinir**. Uma cor vazia mantém a cor do tema.
4. Escolha a cópia em **Tema de Sintaxe**.

Para trazer um tema de outro editor, escolha **Importar...** em **Temas de Sintaxe Personalizados** e dê um nome ao tema. Cada importação cria um novo tema. A importação aceita:

| Arquivo | Observações |
|---|---|
| `.vssettings` do Visual Studio | As cores do código. O fundo de Plain Text decide entre claro e escuro. As cores definidas como automáticas vêm do tema Visual Studio Light ou Dark. |
| `.vstheme` do Visual Studio | Apenas as cores do Editor de Texto. O formato não tem negrito, portanto nada fica em negrito. |
| Tema de cores `.json` do VS Code | O `type` dele decide entre claro e escuro. Um tipo de código que o tema deixa sem cor recebe a cor do Light+ ou do Dark+, não a cor do texto simples. |

Uma extensão do VS Code (`.vsix`) não é lida. Descompacte-a e importe o arquivo `.json` da pasta `themes` dela. Um arquivo `.tmTheme` também não é lido.

**Renomear** e **Excluir** estão na mesma página; Excluir pergunta antes. Se você excluir o tema em uso, o editor volta para LightPlus ou DarkPlus.

Esses passos foram verificados em uma versão de teste da 6.0.0 no macOS por meio da automação do IDE, não à mão. A própria janela **Editar cores** não foi aberta.

**Ferramentas > Opções > Editor de Texto > Destaque** altera as cores ao redor do código: o fundo e o texto normal, a seleção, os números de linha, os marcadores e a régua de colunas. O botão de importação dessa página pega essas cores de um arquivo `.vssettings` do Visual Studio e ignora as cores do código. A importação não foi testada.

Essas configurações alteram apenas as cores. A conclusão de código, os erros e a navegação não dependem delas.

## Se um arquivo não tiver cores {#if-a-file-has-no-colors}

A linguagem de um arquivo é reconhecida pela extensão, portanto verifique isso primeiro. Uma solução no Modo Restrito tem apenas coloração básica; consulte [Seu primeiro projeto](first-project.md#open-a-project-you-already-have).
