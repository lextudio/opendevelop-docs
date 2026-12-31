# Por que motivo o OpenDevelop pergunta se confia numa pasta

Quando abre uma solução de uma pasta que lhe é nova, o OpenDevelop pergunta se confia nessa pasta. Esta página explica porquê. Como responder está em [O seu primeiro projeto](first-project.md#open-a-project-you-already-have).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir os passos no IDE, utilize um guia passo a passo: [Abrir um projeto que já tem](walkthroughs/open-existing-project.md).
<!-- /walkthroughs -->

## Abrir um projeto pode executar o respetivo código {#opening-a-project-can-run-its-code}

Uma solução é mais do que texto. Várias coisas que um IDE faz com ela executam código que veio com a solução:

| Trabalho | Executa código da pasta porque |
|---|---|
| Restauro e compilação | O MSBuild executa os targets e tarefas que os ficheiros de projeto indicam |
| Análise de código | Os analisadores e geradores de código-fonte do Roslyn são carregados no IDE |
| Execução, depuração e testes | O programa e os respetivos testes são arrancados |
| Designers | A vista de design carrega as assemblagens do projeto e executa os construtores dos respetivos controlos |
| Serviços de linguagem | A conclusão e os erros precisam das referências, o que arranca os anfitriões de linguagem |
| Terminal | Uma shell arranca na pasta |

Uma pasta de origem desconhecida pode, por isso, fazer qualquer coisa no seu computador assim que uma destas arrancar.

## Modo restrito {#restricted-mode}

Se não confiar na pasta, o OpenDevelop abre a solução em modo restrito. Nenhum dos trabalhos acima é executado: pode ler e editar os ficheiros, apenas com as cores da gramática, e nada é compilado nem arrancado. O Terminal indica-o na barra de estado. **Restaurar pacotes** e **Executar sem depurador** também verificam a confiança.

Uma decisão de confiança abrange a pasta e tudo o que está abaixo dela. O OpenDevelop não lhe permite confiar numa unidade inteira nem na sua pasta de utilizador, porque isso abrangeria demasiado.
