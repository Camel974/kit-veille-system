# Kit Veille SYSTEM

Par Brennan SONNET. Chaque matin, Claude regarde ce qui cartonne chez tes concurrents sur Instagram et TikTok, et te donne **20 vidéos que tu peux refaire seul**, dont **3 à tourner aujourd'hui**, avec le hook écrit pour toi.

Tout est rangé dans ton **Brain** (ton carnet de notes, lisible dans Obsidian), avec pour chaque compte un **lien TikTok et un lien Instagram cliquables**.

## Ce que fait le kit
| Tu écris dans Claude | Ce qui se passe |
|---|---|
| **installe le kit veille** | 4 écrans de questions à cliquer (5 min) : ta niche, ta cible, ton offre, ton objectif... Claude crée ton Brain et propose la veille automatique chaque jour. |
| **fais ma veille du jour** | Claude lit les comptes dans ton Chrome (lecture seule), garde 20 vidéos qui marchent vraiment, les note sur 100 et écrit le rapport dans ton Brain. |
| **je ne veux plus de...** (n'importe quel retour) | Claude corrige tout de suite pour toi, et te donne le lien pour envoyer ton retour à Brennan. |

Deux modes, choisis au questionnaire :
- **Débutant** (tu pars de zéro) : tout est expliqué, 3 vidéos à tourner aujourd'hui avec le pourquoi et une checklist de tournage.
- **Avancé** (3 000 à 10 000 €/mois) : ratios, étages TOFU / MOFU / BOFU, vidéos renotées à J+3, synthèse du dimanche, lien vers ton offre.

Les mots du kit, en une ligne :
- **Médiane** : les vues « normales » d'un compte (la valeur du milieu de ses 30 dernières vidéos). Une vidéo à 5 fois sa médiane, c'est le format qui a marché, pas l'audience.
- **TOFU / MOFU / BOFU** : attirer du monde / donner confiance / faire acheter. Chaque vidéo sert à l'un des trois.
- **Hook** : la phrase et l'image des 2 premières secondes. **CTA** : ce que tu demandes à la fin (« commente... »).
- **Brain** : ton dossier de notes sur ton ordinateur. **Skill** : une compétence que tu ajoutes à Claude.

## Installer (15 minutes, une seule fois)

### 1. Ce qu'il te faut
- **L'app Claude** avec un abonnement Pro ou Max : https://claude.ai/download (puis l'onglet **Code** dans l'app).
- **Python 3** (le moteur des petits programmes du kit) : https://www.python.org/downloads/
  - Windows : pendant l'installation, coche **« Add python.exe to PATH »** (ça permet de lancer Python depuis n'importe où).
  - Mac : souvent déjà là. Vérifie dans le Terminal : `python3 --version`.
- **Google Chrome** + l'extension **Claude in Chrome** : https://claude.ai/chrome (connecte-toi à Instagram et TikTok dans ce Chrome, toi-même).
- Optionnel : **Obsidian** pour lire ton Brain joliment : https://obsidian.md

### 2. Télécharger le kit
Bouton vert **Code** → **Download ZIP** (ou le zip de la page **Releases**), puis dézippe-le dans `Documents`.

### 3. L'installer
**Le plus simple** : dans l'app Claude, onglet **Code**, choisis le dossier `kit-veille-system` et écris :
> installe le kit veille

**À la main**, si tu préfères :
- **Windows** : clic droit sur le dossier du kit → « Ouvrir dans le terminal », puis :
  ```powershell
  powershell -ExecutionPolicy Bypass -File .\installer.ps1
  ```
- **Mac** : ouvre le Terminal, tape `cd ` (avec un espace), glisse le dossier du kit dans la fenêtre, Entrée, puis :
  ```bash
  bash installer.sh
  ```
L'installateur copie 3 skills dans ton dossier `.claude/skills`, vérifie Python et Chrome, installe openpyxl (l'outil qui fabrique le tableau Excel), et lance le test du faux élève. **Il ne supprime rien.**

### 4. Le questionnaire
Ouvre une **nouvelle** conversation dans Claude (onglet Code) et écris :
> installe le kit veille

Réponds aux questions en cliquant. À la fin, Claude te montre ton Brain et te propose la première veille.

