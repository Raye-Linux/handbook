# Guide du traducteur

Les traducteurs font parler Raye Linux dans votre langue : le bureau, les
applications, le site et ce manuel.

## Avant de commencer

- Lisez **Règles de la communauté** et **Rôles et niveaux**.
- Donnez votre **nom d'utilisateur GitHub** quand le bot le demande (dans les
  48 heures).

## Comment vous travaillez

1. Votre tâche de traduction vous est **confiée** pour votre ou vos langues :
   elle est obligatoire et a une échéance (voir Tâches dans « Rôles et niveaux »).
   Les autres tâches de la liste sont facultatives : prenez-en **une à la fois**
   (une langue, une application, une page). Besoin de plus de temps ? Dites-le
   sur la page de la tâche.
2. Travaillez dans les fichiers de traduction du dépôt, sur la branche `dev`,
   et envoyez une pull request vers `dev`.
3. Gardez les **mêmes termes** que le reste de Raye : regardez ce que disent
   déjà les autres pages et applications avant d'inventer un mot.
4. Gardez le **même ton** : des mots courts et simples, pour des personnes
   venant de Windows. Pas de jargon quand un mot simple suffit.
5. **Vérifiez votre texte dans l'interface réelle** : un mot long peut casser un
   bouton. Ne traduisez jamais une commande, un nom de fichier ni une variable.
6. Ne traduisez pas automatiquement pour envoyer directement. Vous pouvez utiliser
   un outil pour vous aider, mais vous lisez et corrigez chaque ligne.

## Où se trouvent les fichiers de traduction

Il n'y a **pas de dépôt de traduction unique** ni de dossier `translations/`.
Chaque dépôt Raye Linux possède son propre dossier `po/<lang>/` sur la branche **`dev`** :

- `Raye-Linux/installer` → `po/<lang>/` (installateur Calamares et premier démarrage)
- `Raye-Linux/settings` → `po/<lang>/raye-settings.po` (Paramètres Raye)
- `Raye-Linux/store` → `po/<lang>/` (Raye Store)
- `Raye-Linux/files` → `po/<lang>/` (modèle : `po/raye-files.pot`)
- `Raye-Linux/apps` → `<app>/po/<lang>/` (`calendar`, `clock`, `controlpanel`, `graphics`, `portal`, `regedit`, `scan`, `taskmanager`)
- `Raye-Linux/theme` → `shell/po/<lang>/` et `style/po/<lang>/`

## Ajouter une nouvelle langue (ex. `po/nl/`)

Si le dossier de votre langue n'existe **pas encore** dans un dépôt, **oui — créez-le vous-même !**

1. Placez-vous sur la branche `dev` et créez `po/<lang>/` (par exemple `po/nl/` pour le néerlandais).
2. Copiez le modèle `.pot` s'il existe (comme `files/po/raye-files.pot`), ou copiez un fichier `.po` existant (par exemple depuis `po/fr/` ou `po/de/`) en gardant exactement le même nom de fichier.
3. Mettez à jour l'en-tête `Language: <lang>\n` (par exemple `Language: nl\n`).
4. Gardez chaque `msgid` intact et écrivez votre traduction dans chaque `msgstr`.
5. Vous n'avez **pas** besoin de modifier `CMakeLists.txt` — la compilation installe automatiquement tous les catalogues trouvés dans `po/<lang>/`.
6. Ouvrez une pull request vers la branche **`dev`** et envoyez le lien de la PR comme preuve sur `/api/team/me` ou via `/tasks`.

## Langues

L'anglais est la source. Le français est maintenu par l'équipe. Pour une autre
langue, prévenez-en dans le salon `#translators` avant de commencer, pour que
deux personnes ne fassent pas le même travail.

## Aller plus loin

Les traductions fusionnées rapportent des points. À 70 points et après 3 jours,
vous devenez **traducteur senior**, qui peut relire les traductions des autres.
