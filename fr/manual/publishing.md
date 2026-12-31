# Publier un programme

Quand votre programme est prêt pour d'autres personnes, OpenDevelop peut produire ce qu'elles installeront : une image disque pour macOS, un package pour Windows ou Linux, une application Android ou un dossier pour un serveur web.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pour suivre les étapes dans l'IDE, utilisez une visite guidée : [Publier une application OpenAvalon](walkthroughs/publish-program.md).
<!-- /walkthroughs -->

## Ce que vous pouvez produire {#formats}

| Résultat | Pour | Produit sur |
|---|---|---|
| Image disque (`.dmg`) ou application (`.app`, aussi en `.zip`) | macOS | macOS |
| Package (`.msix`) | Windows et le Microsoft Store | Windows |
| Package (`.deb`) | Debian et Ubuntu | Linux ou macOS |
| Bundle (`.aab`) ou fichier d'installation directe (`.apk`) | Android et Google Play | Tout système |
| Dossier pour un serveur web | Navigateurs | Tout système |

La commande existe pour les programmes qui utilisent OpenAvalon, pour les programmes Uno Platform de bureau et pour les projets Android et navigateur. Les packages pour Windows et Linux nécessitent `OpenAvalon.Sdk` 12.0.0-preview.236 ou plus récent.

Les autres programmes à fenêtres n'obtiennent que les formats pour macOS, et seulement s'ils ciblent un framework simple comme `net10.0`. Un projet pour WPF ou Windows Forms de Microsoft, avec une cible telle que `net10.0-windows`, n'a pas la commande : utilisez `dotnet publish` dans le [Terminal](terminal.md). Un projet ASP.NET Core a [**Publier dans un dossier...**](web-projects.md#publish).

## Publier {#publish}

