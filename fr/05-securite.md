# Sécurité : chiffrement, clé de récupération, démarrage

## Connexion et récupération

Dans l’installateur, choisissez la connexion par code PIN ou par mot de passe
et configurez vos questions de sécurité. Vous pourrez modifier vos choix dans
Paramètres → Comptes → Options de connexion.

Votre code PIN ouvre la session et déverrouille l’écran. Votre mot de passe
fonctionne toujours et reste nécessaire pour sudo. En cas d’oubli, utilisez le
lien sous le champ de connexion ou de déverrouillage. Répondez aux questions
que vous avez configurées pour choisir un nouveau code ou mot de passe.

Le disque chiffré a son propre mot de passe. Gardez aussi sa clé de
récupération en lieu sûr.

## Le disque chiffré

Si vous avez coché **Chiffrer le système** à l'installation, tout le disque
est chiffré : sans le mot de passe, un ordinateur volé ne livre rien.

Sur la plupart des ordinateurs récents, la **puce de sécurité** (TPM) ouvre
le disque toute seule au démarrage, puis vous ouvrez votre session avec votre
code PIN ou votre mot de passe. Si la puce ne répond pas (mise à jour du micrologiciel, disque
déplacé dans un autre ordinateur), l'écran de démarrage demande le mot de
passe du disque.

## La clé de récupération

L'installation crée une **clé de récupération** : huit groupes de six
chiffres, affichés par la fenêtre qui s'ouvre à votre première connexion.
Raye la garde dans **.local/share/raye/recovery-key**, dans votre dossier
personnel. Elle ouvre le disque si vous oubliez son mot de passe : tapez-la
à la place du mot de passe, à l'écran de démarrage.

**Notez-la** sur papier ou dans un gestionnaire de mots de passe, rangez-la
ailleurs que dans l'ordinateur, puis **supprimez le fichier**.
**Paramètres → Confidentialité et sécurité → Sécurité de l'appareil** vous
le rappelle tant que le fichier est là.

## Si l'ordinateur plante

L'écran devient violet et l'œil Raye s'affiche : vos fichiers sont en
sécurité et l'ordinateur redémarre seul après 30 secondes.

## Le noyau Raye (facultatif)

**Paramètres → Pilotes → Noyau Raye** propose le même noyau, avec l'écran de
plantage Raye. Avec le démarrage sécurisé, il faut enregistrer la clé Raye
une fois : au redémarrage, un écran bleu apparaît. Appuyez sur une touche
**dans les 10 secondes**, choisissez **Enroll MOK**, **Continue**, **Yes**,
tapez le code à 6 chiffres affiché par Paramètres, puis **Reboot**. Le noyau
d'origine reste installé en secours.

### « bad shim lock signature » au démarrage

Avec Secure Boot activé, un démarrage qui s'arrête sur
`error: bad shim lock signature` / `you need to load the kernel first`
veut dire que le firmware ne connaît pas la clé Raye : le noyau Raye est
signé, mais sa clé doit être enrôlée une fois (un MOK). Cela arrive
quand Secure Boot était désactivé pendant la mise en place du noyau Raye
puis est activé ensuite, ou quand les clés du firmware ont été
réinitialisées.

1. Redémarrez, ouvrez la configuration du firmware et **désactivez**
   Secure Boot.
2. Démarrez Raye, ouvrez **Paramètres → Pilotes → Noyau Raye** et
   enrôlez la clé comme décrit plus haut (ou, dans un terminal :
   `sudo mokutil --import /usr/share/raye/kernel/raye-boot.der`, choisissez
   un mot de passe à usage unique, redémarrez, puis **Enroll MOK** et
   saisissez ce mot de passe).
3. Redémarrez encore une fois, puis **réactivez** Secure Boot.

Désormais Raye garde le noyau signé d'Ubuntu en secours tant que la clé
n'est pas réellement enrôlée. La clé (partie publique) est aussi sur
https://dl.rayelinux.com/keys/raye-boot.der ; le noyau et ses modules sont toujours
signés, rien n'a besoin d'être laissé non signé.

## Les cartes Wi-Fi Broadcom

Certains portables plus anciens ont une carte Wi-Fi Broadcom qui ne marche
qu'avec le pilote fermé de Broadcom. Si l'ordinateur a une de ces cartes, Raye
installe ce pilote tout seul. Les cartes que les pilotes libres font bien
marcher ne changent pas.

Ce pilote a une limite : certaines protections du processeur dans le noyau ne
couvrent pas le code de Broadcom. Le reste du système les garde. Pour éviter
ce pilote, utilisez un adaptateur Wi-Fi USB ou un câble réseau, et retirez-le
avec `sudo apt remove linux-modules-broadcom-wl-raye`.

## Démarrer sur Windows

Si Windows est installé à côté, **Redémarrer sur Windows** dans le menu
redémarre directement dessus, une seule fois.

## Root et sudo

Les changements qui touchent tout le système (installer pour tout le
monde, le pare-feu, le menu de démarrage) s'exécutent en tant que
**root**, le compte du système. Raye demande d'abord : une fenêtre nomme
le programme et demande un mot de passe.

- Un **utilisateur sudo** tape son propre mot de passe. Le compte créé à
  l'installation en est un.
- Un **utilisateur standard** ne peut pas faire ces changements seul : la
  fenêtre demande le mot de passe d'un utilisateur sudo du PC.

**Paramètres → Comptes → Autres utilisateurs → Type de compte** passe de
l'un à l'autre.
