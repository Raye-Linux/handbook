# Guide du développeur

Les développeurs écrivent du code pour Raye Linux. Cette page est la version
courte de notre façon de travailler.

## Avant de commencer

- Lisez **Règles de la communauté** et **Rôles et niveaux**.
- **Donnez votre nom d'utilisateur GitHub** au bot quand il le demande (dans les
  48 heures), sinon le rôle est retiré et vous devrez postuler à nouveau.
- **Règle clean-room, sans exception.** Ne copiez et ne portez jamais de code,
  de réglages ni de correctifs venant de CachyOS, Bazzite, Nobara ou de toute
  autre distribution. Étudiez ce qui ne marche pas, puis écrivez votre propre
  solution.

## Où se trouve le code

Tous les dépôts sont dans l'organisation Raye-Linux sur GitHub
(https://github.com/Raye-Linux) : iso, kernel, settings, theme, store, files,
update, website, handbook et les autres. Les mêmes dépôts sont copiés sur
Codeberg, GitLab et le Forgejo de Raye.
Le dépôt `raye-shade` contient les paquets, la configuration et la documentation de Raye Shade (l'édition sécurité de Raye Linux).

## Comment vous travaillez

1. **Une tâche à la fois.** Une tâche proposée est facultative : le bot vous
   envoie une proposition avec un lien, et refuser ne coûte rien. Une fois
   acceptée, terminez-la avant son échéance (2 points en moins, une fois, si
   vous la ratez) avant de prendre la suivante.
2. **Branche `dev`.** Chaque modification va dans `dev`, jamais dans `main`. Le
   propriétaire fait passer `dev` dans `main` quand c'est prêt.
3. **Les tests d'abord.** Écrivez le test qui échoue sans votre modification,
   puis la modification. Pas de changement sans test, sauf s'il ne s'agit que de
   texte.
4. **Pull request.** Ouvrez une pull request vers `dev`. Le titre est une phrase
   courte en anglais. Pas de signature générée ni de mention d'IA dans les
   commits.
5. **Chaque PR est vérifiée automatiquement**, toutes les quelques minutes, et un
   humain peut la relire. Une PR fusionnée rapporte des points, un build rouge ou
   une PR annulée en fait perdre.
6. **Vérifiez avant de commencer.** Cherchez dans les PR ouvertes et les commits
   récents du dépôt : si quelqu'un s'en occupe, prenez autre chose.
7. **La stabilité d'abord.** Chaque modification doit être mesurable et
   réversible, et ne doit jamais risquer le démarrage, les mises à jour ni les
   données des utilisateurs.

## Preuve pour une tâche

Quand vous terminez une tâche, envoyez la preuve sur la page de la tâche : un
lien (pull request ou commit) ou une capture d'écran, plus un court texte. Les
fausses preuves coûtent des points.

## Serveur de laboratoire

L'accès au serveur de laboratoire est le niveau 3. C'est une décision du
propriétaire, une personne à la fois, jamais automatique. Sans cet accès, vous
travaillez à partir des dépôts seulement.

## Aller plus loin

Votre Trust Score monte avec les pull requests fusionnées et les builds verts.
À 70 points et après 3 jours, vous devenez **développeur senior**.
