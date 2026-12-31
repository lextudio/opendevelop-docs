# Framework de interface

O OpenAvalon leva um modelo de programação WPF familiar a destinos de ambiente de trabalho, dispositivos móveis e browser. O próprio OpenDevelop utiliza o OpenAvalon para executar o seu IDE baseado em WPF em Windows, macOS e Linux. Os pacotes OpenAvalon são versões de pré-visualização; teste a sua aplicação em cada destino antes de planear um lançamento.

[Explore o OpenAvalon](/pt/openavalon/) para ver o que fornece em cada plataforma.

## Comece aqui {#start-here}

1. [O seu primeiro programa OpenAvalon](first-program.md): crie um pequeno programa e execute-o no seu sistema.
2. [Migrar um programa WPF ou Windows Forms](migrating.md): altere um projeto existente passo a passo.
3. [OpenAvalon](openavalon.md): o que fornece, incluindo a compilação de XAML, os anfitriões para dispositivos móveis e browser, a acessibilidade e a impressão.
4. [Utilizar os pacotes OpenAvalon](use-openavalon.md): adicione a origem de pacotes e ative o gerador de código-fonte XAML.

## De que é feito {#what-it-is-made-of}

O OpenAvalon executa programas WPF e programas Windows Forms em Windows, macOS e Linux, e programas WPF no iOS, Android e no browser, em WebAssembly. Um programa pode utilizar WPF, Windows Forms ou ambos. O motor gráfico abaixo deles desenha com Metal, Vulkan ou Direct3D 12, e no browser com WebGPU. Normalmente não escolhe as partes você mesmo: o `OpenAvalon.Sdk` trá-las.

O OpenAvalon é mantido pela LeXtudio, tal como o OpenDevelop. O seu código próprio utiliza a [Licença MIT](https://github.com/lextudio/openavalon/blob/main/LICENSE); os [avisos de terceiros](https://github.com/lextudio/openavalon/blob/main/THIRD-PARTY-NOTICES.md) indicam os projetos que inclui e as respetivas licenças.

## De onde vem {#where-it-comes-from}

O OpenAvalon reúne o código de três projetos de código aberto de Wiesław Šoltés: LibreWPF, LibreWinForms e ProGPU. Têm licença MIT, e estamos gratos por eles. A LeXtudio acrescenta o seu próprio trabalho de design e correções, integra o novo trabalho destes projetos, devolve-lhes as suas alterações e publica pacotes que se adequam uns aos outros.

## Comparação com o WPF e o Windows Forms da Microsoft {#compared-with-microsofts-wpf-and-windows-forms}

| | Microsoft | OpenAvalon |
|---|---|---|
| Sistemas | Windows | Windows, macOS e Linux |
| Estado | Produto suportado | Pré-visualização |
| Parte do SDK .NET | Sim | Não, o ficheiro de projeto indica o pacote `OpenAvalon.Sdk` |
| Impressão e acessibilidade | Sim | Variam consoante a distribuição e a plataforma; consulte [OpenAvalon](openavalon.md) |

O OpenDevelop funciona com ambos. Para um projeto novo, pondere começar com o `OpenAvalon.Sdk`, também quando o programa é em primeiro lugar para Windows: é com ele que funciona melhor com o OpenDevelop. Os modelos de projeto estão incluídos, a vista de design funciona em Windows, macOS e Linux, e o programa pode mais tarde funcionar nos outros sistemas. [O seu primeiro programa OpenAvalon](first-program.md) mostra como começar.

Escolha a versão da Microsoft se precisar de um produto suportado em vez de uma versão de pré-visualização. A vista de design de um projeto que a utilize está disponível apenas em Windows.

## Obter ajuda {#getting-help}

Perguntas, ideias e relatórios de erros são todos bem-vindos como [issues do GitHub no OpenDevelop](https://github.com/lextudio/OpenDevelop/issues), quer sejam sobre o IDE, quer sobre o OpenAvalon. Inclua a versão do pacote, o sistema operativo e a arquitetura, e um pequeno programa que reproduza o problema.
