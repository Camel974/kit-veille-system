---
name: veille-retours
description: Boucle de retours du Kit Veille SYSTEM. Dès que l'élève (ou Brennan, via l'élève) corrige, refuse ou valide quelque chose dans sa veille, écrit tout de suite une règle dans le carnet de l'élève (appliquée dès la veille en cours), puis prépare le retour pour Brennan sur le formulaire Tally (l'élève l'envoie lui-même). Use when « retour », « ça ne va pas », « je ne veux plus de... », « arrête de me proposer », « c'est nul », « c'est top », « valide », « Brennan m'a dit de... », « retour de Brennan », « envoie mon retour à Brennan », ou quand veille-quotidienne reçoit une correction.
---

# Retours : corriger tout de suite, puis prévenir Brennan

## 1. Corriger chez l'élève (immédiat)
1. Reformule le retour en **une règle actionnable** : `ce qui n'allait pas → règle`. Exemple : « des vidéos de podcast à 2 → jamais de vidéo à plusieurs ».
2. Source : `moi` (l'élève) ou `Brennan` (si l'élève dit « Brennan m'a dit », « retour de Brennan », ou colle un message de Brennan).
3. Lance (Windows `python`, Mac `python3`) :
   `python ~/.claude/skills/veille-retours/scripts/ajouter_retour.py --regle "<règle>" --source <moi|Brennan>`
   La ligne part dans `<Brain>/Veille/carnet-veille.md`, que la veille lit en premier.
4. Une règle qui contredit une ancienne : barre l'ancienne (`~~ancienne~~ (remplacée le JJ/MM/AAAA)`), ne la supprime pas.
5. Si la veille du jour est en cours ou déjà livrée : **applique la règle tout de suite** (retire ou remplace les vidéos touchées, relance `rapport.py`), et dis-le en 1 ligne.
6. Un réglage (volume, heure, réseaux, cible) plutôt qu'une règle : passe par `veille-installation` (« change mes réglages de veille »).

## 2. Prévenir Brennan (c'est l'élève qui envoie)
Seulement pour les retours de l'élève (un retour de Brennan vient déjà de lui).
1. Montre à l'élève, prêt à copier :
   - ce qui concerne (installation, questionnaire, veille du jour, rapport, tâche planifiée, autre),
   - son retour en 1 à 3 phrases,
   - la règle notée dans son carnet.
2. Donne le lien du formulaire : **https://tally.so/r/bZkx2e** (2 minutes). Ouvre-le dans son navigateur s'il dit oui.
3. Tu ne remplis pas et n'envoies pas le formulaire à sa place. Ne mets aucune donnée perso dans l'adresse du lien.
4. Quand il dit « envoyé » : remplace « à envoyer » par « envoyé » sur la ligne du jour dans `<Brain>/Veille/retours/journal-retours.md`.

## 3. Les retours de Brennan pour tout le monde
Brennan met les règles communes dans `regles-brennan.md` (skill `veille-quotidienne`) à chaque nouvelle version du kit. Pour les recevoir : télécharger la nouvelle version et relancer l'installateur (voir README, « Mettre à jour »). Ton carnet n'est jamais touché par une mise à jour.
