# OpenProbe {#openprobe}

O OpenProbe cria perfis de programas .NET. É o suplemento Profiler do OpenDevelop separado, sem o IDE. Leia primeiro [Ferramentas independentes](README.md) para saber em que estado ele está: foi compilado e testado apenas no macOS com Apple silicon, e ainda não há nada para baixar.

## O que você pode fazer {#what-you-can-do}

- **Criar perfil de programa:** iniciar um programa, com os argumentos e o diretório de trabalho, e registrá-lo desde a primeira instrução. O programa é um executável, um app host ou uma `.dll` do .NET. Escolha a criação de perfil de **CPU** ou de **alocação**. O IDE agora também tem esse comando, em **Análise > Profiler**.
- **Anexar a um processo em execução,** para criar perfis de CPU ou de alocação.
- Usar uma **porta de diagnóstico** para esperar por um programa que você mesmo inicia.
- Tirar um **instantâneo do heap** ou um **despejo de memória** de um processo.
- Abrir arquivos `.nettrace`, `.gcdump` e de despejo e lê-los com o Insights.

## O que ele não tem {#what-it-does-not-have}

Os comandos que precisam de um projeto ou do depurador ficam ocultos no OpenProbe. No IDE, **Profile Selected Tests** é um exemplo.

## Não testado {#not-tried}

- Windows e Linux.
- Esta página não diz quais programas e runtimes ele consegue analisar. Não testei isso para esta página.

## Consulte também {#see-also}

- [Suplementos extras](../manual/extra-addins.md): o Profiler no IDE e o que funciona nele.
