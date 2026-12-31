# Framework de interface

O OpenAvalon leva um modelo de programação WPF familiar a destinos de desktop, dispositivos móveis e navegador. O próprio OpenDevelop usa o OpenAvalon para executar o seu IDE baseado em WPF no Windows, no macOS e no Linux. Os pacotes OpenAvalon são versões prévias; teste o seu aplicativo em cada destino antes de planejar um lançamento.

[Explore o OpenAvalon](/pt-br/openavalon/) para ver o que ele fornece em cada plataforma.

## Comece aqui {#start-here}

1. [Seu primeiro programa OpenAvalon](first-program.md): crie um pequeno programa e execute-o no seu sistema.
2. [Migrar um programa WPF ou Windows Forms](migrating.md): altere um projeto existente passo a passo.
3. [OpenAvalon](openavalon.md): o que ele fornece, incluindo compilação de XAML, hosts para dispositivos móveis e navegador, acessibilidade e impressão.
4. [Usar os pacotes OpenAvalon](use-openavalon.md): adicione a origem de pacotes e ative o gerador de código-fonte XAML.

## Do que ele é feito {#what-it-is-made-of}

O OpenAvalon executa programas WPF e programas Windows Forms no Windows, no macOS e no Linux, e programas WPF no iOS, no Android e no navegador, em WebAssembly. Um programa pode usar o WPF, o Windows Forms ou os dois. O mecanismo gráfico abaixo deles desenha com Metal, Vulkan ou Direct3D 12 e, no navegador, com WebGPU. Normalmente você não escolhe as partes por conta própria: o `OpenAvalon.Sdk` as traz.

O OpenAvalon é mantido pela LeXtudio, como o OpenDevelop. O código próprio dele usa a [Licença MIT](https://github.com/lextudio/openavalon/blob/main/LICENSE); os [avisos de terceiros](https://github.com/lextudio/openavalon/blob/main/THIRD-PARTY-NOTICES.md) listam os projetos que ele inclui e as licenças deles.

## De onde ele vem {#where-it-comes-from}

O OpenAvalon reúne o código de três projetos de código aberto de Wiesław Šoltés: LibreWPF, LibreWinForms e ProGPU. Eles têm licença MIT, e somos gratos por eles. A LeXtudio acrescenta o próprio trabalho de design e patches, incorpora trabalho novo desses projetos, oferece a eles as suas alterações e publica pacotes que se encaixam entre si.

## Comparado com o WPF e o Windows Forms da Microsoft {#compared-with-microsofts-wpf-and-windows-forms}

| | Microsoft | OpenAvalon |
|---|---|---|
| Sistemas | Windows | Windows, macOS e Linux |
| Estado | Produto com suporte | Versão prévia |
| Parte do SDK do .NET | Sim | Não, o arquivo de projeto nomeia o pacote `OpenAvalon.Sdk` |
| Impressão e acessibilidade | Sim | Variam conforme a distribuição e a plataforma; consulte [OpenAvalon](openavalon.md) |

O OpenDevelop funciona com os dois. Para um projeto novo, considere começar com o `OpenAvalon.Sdk`, também quando o programa é primeiro para Windows: ele funciona melhor com o OpenDevelop. Os modelos de projeto estão incluídos, a exibição de design funciona no Windows, no macOS e no Linux, e o programa pode ser executado nos outros sistemas depois. [Seu primeiro programa OpenAvalon](first-program.md) mostra como começar.

Escolha a versão da Microsoft se você precisa de um produto com suporte em vez de uma versão prévia. A exibição de design de um projeto que a usa está disponível somente no Windows.

## Obter ajuda {#getting-help}

Perguntas, ideias e relatos de bugs são todos bem-vindos como [issues do GitHub no OpenDevelop](https://github.com/lextudio/OpenDevelop/issues), sejam sobre o IDE ou sobre o OpenAvalon. Inclua a versão do pacote, o sistema operacional e a arquitetura, e um pequeno programa que reproduza o problema.
