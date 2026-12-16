# Guide du modérateur

Vous gardez le serveur sûr et convivial. Vous n'avez pas besoin d'être strict,
vous devez être juste, calme et cohérent. Lisez d'abord **Règles de la
communauté**.

## Probation

Les nouveaux modérateurs commencent en probation (le rôle *Modérateur
(probation)*). Vous voyez tout et vous apprenez, et le propriétaire met fin à
la probation quand vous êtes prêt. Jusque-là, si vous avez un doute, demandez
dans le salon de l'équipe avant d'agir.

## Les commandes

Toutes sont des commandes slash de RivenBot. Donnez une raison à chaque fois.

| Commande | Usage |
|---|---|
| `/warn user reason` | un avertissement officiel ; la raison est obligatoire |
| `/warnings user` | voir les avertissements d'un membre |
| `/unwarn` | retirer un avertissement qui était faux |
| `/clear-warns user` | retirer tous les avertissements (rare, expliquez pourquoi dans le salon de l'équipe) |
| `/timeout user duration [reason]` | rendre muet pendant un moment : `10m`, `1h`, `1d` |
| `/untimeout user` | mettre fin à un timeout plus tôt |
| `/kick user [reason]` | retirer du serveur ; la personne peut revenir |
| `/ban user [reason] [days]` | bannissement permanent ; `days` (0 à 7) supprime les messages récents |
| `/temp-ban give user duration [reason]` | bannir pendant un nombre de **minutes** |
| `/temp-ban remove user`, `/temp-ban list` | lever un bannissement temporaire, lister ceux en cours |
| `/unban id-or-tag` | lever un bannissement |
| `/sanctions-history user` | tout ce que la personne a déjà reçu |
| `/slowmode` | ralentir un salon pendant une discussion animée |

## Quand utiliser quoi

- **Rien, ou un mot aimable** : premier petit écart, un nouveau venu qui n'a
  pas lu les règles, une blague qui a un peu dépassé les bornes. Expliquez,
  ne punissez pas.
- **Avertir** : une infraction claire, ou quelqu'un qui a ignoré votre rappel.
- **Timeout** : une discussion animée (donnez 10 minutes pour se calmer),
  du spam, ou le troisième avertissement. Commencez court : 10 minutes, 1 heure,
  1 jour.
- **Expulser** : infraction grave, ou quelqu'un qui revient sans cesse après
  des timeouts.
- **Bannir ou bannissement temporaire** : menaces, harcèlement, haine, fuite
  de données privées, logiciel malveillant, raids. Pour un bannissement dont
  vous n'êtes pas sûr, utilisez d'abord `/temp-ban` et demandez l'avis de
  l'équipe.

Vérifiez toujours `/sanctions-history` avant de choisir : la réponse pour une
première faute n'est pas la réponse pour la cinquième.

## Escalade

1. Vous n'êtes pas sûr, ou la personne fait partie de l'équipe : demandez dans
   le salon de l'équipe.
2. Un modérateur senior ou un admin donne un second avis.
3. Le propriétaire décide des cas qui changent le rôle de quelqu'un, du
   bannissement d'un membre de l'équipe, et de tout ce qui touche à la loi.

Vous ne modérez jamais une discussion dans laquelle vous êtes impliqué :
appelez un autre modérateur.

## Comment les sanctions affectent le Trust Score

Seules les sanctions données par une **personne** comptent, jamais les filtres
automatiques du bot. Quand la personne sanctionnée est un **membre de
l'équipe**, le site retire des points une fois par sanction : avertissement 2,
timeout 4, expulsion 8, bannissement 15, et 10 points au maximum par jour (une
grosse sanction est répartie sur plusieurs jours). Un bannissement temporaire
est écrit dans le journal mais ne coûte pas de points pour l'instant. Les
modérateurs sont donc prudents avec les membres de l'équipe : une sanction est
une décision, pas une réaction.

## Bonnes habitudes

- Écrivez la raison comme si la personne (et le propriétaire) allait la lire.
  Ils peuvent la lire.
- Ne discutez jamais d'une sanction dans le salon public.
- N'utilisez jamais vos pouvoirs sur vous-même, vos amis ou quelqu'un avec qui
  vous vous êtes disputé.
- Faites la même chose dans la même situation, pour tout le monde.
- Fatigué ou en colère ? Attendez. Une sanction peut être donnée demain, mais
  elle ne peut pas être reprise.

Bien faire ce travail rapporte aussi des points : une modération propre et bien
expliquée, des réponses utiles et des bugs confirmés comptent.
