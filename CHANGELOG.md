# Changelog

Toutes les nouveautés du Kit Veille SYSTEM. Pour mettre à jour : télécharge la nouvelle version et relance l'installateur (ton Brain n'est jamais touché).

## 1.0.1 · 16/12/2026
- Correction : sur Windows (Git Bash), `installer.sh` prenait le faux `python3` du Microsoft Store et annonçait « Python : OK » alors que rien ne marchait. Il garde maintenant le premier Python qui répond vraiment (`python3`, sinon `python`).

## 1.0.0 · 16/12/2026
- Premier kit.
- `veille-installation` : questionnaire en 4 écrans de boutons (niveau, niche, cible, offre, prix, CA, objectif, réseaux, volume, matériel, formats, langues, heure, concurrents, CTA, exclusions), réponses écrites dans ton Brain, tâche planifiée quotidienne proposée.
- `veille-quotidienne` : 20 vidéos par jour (Instagram d'abord, TikTok en complément), lecture seule dans Chrome, médiane des comptes, note /100, 3 formats à tourner, mode débutant et mode avancé.
- Rapport automatique dans le Brain : `.md` (Obsidian), `.xlsx` (liens TikTok et Instagram cliquables, relus après écriture), `.html` (page à cartes).
- `veille-retours` : chaque retour corrige ton carnet tout de suite et part vers Brennan par le formulaire https://tally.so/r/bZkx2e.
- `regles-brennan.md` : les règles communes, mises à jour à chaque version.
- Test du faux élève : `python tests/test_kit.py`.
