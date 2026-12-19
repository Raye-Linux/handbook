# Problèmes connus

<a id="known-1"></a>
Dans FL Studio, Raye ASIO reste à 44,1 kHz même si vous choisissez 48 kHz.

<a id="known-2"></a>
TikTok LIVE Studio reste à tester sur une carte graphique physique. Pour
diffuser dès maintenant, utilisez OBS Studio.

<a id="known-3"></a>
Si votre PC ne pouvait pas afficher l’ukrainien, ouvrez une fois Paramètres →
Heure et langue → Langue après la mise à jour.

<a id="known-4"></a>
Sous Secure Boot, si vous manquez l’écran bleu d’inscription de la clé,
utilisez le nouveau code affiché au démarrage suivant. Le code de
l’installateur a expiré.

<a id="known-5"></a>
Dans une machine virtuelle avec VirtIO GPU, l’écran peut rester noir après la
mise en veille. Enregistrez votre travail et arrêtez la machine au lieu de la
mettre en veille.

## Autres limites à connaître

**Les anciennes cartes AMD peuvent démarrer en basse résolution.** Certaines
cartes des séries RX 400 et 500 affichent une basse résolution avec peu
d'images par seconde sur certains PC. Quand le bureau ne s'affiche pas deux
fois de suite, Raye passe tout seul à un mode d'affichage plus simple, ce qui
aide certaines cartes mais pas toutes. Si cela vous arrive, dites-le dans
#bugs sur Discord : l'équipe y travaille encore.

**Pas de noyau Raye avec le pilote NVIDIA.** Les modules précompilés de
NVIDIA ne se chargent qu'avec le noyau standard : Paramètres ne propose donc
pas le noyau Raye sur un PC qui les utilise, et dit pourquoi.

**L'appli Carte graphique est nouvelle.** Sa courbe de ventilateur et sa
limite de puissance ont été vérifiées sur des données de test, pas encore
sur chaque génération de carte AMD. Rétablir les valeurs par défaut remet
la carte comme elle était.

**Tous les programmes Windows ne fonctionnent pas.** Les applis faites
uniquement pour le Microsoft Store ne peuvent pas fonctionner du tout. Les
programmes qui existent aussi pour Raye (Discord, Steam) s'installent mieux
depuis le Raye Store.

**Les alarmes ne sonnent que lorsque le PC est allumé.** Horloge ne peut pas
encore sortir le PC de la veille : une alarme manquée pendant la veille
s'affiche comme manquée au réveil.
