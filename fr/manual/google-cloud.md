# Google Cloud

L'AddIn Google Cloud montre l'état de l'outil en ligne de commande Google Cloud (`gcloud`), répertorie vos services Cloud Run et leurs journaux, et déploie un projet sur Cloud Run. C'est une interface pour `gcloud` : il ne le contient pas, et il ne demande ni ne stocke jamais de mot de passe ou de jeton.

> **Nouveau et en préversion.** L'AddIn fait partie de la release `v6.0.2` de [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) et fonctionne avec OpenDevelop 6.0.0 et version ultérieure. Installez-le depuis le **Gestionnaire d'AddIns**, comme le décrit [AddIns supplémentaires](extra-addins.md).

## Ce qu'il vous faut d'abord {#what-you-need-first}

- La [Google Cloud CLI](https://cloud.google.com/sdk/docs/install). L'AddIn cherche `gcloud` dans le `PATH` et dans les dossiers d'installation habituels.
- Un projet Google Cloud avec la facturation activée, pour répertorier ou déployer des services. Cloud Run est un service payant, même lorsque l'utilisation reste dans le quota gratuit.
- Pour le déploiement, la **Cloud Run Admin API** activée dans ce projet, et un projet que vous avez ouvert comme dossier approuvé.

## Indiquer à OpenDevelop où se trouve gcloud {#tell-opendevelop-where-gcloud-is}

Si `gcloud` est installé à un endroit où l'AddIn ne cherche pas, choisissez-le sous **Outils > Options > Outils > Google Cloud**. La page montre ce que trouve la recherche automatique. Laissez la zone vide pour l'utiliser. Un fichier que vous choisissez est utilisé seul : s'il n'existe pas, la fenêtre Google Cloud le signale au lieu d'utiliser un autre `gcloud`.

## Examiner vos services {#look-at-your-services}

Avec OpenDevelop 6.0.2 et antérieur, la fenêtre peut afficher une ancienne indication à la première ouverture. OpenDevelop 6.0.3 corrige cela.

1. Choisissez **Outils > Google Cloud...**. La fenêtre affiche la version de `gcloud`, le compte, le projet, la région et l'existence ou non des Application Default Credentials.
2. S'il n'y a pas de compte, choisissez **Sign In (gcloud)...**. Cela exécute `gcloud auth login` dans le volet **Terminal**, et vous vous connectez dans le navigateur comme `gcloud` le demande.
3. La liste montre les services Cloud Run du projet. Sélectionnez-en un pour voir son URL, sa disponibilité et sa dernière révision, et utilisez **Logs** pour afficher ses dernières lignes de journal dans la fenêtre **Sortie**, ou **Copy URL**.

Quand `gcloud` signale une erreur, comme une autorisation manquante ou une API non activée, la fenêtre affiche son message en bas.

## Déployer un projet {#deploy-a-project}

Sélectionnez un projet dans le volet **Projets** et choisissez **Outils > Deploy to Cloud Run...**. L'AddIn demande un nom de service et une région, montre la commande `gcloud run deploy` exacte et l'exécute dans le volet **Terminal** après votre confirmation. Répondez-y aux propres questions de `gcloud`, par exemple s'il faut autoriser les requêtes non authentifiées. L'AddIn ne voit pas le résultat : choisissez ensuite **Actualiser** dans la fenêtre Google Cloud.

Il existe aussi un modèle de projet **Cloud Run Web** pour une API minimale ASP.NET Core qui écoute sur le port fourni par Cloud Run.

## Ce qui a été essayé {#what-was-tried}

La fenêtre, la liste des services, les journaux et la ligne d'erreur ont été essayés dans OpenDevelop 6.0 sous macOS avec un substitut de `gcloud` qui donne des réponses fixes. L'analyse de la sortie réelle de `gcloud` 596.0.0 a été vérifiée avec un vrai `gcloud`, connecté à un projet, et un vrai service Cloud Run a été répertorié et ses journaux lus avec les mêmes commandes. **Deploy to Cloud Run...** n'a pas été exécuté contre Google Cloud depuis l'IDE. Windows et Linux n'ont pas été essayés.
