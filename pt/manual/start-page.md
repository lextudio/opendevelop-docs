# Página inicial e o menu Ajuda

A **Página inicial** abre-se quando o OpenDevelop arranca sem uma solução ou um ficheiro para abrir. Lista as soluções que abriu antes. O menu **Ajuda** tem as ligações para as páginas Web do projeto, a procura de atualizações e a janela Acerca de.

Estas partes foram experimentadas com versões de teste da 6.0.0 em Windows e em macOS (Apple silicon).

## A Página inicial {#the-start-page}

![A Página inicial com quatro soluções recentes](../../manual/images/start-page.png)

A página é um separador na área de documentos com estas partes:

- Uma faixa com o logótipo, o nome do produto, as palavras **The .NET Workbench** e, à direita, a versão.
- A caixa **Escolher projeto**. Lista as suas soluções recentes. Cada entrada mostra o nome, a data da última alteração e o caminho. As soluções que já não existem no disco são omitidas.
- Os botões **Abrir solução**, **Nova solução** e **Abrir repositório do GitHub...** por baixo da lista. Se tiver iniciado sessão no [GitHub](../../manual/github.md), o seu nome está ao lado deles.
- A secção **Aprender**. Mostra os primeiros [guias passo a passo](walkthroughs.md) que ainda não concluiu, tantos quantos cabem na janela. Escolha um para abrir os respetivos passos no painel **Guias passo a passo**, ou **Todos os guias** para ver a lista completa. **Ocultar** remove a secção. Para a voltar a mostrar, escolha **Ajuda > Guias passo a passo** e marque **Mostrar na página inicial** ao fundo do painel.
- Ao fundo, o aviso de direitos de autor e a indicação de que o OpenDevelop está licenciado com a Licença MIT.

### Abrir a página de novo {#open-the-page-again}

Escolha **Ver > Mostrar página inicial**. A página só se abre no arranque quando não é carregada mais nada. De acordo com o código do programa, uma solução ou um ficheiro que indica na linha de comandos conta como carregado e, nesse caso, não há Página inicial; não experimentei isto. Não encontrei uma definição que desative a página.

### Abrir uma solução recente {#open-a-recent-solution}

Clique no nome da solução, ou selecione a respetiva entrada e prima Enter. A solução abre-se e a Página inicial fecha-se por si só. Se ainda não confiou na pasta, o OpenDevelop pergunta primeiro se [confia nos seus autores](../../manual/workspace-trust.md).

Um clique com o botão direito numa entrada abre um menu com dois comandos:

- **Abrir pasta contentora no Explorador** mostra a pasta da solução no gestor de ficheiros do seu sistema.
- **Remover da lista de projetos recentes** retira a entrada da lista. Os ficheiros da solução mantêm-se.

### Não experimentado {#not-tried}

**Abrir pasta contentora no Explorador**, a página depois de iniciar sessão no GitHub e a página em Linux.

## O menu Ajuda {#the-help-menu}

O menu tem estas entradas:

| Entrada | O que faz |
|---|---|
| Ajuda contextual (F1) | Esbatida no teste, em que não havia nada aberto. De resto, não experimentada. |
| Tópicos de ajuda (Alt+F1) | Abre `https://github.com/lextudio/OpenDevelop/blob/master/README.md` no seu browser, de acordo com a definição do menu. Não cliquei nela. |
| Guias passo a passo | Abre o painel com todos os [guias passo a passo](walkthroughs.md). |
| Web | Uma lista de ligações, ver abaixo. |
| Procurar atualizações… | Procura uma versão mais recente. Consulte [Instalação](installation.md#updates). |
| Acerca de… | Abre a janela Acerca de. |

O OpenDevelop não tem um visualizador de ajuda próprio: a entrada **Tópicos de ajuda** abre uma página Web.

### O submenu Web {#the-web-submenu}

As ligações são OpenDevelop no GitHub, Documentação, Transferências, Comunicar um problema, Contribuir, Avisos de terceiros e Patrocinar o OpenDevelop, seguidas dos projetos em que o OpenDevelop assenta: AvalonEdit, AvalonDock, ILSpy, LibreWPF e SharpDbg. As entradas e os respetivos endereços Web vêm da definição do menu. Não as abri.

### A janela Acerca de {#the-about-window}

**Ajuda > Acerca de…** abre **Acerca do OpenDevelop**. O separador **Acerca de** diz o que é o OpenDevelop e indica a versão, a versão do .NET, o sistema operativo, a cultura, se o processo é de 32 ou 64 bits e a memória utilizada. O separador **Informações da versão** não foi aberto. Por baixo dos separadores, a janela mostra a versão e os direitos de autor. Cite esta janela quando comunicar um problema; consulte [Resolução de problemas](troubleshooting.md).