## La veille automatique tous les jours
À la fin du questionnaire, Claude te propose de la programmer (réponds **Oui**). Elle tourne à l'heure choisie, **quand l'app Claude est ouverte et l'ordinateur allumé** ; sinon, elle part au prochain lancement.

Pour la voir, la mettre en pause ou changer l'heure, écris simplement à Claude : « montre mes tâches planifiées » ou « change l'heure de ma veille à 18 h ».

## Où sont tes résultats
Dans ton Brain (par défaut `Documents/Brain`) :
```
00-Moi/profil-veille.md         tes réponses au questionnaire
Veille/reglages-veille.md        ce que la veille lit chaque jour
Veille/concurrents.md            tes 10 à 20 concurrents (lien TikTok + lien Instagram)
Veille/carnet-veille.md          tes règles apprises (tes retours)
Veille/rapports/AAAA-MM-JJ.md    le rapport du jour (Obsidian)
Veille/rapports/AAAA-MM-JJ.xlsx  le tableau (Excel ou Google Sheets, liens cliquables)
Veille/rapports/AAAA-MM-JJ.html  la page à cartes (double-clic pour l'ouvrir)
```
Pour mettre le tableau dans Google Sheets : ouvre Google Drive → **Nouveau** → **Importer un fichier** → choisis le `.xlsx` → ouvre-le avec Google Sheets.

## Tes retours (le kit apprend de toi)
Dis simplement à Claude ce qui ne va pas, par exemple « arrête de me proposer des podcasts ». Il :
1. l'écrit tout de suite dans ton carnet (appliqué dès la veille en cours) ;
2. te prépare le texte et le lien du formulaire pour l'envoyer à Brennan : **https://tally.so/r/bZkx2e** (2 minutes, c'est toi qui envoies).

Quand Brennan te donne une consigne, colle-la à Claude en commençant par « retour de Brennan : ». Les règles que Brennan ajoute pour tout le monde arrivent avec les nouvelles versions du kit.

## Les règles du kit (pour protéger ton compte)
- **Lecture seule** : jamais un like, un abonnement, un commentaire ni un DM fait par Claude.
- **Rythme humain** : peu de pages, des pauses, et **arrêt immédiat** au moindre message « activité suspecte » ou captcha. Claude ne remplit jamais un captcha.
- Claude lit seulement ce que la page affiche, **jamais l'API cachée** d'Instagram ou de TikTok.
- **Rien d'inventé** : un chiffre qui n'a pas été lu est écrit « non vérifié ».
- vidIQ et Apify sont **en option** et payants : Claude annonce toujours le coût avant et attend ton oui.
- Tu ne donnes jamais ton mot de passe à Claude. Tu te connectes toi-même dans ton Chrome.

## Mettre à jour
Télécharge la nouvelle version, dézippe-la, relance l'installateur (étape 3). **Ton Brain n'est jamais touché** : seuls les skills sont mis à jour. Ce qui change est écrit dans [CHANGELOG.md](CHANGELOG.md).

## Vérifier que tout marche
Dans le dossier du kit : `python tests/test_kit.py` (Mac : `python3 tests/test_kit.py`). Il installe un faux élève dans un dossier temporaire, puis l'efface. Tu dois lire « RÉSULTAT : tout est bon ».

## Pour Claude (si on te donne ce dossier ou ce zip)
1. Lance l'installateur (`installer.ps1` sur Windows, `installer.sh` sur Mac) et lis ce qu'il affiche : si Python, Chrome ou openpyxl manquent, donne le lien à la personne en une ligne.
2. Puis le skill `veille-installation` (point d'entrée). Ensuite `veille-quotidienne` chaque jour, `veille-retours` à chaque retour.

## Contenu
- `skills/veille-installation/` : le questionnaire et `creer_brain.py` (écrit le Brain sans jamais rien effacer).
- `skills/veille-quotidienne/` : la veille du jour, `rapport.py` (rapport .md, tableau .xlsx, page .html), `chrome_snippets.md` (lecture des pages), `regles-brennan.md` (règles communes).
- `skills/veille-retours/` : la boucle de retours et `ajouter_retour.py`.
- `tests/` : le test du faux élève.

Licence : [CC BY-NC 4.0](LICENSE) (usage libre, pas de revente). Police des pages : Poppins (SIL Open Font License), chargée depuis Google Fonts.

---
Kit Veille SYSTEM · Brennan SONNET · Instagram @brennansonnet.974
