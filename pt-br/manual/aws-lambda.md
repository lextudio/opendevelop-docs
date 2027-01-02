# AWS Lambda

O suplemento AWS Lambda mostra o estado da ferramenta de linha de comando da AWS (`aws`), lista as suas funções do Lambda e os logs delas, e implanta um projeto no Lambda. Ele é um front-end para o `aws` e para o `dotnet lambda`: não contém nenhum dos dois e nunca pede nem armazena uma senha, uma chave ou um token.

> **Novo e em versão prévia.** O suplemento faz parte do lançamento `v6.0.2` do [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) e funciona com o OpenDevelop 6.0.0 e posteriores. Instale-o pelo **Gerenciador de Suplementos**, como [Suplementos extras](extra-addins.md) descreve.

## Do que você precisa primeiro {#what-you-need-first}

- A [AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html), com a sessão iniciada (por exemplo, com `aws sso login`) e com uma região padrão. O suplemento procura o `aws` no `PATH` e nas pastas de instalação usuais.
- Para implantar, a ferramenta global **Amazon.Lambda.Tools** (`dotnet tool install -g Amazon.Lambda.Tools`), uma função do IAM existente para a função do Lambda e um projeto que você abriu como pasta confiável. O Lambda é um serviço cobrado, mesmo quando o uso fica dentro da cota gratuita.

## Informar ao OpenDevelop onde o aws está {#tell-opendevelop-where-aws-is}

Se o `aws` estiver instalado em um lugar em que o suplemento não procura, escolha-o em **Ferramentas > Opções > Ferramentas > AWS Lambda**. A página mostra o que a busca automática encontra. Um arquivo que você escolher é usado sozinho: se ele não existir, a janela informa isso.

## Ver as suas funções {#look-at-your-functions}

1. Escolha **Ferramentas > AWS Lambda...**. A janela mostra a versão do `aws`, a conta, a região e com qual identidade você está conectado.
2. Se não houver identidade, escolha **Sign In (SSO)...**. Isso executa `aws sso login` no painel **Terminal**.
3. A lista mostra as funções do Lambda da região. Selecione uma para ver o runtime, o estado, a memória e o ARN dela, use **Logs** para mostrar a última hora do log na janela **Saída**, ou **Copy ARN**.

Quando o `aws` relata um erro, como uma permissão ausente, a janela mostra a mensagem dele na parte inferior.

## Implantar um projeto {#deploy-a-project}

Selecione um projeto no painel **Projetos** e escolha **Ferramentas > Deploy to Lambda...**. O suplemento pede um nome de função, uma região e o **nome** da função do IAM (não o ARN dela), mostra o comando `dotnet lambda deploy-function` exato e a conta que ele vai usar, e o executa no painel **Terminal** depois que você confirmar. O suplemento não cria a função do IAM e não vê o resultado: escolha **Atualizar** depois.

## O que foi testado {#what-was-tried}

A janela, a lista de funções, os logs e a linha de erro foram testados no OpenDevelop 6.0 no macOS com um substituto do `aws` que dá respostas fixas. A saída do `aws` e do `dotnet lambda` reais **não** foi verificada: eles não estavam instalados na máquina, portanto a interpretação segue a documentação da AWS. **Deploy to Lambda...** não foi executado na AWS. Windows e Linux não foram testados.
