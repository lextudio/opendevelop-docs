# AWS Lambda

O suplemento AWS Lambda mostra o estado da ferramenta de linha de comandos da AWS (`aws`), apresenta as suas funções Lambda e respetivos registos, e implementa um projeto no Lambda. É um front-end para `aws` e `dotnet lambda`: não contém nenhum deles, e nunca pede nem guarda uma palavra-passe, uma chave ou um token.

> **Novo e em pré-visualização.** O suplemento faz parte da versão `v6.0.2` do [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) e funciona com o OpenDevelop 6.0.0 e posteriores. Instale-o a partir do **Gestor de suplementos**, como descreve [Suplementos adicionais](extra-addins.md).

## O que precisa primeiro {#what-you-need-first}

- A [AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html), com sessão iniciada (por exemplo, com `aws sso login`) e com uma região predefinida. O suplemento procura `aws` em `PATH` e nas pastas de instalação habituais.
- Para implementar, a ferramenta global **Amazon.Lambda.Tools** (`dotnet tool install -g Amazon.Lambda.Tools`), uma função IAM existente para a função Lambda e um projeto que abriu como pasta de confiança. O Lambda é um serviço pago, mesmo quando a utilização fica dentro da quota gratuita.

## Dizer ao OpenDevelop onde está o aws {#tell-opendevelop-where-aws-is}

Se o `aws` estiver instalado num sítio onde o suplemento não procura, escolha-o em **Ferramentas > Opções > Ferramentas > AWS Lambda**. A página mostra o que a pesquisa automática encontra. Um ficheiro que escolha é utilizado em exclusivo: se não existir, a janela indica-o.

## Ver as suas funções {#look-at-your-functions}

1. Escolha **Ferramentas > AWS Lambda**. A janela mostra a versão do `aws`, a conta, a região e a identidade com que tem sessão iniciada.
2. Se não houver identidade, escolha **Iniciar sessão (SSO)**. Executa `aws sso login` no painel **Terminal**.
3. A lista mostra as funções Lambda da região. Selecione uma para ver o respetivo runtime, estado, memória e ARN, utilize **Registos** para mostrar a última hora do seu registo na janela **Saída**, ou **Copiar ARN**.

Quando o `aws` comunica um erro, como uma permissão em falta, a janela mostra a mensagem em baixo.

## Implementar um projeto {#deploy-a-project}

Selecione um projeto no painel **Projetos** e escolha **Ferramentas > Implementar no Lambda**. O suplemento pede um nome de função, uma região e o **nome** da função IAM (não o ARN), mostra o comando `dotnet lambda deploy-function` exato e a conta que vai utilizar, e executa-o no painel **Terminal** depois de confirmar. O suplemento não cria a função IAM nem vê o resultado: escolha **Atualizar** depois.

## O que foi experimentado {#what-was-tried}

A janela, a lista de funções, os registos e a linha de erro foram experimentados no OpenDevelop 6.0 em macOS com um substituto do `aws` que dá respostas fixas. A saída do `aws` e do `dotnet lambda` reais **não** foi verificada: não estavam instalados na máquina, pelo que a interpretação segue a documentação da AWS. **Implementar no Lambda** não foi executado contra a AWS. O Windows e o Linux não foram experimentados.
