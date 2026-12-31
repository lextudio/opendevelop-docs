# Por que o OpenDevelop pergunta se você confia em uma pasta

Quando você abre uma solução de uma pasta que é nova para ele, o OpenDevelop pergunta se você confia nessa pasta. Esta página explica o motivo. Como responder está em [Seu primeiro projeto](first-project.md#open-a-project-you-already-have).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir as etapas no IDE, use um guia passo a passo: [Abrir um projeto que você já tem](walkthroughs/open-existing-project.md).
<!-- /walkthroughs -->

## Abrir um projeto pode executar o código dele {#opening-a-project-can-run-its-code}

Uma solução é mais que texto. Várias coisas que um IDE faz com ela executam código que veio com a solução:

| Trabalho | Executa código da pasta porque |
|---|---|
| Restauração e compilação | O MSBuild executa os destinos e tarefas que os arquivos de projeto nomeiam |
| Análise de código | Analisadores e geradores de código do Roslyn são carregados no IDE |
| Execução, depuração e testes | O programa e os testes dele são iniciados |
| Designers | A exibição de design carrega os assemblies do projeto e executa os construtores dos controles dele |
| Serviços de linguagem | A conclusão e os erros precisam das referências, o que inicia os hosts de linguagem |
| Terminal | Um shell é iniciado na pasta |

Uma pasta de origem desconhecida pode, portanto, fazer qualquer coisa no seu computador assim que um desses é iniciado.

## Modo Restrito {#restricted-mode}

Se você não confiar na pasta, o OpenDevelop abre a solução no Modo Restrito. Nenhum dos trabalhos acima é executado: você pode ler e editar os arquivos, apenas com as cores da gramática, e nada é compilado nem iniciado. O Terminal diz isso na barra de status. **Restaurar Pacotes** e **Executar sem depuração** também verificam a confiança.

Uma decisão de confiança abrange a pasta e tudo o que está abaixo dela. O OpenDevelop não permite que você confie em uma unidade inteira nem na sua pasta de usuário, porque isso abrangeria muito.
