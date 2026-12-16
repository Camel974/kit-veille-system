---
name: veille-installation
description: Questionnaire d'installation du Kit Veille SYSTEM. Pose à l'élève, en QCM cliquables, toutes les questions dont la veille a besoin (niveau, niche, cible, offre, prix, CA actuel, objectif, réseaux, volume, matériel, formats, langue et marchés, heure, concurrents, CTA, exclusions), puis écrit les réponses dans SON Brain (Markdown, lisible dans Obsidian), crée le carnet de retours et propose la tâche planifiée quotidienne. Use when « installe le kit veille », « installe le kit », « questionnaire de veille », « refais mon questionnaire de veille », « change mes réglages de veille », « configure ma veille », ou quand veille-quotidienne ne trouve pas ~/.claude/veille-system.json.
---

# Installation du Kit Veille SYSTEM

But : en 5 minutes de clics, Claude connaît l'élève assez bien pour lui sortir chaque jour 20 vidéos qu'il peut refaire seul.

## Règles
- Parle simple, tutoie, phrases courtes, pas de tiret cadratin. L'élève peut être un débutant total.
- Toutes les questions en **boutons cliquables** (outil AskUserQuestion), ta recommandation en premier avec « (Recommandé) ». Au plus 4 questions par écran. L'élève peut toujours écrire sa propre réponse (« Autre »).
- Une réponse déjà connue (Brain existant, `00-Moi/profil-veille.md`, message de l'élève) : ne la redemande pas, montre-la et passe.
- Ne crée aucun compte, ne paie rien, ne te connecte à rien à la place de l'élève.

## Étape 0 : où est son Brain ?
1. Si `~/.claude/veille-system.json` existe : lis le chemin `brain` et le fichier `<brain>/00-Moi/profil-veille.md`. C'est une **mise à jour** : repose seulement ce que l'élève veut changer (1 question « Qu'est-ce que tu veux changer ? », multiSelect).
2. Sinon : cherche un Brain existant (`~/Documents/Brain`, un coffre Obsidian que l'élève te nomme). Aucun : propose `~/Documents/Brain` (Recommandé) ou un autre dossier.

## Étape 1 : les questions (4 écrans)
Écran 1 · qui tu es
- **Niveau** : Débutant, je pars de zéro ou presque (Recommandé si CA < 3 000 €) · Avancé, je fais déjà 3 000 à 10 000 €/mois.
- **Ton sujet (ta niche)** : Business / argent en ligne · Sport / nutrition · Développement perso / mindset · (Autre : écris ton sujet, ex. cuisine, gaming, beauté).
- **Ce que tu vends** (en une ligne juste après, sans écran de plus) : coaching, formation, service (montage, design, pub...), rien encore.
- **Réseaux où tu publies** (multiSelect) : Instagram (Recommandé) · TikTok (Recommandé) · YouTube Shorts · Pas encore.
- **Langue et marchés à surveiller** (multiSelect) : Français (Recommandé) · Anglais (les formats y arrivent 3 à 6 mois avant) · Espagnol.

Écran 2 · ton business
- **Cible** : 18-25 ans étudiants ou salariés · 25-35 ans qui veulent changer de vie · Entrepreneurs qui ont déjà un business · (Autre : écris-la).
- **Ton offre** : Accompagnement 1 à 1 · Programme de groupe · Produit à moins de 100 € · Pas encore d'offre.
- **Prix** : Moins de 500 € · 500 à 2 000 € · 2 000 à 6 000 € · Plus de 6 000 €.
- **CA actuel par mois** : 0 € · Moins de 1 000 € · 1 000 à 3 000 € · 3 000 à 10 000 €.

Écran 3 · ton objectif et ton matériel
- **Objectif dans 6 mois** : Premiers 1 000 €/mois · 3 000 €/mois · 10 000 €/mois · Plus de 10 000 €/mois.
- **Matériel** (multiSelect) : Juste mon téléphone (Recommandé) · Un micro-cravate · Une lumière · Un trépied.
- **Formats que tu peux tourner** (multiSelect) : Face caméra seul (Recommandé) · Écran ou texte à l'écran · Mise en scène / sketch seul · Voix off sur des images.
- **Heure de la veille chaque jour** : 7 h (Recommandé, tu l'as au réveil) · 12 h · 18 h · 21 h.

Écran 4 · ta veille
- **Vidéos par jour** : 20 : 14 Instagram + 6 TikTok (Recommandé) · 20 : 10 + 10 · 10 pour commencer.
- **Concurrents** : Je te donne 3 à 10 pseudos (écris-les dans « Autre ») · Trouve-les pour moi (Recommandé si débutant).
- **Ton appel à l'action** : « Commente [mot-clé] et je t'envoie... » (Recommandé) · « Lien en bio » · Pas encore.
- **À ne jamais te proposer** (multiSelect) : Vidéos à plusieurs (podcast, interview) · Luxe et frime · Finance, bourse, crypto · Rien de spécial.

Si l'élève a choisi « Commente [mot-clé] » : demande-lui en une ligne le mot-clé et ce qu'il envoie.

## Étape 2 : écrire dans son Brain
1. Écris les réponses dans un fichier JSON temporaire (dossier de travail du moment), clés : `prenom, niveau, niche, modele, cible, offre, prix, ca_actuel, objectif, reseaux, volume, repartition, materiel, formats_ok, langues, heure_veille, concurrents, cta, exclusions, brain`. `concurrents` = liste de `{"pseudo", "reseau", "tiktok", "instagram", "type"}` ou de pseudos. `tiktok` et `instagram` : l'URL du profil ou le pseudo ; `""` = pas de compte sur ce réseau (le script met alors un lien « Chercher »). Prénom : celui que l'élève t'a donné, sinon demande-le en une ligne.
2. Lance (Windows : `python`, Mac : `python3`) :
   `python ~/.claude/skills/veille-installation/scripts/creer_brain.py --reponses <fichier.json>`
   Il ne supprime jamais rien et n'écrase jamais un fichier de l'élève : il remplace seulement son propre bloc.
3. Relis `<brain>/00-Moi/profil-veille.md` et `<brain>/Veille/reglages-veille.md`, et montre-les en 6 lignes max. Supprime le JSON temporaire (c'est toi qui l'as créé).

Fichiers créés dans le Brain :
```
00-Moi/profil-veille.md      toutes tes réponses
Veille/reglages-veille.md    ce que la veille lit chaque jour
Veille/concurrents.md        10 à 20 comptes, lien TikTok + lien Instagram
Veille/carnet-veille.md      tes règles apprises (boucle de retours)
Veille/_medianes.json        médiane des vues de chaque compte
Veille/rapports/             1 rapport par jour (.md + .xlsx + .html)
Veille/retours/              tes retours envoyés à Brennan
log.md                       1 ligne par action
```

## Étape 3 : concurrents
- « Trouve-les pour moi » : lance tout de suite la partie « Trouver des concurrents » du skill `veille-quotidienne` (10 comptes, lecture seule), puis propose-les à l'élève en multiSelect (4 par écran). Seuls ceux qu'il coche vont dans `concurrents.md`, avec 1 lien TikTok et 1 lien Instagram chacun.

## Étape 4 : la tâche planifiée (prête à activer)
Demande : « Je lance ta veille tous les jours à <heure> ? » · Oui (Recommandé) · Pas maintenant.
- Oui, et l'outil `create_scheduled_task` existe (app Claude, onglet Code) : crée-la avec
  - taskId `veille-quotidienne`, cronExpression `0 <heure> * * *` (heure locale), titre « Ma veille du jour »,
  - prompt : « Lance le skill veille-quotidienne : veille du jour selon mes réglages (Brain indiqué dans ~/.claude/veille-system.json). Lecture seule dans mon Chrome, rythme humain, jamais de like, d'abonnement, de commentaire ni de DM. Enregistre le rapport dans mon Brain et donne-moi le lien du rapport. »
  Dis-lui en 1 ligne : la tâche tourne quand l'app Claude est ouverte et l'ordinateur allumé ; sinon elle part au prochain lancement.
- Sinon : donne-lui la partie « La veille automatique tous les jours » du README.

## Étape 5 : fin
- Dis en 3 lignes ce qui est prêt, où (chemin du Brain), et la phrase pour lancer : « fais ma veille du jour ».
- Propose de lancer la première veille tout de suite (Recommandé).
- Rappelle : « Si un truc ne va pas, dis-le-moi simplement (ex. "je ne veux plus de vidéos de luxe") : je corrige tout de suite et je t'aide à l'envoyer à Brennan. »
