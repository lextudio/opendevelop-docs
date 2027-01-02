# AWS Lambda

L'AddIn AWS Lambda montre l'état de l'outil en ligne de commande AWS (`aws`), répertorie vos fonctions Lambda et leurs journaux, et déploie un projet sur Lambda. C'est une interface pour `aws` et pour `dotnet lambda` : il ne contient ni l'un ni l'autre, et il ne demande ni ne stocke jamais de mot de passe, de clé ou de jeton.

> **Nouveau et en préversion.** L'AddIn fait partie de la release `v6.0.2` de [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) et fonctionne avec OpenDevelop 6.0.0 et version ultérieure. Installez-le depuis le **Gestionnaire d'AddIns**, comme le décrit [AddIns supplémentaires](extra-addins.md).

## Ce qu'il vous faut d'abord {#what-you-need-first}

- L'[AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html), connectée (par exemple avec `aws sso login`) et avec une région par défaut. L'AddIn cherche `aws` dans le `PATH` et dans les dossiers d'installation habituels.
- Pour le déploiement, l'outil global **Amazon.Lambda.Tools** (`dotnet tool install -g Amazon.Lambda.Tools`), un rôle IAM existant pour la fonction, et un projet que vous avez ouvert comme dossier approuvé. Lambda est un service payant, même lorsque l'utilisation reste dans le quota gratuit.

## Indiquer à OpenDevelop où se trouve aws {#tell-opendevelop-where-aws-is}

Si `aws` est installé à un endroit où l'AddIn ne cherche pas, choisissez-le sous **Outils > Options > Outils > AWS Lambda**. La page montre ce que trouve la recherche automatique. Un fichier que vous choisissez est utilisé seul : s'il n'existe pas, la fenêtre le signale.

## Examiner vos fonctions {#look-at-your-functions}

1. Choisissez **Outils > AWS Lambda...**. La fenêtre affiche la version de `aws`, le compte, la région et l'identité avec laquelle vous êtes connecté.
2. S'il n'y a pas d'identité, choisissez **Sign In (SSO)...**. Cela exécute `aws sso login` dans le volet **Terminal**.
3. La liste montre les fonctions Lambda de la région. Sélectionnez-en une pour voir son runtime, son état, sa mémoire et son ARN, utilisez **Logs** pour afficher la dernière heure de son journal dans la fenêtre **Sortie**, ou **Copy ARN**.

Quand `aws` signale une erreur, comme une autorisation manquante, la fenêtre affiche son message en bas.

## Déployer un projet {#deploy-a-project}

Sélectionnez un projet dans le volet **Projets** et choisissez **Outils > Deploy to Lambda...**. L'AddIn demande un nom de fonction, une région et le **nom** du rôle IAM (et non son ARN), montre la commande `dotnet lambda deploy-function` exacte et le compte qu'il utilisera, puis l'exécute dans le volet **Terminal** après votre confirmation. L'AddIn ne crée pas le rôle et ne voit pas le résultat : choisissez ensuite **Actualiser**.

## Ce qui a été essayé {#what-was-tried}

La fenêtre, la liste des fonctions, les journaux et la ligne d'erreur ont été essayés dans OpenDevelop 6.0 sous macOS avec un substitut de `aws` qui donne des réponses fixes. La sortie des vrais `aws` et `dotnet lambda` n'a **pas** été vérifiée : ils n'étaient pas installés sur la machine, et l'analyse suit donc la documentation d'AWS. **Deploy to Lambda...** n'a pas été exécuté contre AWS. Windows et Linux n'ont pas été essayés.
