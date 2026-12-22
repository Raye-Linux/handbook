# Les mises à jour

Raye se met à jour tout seul, sans vous déranger.

- Les **correctifs de sécurité** s'installent d'eux-mêmes, en arrière-plan.
- Les **autres mises à jour** sont téléchargées quand c'est un bon moment :
  ordinateur branché, connexion non limitée, aucun jeu en cours. La plupart
  s'installent alors tout de suite, pendant que vous travaillez, sans rien
  redémarrer.
- Quelques-unes, correctifs de sécurité compris, demandent un redémarrage :
  le noyau, les pilotes, les micrologiciels et le bureau lui-même, que le
  système garde chargés tant qu'il tourne. Chacune porte la mention
  **Redémarrage requis**, et elles s'installent quand vous choisissez
  **Mettre à jour et redémarrer** dans Démarrer, ou **Redémarrer
  maintenant** dans la notification ou dans les Paramètres.
- Avant chaque mise à jour, Raye garde une **sauvegarde du système**. Si une
  mise à jour pose problème, **Paramètres → Système → Récupération** remet
  le système comme avant.

Tout se voit dans **Paramètres → Raye Update** : ce qui attend, la dernière
vérification, et le bouton **Installer maintenant** quand rien ne demande
de redémarrage, pour ne pas attendre le prochain bon moment.

<a id="channels"></a>
## Choisir un canal

**Paramètres → Raye Update → Raye Insider** décide à quel moment vous recevez
les nouveautés :

- **Stable** : des mises à jour testées, pour tous les jours. C'est le canal
  recommandé.
- **Bêta publique** : les nouveautés quelques semaines en avance. Ouvert à
  tous.
- **Bêta** : les nouveautés pendant qu'on les termine. Attendez-vous à de
  petits problèmes.
- **Dev** : chaque changement dès qu'il est fait. Des choses peuvent casser.

Bêta et Dev demandent un compte Raye accepté : connectez-vous dans
**Paramètres → Comptes**, puis postulez sur rayelinux.com. Vous pouvez revenir
à Stable quand vous voulez. Rien n'est retiré : les versions plus récentes
restent en place jusqu'à ce que Stable les rattrape.

## Mettre les mises à jour en pause

Dans **Paramètres → Raye Update**, choisissez de **1 à 5 semaines**, puis
**Suspendre**. Pendant la pause, rien n'est vérifié ni téléchargé, sauf les
correctifs de sécurité, qui continuent de s'installer. **Reprendre les mises
à jour** met fin à la pause quand vous voulez.

## En option sur les processeurs x86-64-v3

Les paquets amd64v3 sont désactivés par défaut. Sur un PC qui utilise le noyau
Raye, cette option ajoute aussi le noyau Raye v3. Au redémarrage, il démarre
en priorité. Le noyau générique reste dans le menu de démarrage.

**Attention ! Après le changement, ce disque exige un processeur x86-64-v3. Il
ne démarrera plus sur un PC ou une machine virtuelle incompatible. Désactiver
l’option arrête les nouvelles installations amd64v3, mais laisse les paquets
déjà installés en place. En cas de doute, laissez l’option désactivée.**

La prochaine mise à jour téléchargera environ 750 Mo et réinstallera près de 1 500 paquets. Pour vérifier la compatibilité, lancez `/usr/libexec/raye-apt-v3 status`. Si votre processeur est compatible et que vous acceptez ces contraintes, lancez `sudo /usr/libexec/raye-apt-v3 enable --yes`.
