# OpenProbe {#openprobe}

O OpenProbe cria perfis de programas .NET. É o suplemento Profiler do OpenDevelop por si só, sem o IDE. Leia primeiro [Ferramentas autónomas](README.md) para saber em que estado está: foi compilado e experimentado apenas em macOS com Apple silicon, e ainda não há nada para transferir.

## O que pode fazer {#what-you-can-do}

- **Criar perfil de programa:** arrancar um programa, com os respetivos argumentos e diretório de trabalho, e gravá-lo desde a primeira instrução. O programa é um executável, um app host ou um `.dll` .NET. Escolha a criação de perfil de **CPU** ou de **alocação**. O IDE agora também tem este comando, em **Análise > Profiler**.
- **Anexar a um processo em execução,** para criar perfis de CPU ou de alocação.
- Utilizar uma **porta de diagnóstico** para aguardar um programa que você mesmo arranque.
- Obter um **instantâneo da heap** ou um **despejo de memória** de um processo.
- Abrir ficheiros `.nettrace`, `.gcdump` e de despejo, e lê-los com o Insights.

## O que não tem {#what-it-does-not-have}

Os comandos que precisam de um projeto ou do depurador estão ocultos no OpenProbe. No IDE, **Criar perfil dos testes selecionados** é um exemplo.

## Não experimentado {#not-tried}

- Windows e Linux.
- Esta página não diz que programas e runtimes consegue analisar. Não testei isso para esta página.

## Consulte também {#see-also}

- [Suplementos adicionais](../manual/extra-addins.md): o Profiler no IDE e o que funciona aí.
