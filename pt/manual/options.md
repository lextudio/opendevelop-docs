# A janela Opções

**Ferramentas > Opções** abre a janela com as definições do OpenDevelop. Uma árvore à esquerda apresenta as páginas, agrupadas em categorias, e a página que selecionar é mostrada à direita. Neste manual, **Ferramentas > Opções > Editor de texto > Geral** significa: abra a janela, selecione **Editor de texto** e depois **Geral**.

As páginas que vê dependem do seu sistema e dos [suplementos](addins.md) que tem. **macOS Window**, por exemplo, só existe em macOS.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir os passos no IDE, utilize um guia passo a passo: [Conhecer o OpenDevelop](walkthroughs/know-the-ide.md).
<!-- /walkthroughs -->

## Geral {#general}

| Página | O que define |
|---|---|
| **Idioma da interface** | A língua dos menus e janelas. A partir da 6.0.1, cada língua tem o seu próprio nome na lista. A partir da versão 6.0.2, um [botão na linha de menus](installation.md#language-of-the-ide) oferece a mesma escolha. |
| **Aspeto** | O estilo visual, a barra de estado e as barras de ferramentas, e a posição dos separadores de documentos. |
| **Tema do IDE** | O tema claro, escuro ou azul das janelas. Consulte [Tipos de letra, cores e temas](appearance.md). |
| **Teclado** | Os atalhos e, a partir da 6.0.1, o esquema de teclado. Consulte [Atalhos de teclado](shortcuts.md). |
| **Projetos e soluções** | Como os projetos são compilados. Consulte [Compilação](building.md#build-options). |
| **SDK .NET** | O SDK que compila, depura e testa os seus projetos. Consulte [Instalar o OpenDevelop](installation.md#choose-the-net-sdk). |
| **Carregar/Guardar** | Carregamento dos dados do utilizador, deteção de alterações feitas fora do IDE, a codificação de ficheiro predefinida e se os ficheiros eliminados vão para a [reciclagem](projects.md#delete). |
| **Janela de saída** | O formato, a mudança de linha automática e o tipo de letra do painel **Saída**. |
| **Lista de tarefas** | As etiquetas de comentário que o painel **Lista de tarefas** recolhe. |
| **Atualizações** | Procura de versões mais recentes. Consulte [Instalar o OpenDevelop](installation.md#updates). |

Um novo **Idioma da interface** aplica-se sem reiniciar à barra de menus, aos títulos dos painéis, à barra de estado, ao navegador de assemblagens e ao painel **Chat**. Alternei entre inglês, chinês simplificado e japonês em macOS. Alguns textos mantêm a língua antiga até reiniciar, como a mensagem de modo restrito já mostrada na barra de estado e o total no painel **Testes de unidade**.

**macOS Window** e **Terminal** são descritos em [Tipos de letra, cores e temas](appearance.md). A categoria também tem **Funcionalidades de pré-visualização**.

## Código {#coding}

**Geração de código**, **Editar cabeçalhos padrão** e **Modelos de código**. Os modelos são descritos em [Editar código](editor.md#code-templates).

## Editor de texto {#text-editor}

**Conclusão de código**, **Geral**, **Marcadores e réguas** e **Comportamento** são descritos em [Editar código](editor.md#display-options). **Tema de sintaxe** e **Realce** são descritos em [Tipos de letra, cores e temas](appearance.md). A categoria também tem **Tipos de letra e cores**, **Opções de XML**, **Esquemas XML** e **Editor WPF**.

## Ferramentas {#tools}

**Assinatura iOS**, **Assinatura Android** e **Assinatura Windows** guardam as suas equipas, chaves e certificados. Consulte [Publicar um programa](publishing.md#signing) e [Assinar uma aplicação iOS](ios-apps.md#sign-the-app).

**Ferramentas externas** apresenta os programas que arranca a partir do OpenDevelop. **Referências de serviço** define o caminho da ferramenta que cria referências de serviço. **Testes de unidade** tem as opções do [painel Testes de unidade](unit-testing.md).

## Gestão de pacotes {#package-management}

**Geral** e **Origens de pacotes**. Consulte [Compilação](building.md#packages).

## Suplementos {#addins}

**Geral** e **Repositórios de confiança**. Consulte [Suplementos](addins.md).

## Depuração {#debugging}

**Geral** pode aplicar as alterações do Hot Reload sempre que guarda; consulte [Depuração](debugging.md#change-code-while-it-runs). A categoria também tem **Símbolos**.

## Designers e controlo de versões {#designers-and-version-control}

**Designer do Windows Forms** tem as páginas **Geral**, **Opções da grelha** e **Modelo de localização**. **Superfície do designer** tem as opções do designer de WPF, e **Suplemento Git** as dos comandos Git. Consulte [Designers visuais](designers.md) e [Git](git.md).