1. Dans le volet **Projets**, faites un clic droit sur le projet et choisissez **Publier…**.
2. **Éléments à créer :** choisissez le résultat. Ce qui ne peut pas être produit sur votre ordinateur est grisé, avec la raison.
3. **À propos de l'application :** saisissez le nom, l'identifiant d'application, par exemple `com.example.notes`, et la version. Pour un `.deb`, saisissez aussi le **Responsable**, sous la forme `Name <name@example.com>`. Toute personne qui obtient le package peut le lire. Ces valeurs sont enregistrées dans le fichier projet.
4. **Options :** choisissez le processeur et [la signature](#signing). Ces choix vous appartiennent et ne modifient pas le projet.
5. Choisissez le **Dossier du résultat**, puis lancez. Un résultat plus ancien dans ce dossier est conservé.
6. La dernière page répertorie les étapes, avec une coche et la durée de chacune. Quand c'est terminé, **Afficher dans le dossier** ouvre le dossier.

En cas d'échec, le volet **Sortie** indique pourquoi.

La dernière page montre aussi la commande : c'est un seul `dotnet publish` avec des propriétés. Copiez-la pour faire la même chose dans un script ou en CI. Les mots de passe n'y figurent pas.

Sous macOS, **Personnaliser…** crée des fichiers dans le projet, comme `Platforms/macOS/Info.plist`, dans lesquels vous pouvez ajouter des informations. Ils sont utilisés à partir de là.

## Avez-vous besoin d'une signature ? {#signing}

Une signature indique au système qui a créé le programme. Pour un premier test, vous pouvez vous passer d'une signature à vous :

| Pour | Sans votre propre signature | Avec elle |
|---|---|---|
| macOS | macOS bloque d'abord le téléchargement. Les utilisateurs l'autorisent dans **System Settings > Privacy & Security** | Il s'ouvre normalement, après qu'Apple l'a vérifié |
| Windows | Le Microsoft Store prend le package et le signe lui-même. En dehors du Store, Windows ne l'installe pas | Windows l'installe là où le certificat est approuvé |
| Linux | Un `.deb` n'est pas signé | |
| Android | Une clé de test, pour les essais uniquement | Google Play l'accepte |

Les clés et les certificats vous appartiennent et non au projet. Ils sont dans **Outils > Options > Outils**, sur une page pour chaque type. Les mots de passe sont conservés dans le magasin de secrets de votre système. Un ordinateur Linux sans tel magasin demande le mot de passe à chaque fois.

### macOS {#macos}

Il vous faut une adhésion payante à l'Apple Developer Program et une clé d'App Store Connect. Choisissez **Ajouter une équipe** à côté de **Signature** et suivez les étapes. La clé a besoin de l'accès **Admin**, et Apple ne propose son fichier qu'une fois ; conservez-le donc en lieu sûr. OpenDevelop le conserve dans le trousseau du Mac. Ce n'est pas la connexion avec Xcode qu'utilisent les [applications iOS](ios-apps.md#sign-the-app).

Si votre Mac n'a pas encore de certificat **Developer ID Application**, OpenDevelop vous guide dans la demande. Il signe ensuite le programme, l'envoie à Apple pour la vérification et joint la réponse au résultat.

Les étapes de la dernière page sont la signature, la création de l'image disque, son envoi à Apple, l'attente de la vérification d'Apple et l'ajout de la réponse. Pendant la signature, il compte les fichiers, par exemple « 60 / 87 ». La vérification d'Apple prend généralement quelques minutes, parfois plus.

- Si macOS demande le mot de passe de votre trousseau, sélectionnez **Always Allow**. Sinon, il le redemande pour chaque fichier.
- macOS ne peut pas signer une application qui a, à côté du programme, dans `Contents/MacOS`, un dossier dont le nom contient un point. OpenDevelop le signale au début. De tels dossiers ont leur place dans `Contents/Resources`.

Pour une application que vous avez déjà générée, utilisez **Outils > Signer une application Mac…**. Cela travaille sur une copie et ne modifie pas l'application elle-même.

### Windows {#windows}

**Signature Windows** répertorie vos certificats de signature de code. Si la clé est sur un jeton de signature, une fenêtre du jeton peut demander son code PIN.

**Créer un certificat de test…** crée un certificat valide un an. OpenDevelop le conserve dans un fichier, et non dans le magasin de certificats de Windows. Windows n'installe un package signé avec lui que sur les ordinateurs où le certificat est approuvé : choisissez **Enregistrer le certificat…**, emportez le fichier là-bas et approuvez-le vous-même. OpenDevelop ne le fait pas.

Pour le Microsoft Store, choisissez **Non signé, pour le Microsoft Store** et saisissez l'**Éditeur** qu'affiche Partner Center.

### Android {#android}

**Signature Android** contient vos clés. **Ajouter une clé Android…** en crée une nouvelle ou en prend une dans un fichier.

::: warning Conservez une copie de la clé
Chaque mise à jour d'une application a besoin de la même clé qu'auparavant. Si vous perdez la clé ou son mot de passe, vous pourriez ne plus pouvoir mettre à jour l'application. Utilisez **Enregistrer une copie…**.
:::

Retirer une clé de la liste ne supprime pas son fichier.

## Ce qui a été essayé {#what-was-tried}

Les développeurs ont essayé ceci avant la publication de 6.0.0 :

| Résultat | Ce qui a été essayé |
|---|---|
| `.msix` | Créé avec l'assistant sous Windows x64, non signé. Le programme qu'il contient démarre ; le package n'a pas été installé |
| `.deb` | Créé avec l'assistant sous Ubuntu 26.04 sur ARM64, et son contenu vérifié. Le programme démarre. Son installation avec `apt` n'a pas été essayée |
| `.app` et `.zip` | Créés sous macOS avec la même commande, sans certificat. Le programme n'a pas été démarré |
| `.apk` | Signé avec une clé créée par OpenDevelop et vérifié avec `apksigner` de Google. Non installé |
| `.dmg`, `.aab`, dossier pour un serveur web | Non essayés |
| Pages des clés Android et Windows | Ajout, enregistrement et suppression d'une clé Android, sous Windows et Ubuntu |

La signature avec un vrai certificat d'Apple a été essayée une fois dans **Signer une application Mac**. Le certificat a fonctionné, mais macOS a refusé l'application, car elle avait, à côté du programme, un dossier dont le nom contenait un point. La vérification d'Apple n'a pas été essayée depuis cette fenêtre ni depuis **Publier…**.
