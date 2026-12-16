#!/usr/bin/env python3
"""Kit Veille SYSTEM : écrit les réponses du questionnaire dans le Brain de l'élève.

Usage :
  python creer_brain.py --reponses reponses.json [--brain CHEMIN] [--date AAAA-MM-JJ]

- Crée le Brain s'il n'existe pas (dossiers + fichiers Markdown lisibles dans Obsidian).
- Ne supprime jamais rien. Un fichier qui existe déjà n'est pas écrasé : seul le bloc
  entre <!-- veille-system:debut --> et <!-- veille-system:fin --> est remplacé.
- Le carnet (règles apprises) et la liste des concurrents ne sont jamais réécrits
  s'ils existent : on y ajoute seulement ce qui manque.
- Enregistre le chemin du Brain dans ~/.claude/veille-system.json (lu par les autres skills).
"""
import argparse
import datetime as dt
import json
import os
import sys
from pathlib import Path
from urllib.parse import quote_plus

DEBUT = "<!-- veille-system:debut -->"
FIN = "<!-- veille-system:fin -->"
CONFIG = Path.home() / ".claude" / "veille-system.json"

CHAMPS = [
    # (clé, libellé, obligatoire)
    ("prenom", "Prénom", True),
    ("niveau", "Niveau", True),
    ("niche", "Sujet (niche)", True),
    ("modele", "Ce que je vends", False),
    ("cible", "Cible", True),
    ("offre", "Offre", True),
    ("prix", "Prix de l'offre", True),
    ("ca_actuel", "CA actuel par mois", True),
    ("objectif", "Objectif", True),
    ("reseaux", "Réseaux", True),
    ("volume", "Vidéos par jour (veille)", True),
    ("repartition", "Répartition", True),
    ("materiel", "Matériel", True),
    ("formats_ok", "Formats que je peux tourner", True),
    ("langues", "Langue et marchés", True),
    ("heure_veille", "Heure de la veille", True),
    ("concurrents", "Concurrents connus", False),
    ("cta", "Mon appel à l'action (CTA)", False),
    ("exclusions", "À ne jamais me proposer", False),
]


def bloc(texte: str) -> str:
    return f"{DEBUT}\n{texte.strip()}\n{FIN}\n"


def ecrire(chemin: Path, entete: str, contenu: str, journal: list) -> None:
    """Crée le fichier, ou remplace seulement le bloc géré par le kit."""
    chemin.parent.mkdir(parents=True, exist_ok=True)
    if not chemin.exists():
        chemin.write_text(f"{entete.strip()}\n\n{bloc(contenu)}", encoding="utf-8")
        journal.append(f"créé     {chemin}")
        return
    ancien = chemin.read_text(encoding="utf-8")
    if DEBUT in ancien and FIN in ancien:
        avant = ancien.split(DEBUT)[0]
        apres = ancien.split(FIN, 1)[1]
        chemin.write_text(avant + bloc(contenu).rstrip("\n") + apres, encoding="utf-8")
        journal.append(f"mis à jour {chemin} (bloc du kit seulement)")
    else:
        chemin.write_text(ancien.rstrip() + "\n\n" + bloc(contenu), encoding="utf-8")
        journal.append(f"complété {chemin} (ajout en bas, rien d'effacé)")


def creer_si_absent(chemin: Path, contenu: str, journal: list) -> None:
    chemin.parent.mkdir(parents=True, exist_ok=True)
    if chemin.exists():
        journal.append(f"gardé    {chemin} (déjà là, pas touché)")
        return
    chemin.write_text(contenu, encoding="utf-8")
    journal.append(f"créé     {chemin}")


def liste(v) -> str:
    if isinstance(v, list):
        return ", ".join(str(x) for x in v)
    return str(v)


def lien(valeur, reseau: str) -> str:
    """Lien Markdown cliquable vers le profil. Jamais un faux lien :
    URL donnée = gardée telle quelle ; pseudo = profil ; rien = recherche Google « Chercher »."""
    v = str(valeur or "").strip()
    if v.startswith("http"):
        return f"[{reseau}]({v})"
    p = v.lstrip("@").strip("/")
    if p:
        url = f"https://www.tiktok.com/@{p}" if reseau == "TikTok" else f"https://www.instagram.com/{p}/"
        return f"[{reseau}]({url})"
    return ""


def main() -> int:
    # Console Windows en cp1252 : sans ça, un accent ou une flèche fait planter le script.
    for flux in (sys.stdout, sys.stderr):
        if hasattr(flux, "reconfigure"):
            flux.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser()
    ap.add_argument("--reponses", required=True)
    ap.add_argument("--brain", default=None, help="Dossier du Brain (sinon ~/Documents/Brain)")
    ap.add_argument("--date", default=dt.date.today().isoformat())
    ap.add_argument("--sans-config", action="store_true", help="Test : n'écrit pas ~/.claude/veille-system.json")
    a = ap.parse_args()

    r = json.loads(Path(a.reponses).read_text(encoding="utf-8"))
    manquants = [lib for cle, lib, obl in CHAMPS if obl and not str(r.get(cle, "")).strip()]
    if manquants:
        print("Réponses manquantes : " + ", ".join(manquants))
        print("Repose ces questions à l'élève avant de relancer. Rien n'a été écrit.")
        return 2

    brain = Path(a.brain or r.get("brain") or (Path.home() / "Documents" / "Brain")).expanduser()
    date_fr = dt.date.fromisoformat(a.date).strftime("%d/%m/%Y")
    journal: list = []
    deja_installe = (brain / "00-Moi" / "profil-veille.md").exists()
    veille = brain / "Veille"
    for d in (brain / "00-Moi", veille / "rapports", veille / "retours"):
        d.mkdir(parents=True, exist_ok=True)

    # 1. Profil (toutes les réponses, lisibles)
    lignes = [f"- **{lib}** : {liste(r[cle])}" for cle, lib, _ in CHAMPS if str(r.get(cle, "")).strip()]
    ecrire(brain / "00-Moi" / "profil-veille.md",
           "# Mon profil (Kit Veille SYSTEM)\n\nRéponses du questionnaire d'installation. "
           "Relance « refais mon questionnaire de veille » pour les changer.",
           f"Mis à jour : {date_fr}\n\n" + "\n".join(lignes), journal)

    # 2. Réglages de la veille (lus à chaque veille)
    avance = str(r["niveau"]).lower().startswith("avanc")
    rep = r.get("repartition", "14 Instagram + 6 TikTok")
    reglages = f"""Mis à jour : {date_fr}

## Réglages
- Mode : {"avancé" if avance else "débutant"}
- Vidéos par veille : {r["volume"]}
- Répartition : {rep} (Instagram d'abord, TikTok en complément)
- Fréquence : 1 fois par jour, vers {r["heure_veille"]}
- Langue et marchés : {liste(r["langues"])}
- Niche (sujet) : {r["niche"]}{(" · " + r["modele"]) if r.get("modele") else ""}
- Cible : {r["cible"]}
- Offre : {r["offre"]} ({r["prix"]})
- CTA unique : {r.get("cta") or "Commente un mot-clé (ex. ONE) pour recevoir ma ressource"}
- Formats que je peux tourner : {liste(r["formats_ok"])}
- Matériel : {liste(r["materiel"])}

## Filtres veille (en plus des règles du kit)
- {liste(r.get("exclusions") or "rien de plus pour l'instant")}

## Dossiers
- Rapports : Veille/rapports/AAAA-MM-JJ.md (+ .xlsx et .html du même nom)
- Concurrents : Veille/concurrents.md
- Carnet (règles apprises) : Veille/carnet-veille.md
- Retours envoyés à Brennan : Veille/retours/journal-retours.md
"""
    ecrire(veille / "reglages-veille.md", "# Réglages de ma veille", reglages, journal)

    # 3. Concurrents (jamais réécrit s'il existe)
    lignes_c = []
    for c in r.get("concurrents") or []:
        if isinstance(c, str):
            c = {"pseudo": c}
        p = str(c["pseudo"]).strip().lstrip("@")
        tt = lien(c["tiktok"] if "tiktok" in c else p, "TikTok") or f"[Chercher](https://www.google.com/search?q={quote_plus('site:tiktok.com ' + p)})"
        ig = lien(c["instagram"] if "instagram" in c else p, "Instagram") or f"[Chercher](https://www.google.com/search?q={quote_plus('site:instagram.com ' + p)})"
        lignes_c.append(f"| {c.get('reseau', 'Instagram')} | @{p} | {tt} | {ig} | {c.get('type', 'niche')} | actif |")
    fichier_c = veille / "concurrents.md"
    if fichier_c.exists():
        # Questionnaire refait : on ajoute seulement les pseudos absents, on n'efface rien.
        existant = fichier_c.read_text(encoding="utf-8")
        nouveaux = [l for l in lignes_c if l.split("|")[2].strip() + " |" not in existant]
        if nouveaux:
            with fichier_c.open("a", encoding="utf-8") as f:
                f.write("\n".join(nouveaux) + "\n")
            journal.append(f"complété {fichier_c} (+{len(nouveaux)} concurrents)")
    if not lignes_c:
        lignes_c.append("| À REMPLIR | | | | | |")
    creer_si_absent(veille / "concurrents.md", f"""# Mes concurrents (10 à 20)

Colonnes : réseau principal · pseudo · lien TikTok · lien Instagram · type (`niche` = même sujet que moi ;
`formats` = autre sujet, on copie seulement le format) · statut (`actif`, `pause`, `interdit`).
Claude propose des comptes à ajouter en bas de chaque rapport. Il ne les ajoute jamais seul.

| Réseau | Pseudo | TikTok | Instagram | Type | Statut |
|---|---|---|---|---|---|
""" + "\n".join(lignes_c) + "\n", journal)

    # 4. Carnet (boucle de retours)
    creer_si_absent(veille / "carnet-veille.md", f"""# Carnet de ma veille

Lu AVANT chaque veille. Une règle ici passe avant tout le reste.
Format : `JJ/MM/AAAA · d'où ça vient (moi | Brennan) · ce qui n'allait pas → règle`.

## Règles apprises
- {date_fr} · installation · carnet créé → chaque retour s'écrit ici tout de suite.
""", journal)

    creer_si_absent(veille / "_medianes.json", "{}\n", journal)
    creer_si_absent(veille / "retours" / "journal-retours.md",
                    "# Retours envoyés à Brennan\n\n| Date | Retour | Envoyé sur Tally |\n|---|---|---|\n", journal)

    # 5. Journal du Brain
    log = brain / "log.md"
    if not log.exists():
        log.write_text("# Journal\n\n", encoding="utf-8")
    with log.open("a", encoding="utf-8") as f:
        quoi = "réglages de veille mis à jour" if deja_installe else "Kit Veille SYSTEM installé"
        f.write(f"- {date_fr} · {quoi} (questionnaire, mode "
                f"{'avancé' if avance else 'débutant'}, {r['volume']} vidéos/jour)\n")
    journal.append(f"ligne    {log}")

    if not a.sans_config:
        CONFIG.parent.mkdir(parents=True, exist_ok=True)
        conf = json.loads(CONFIG.read_text(encoding="utf-8")) if CONFIG.exists() else {}
        conf.update({"brain": str(brain), "installe_le": a.date})
        CONFIG.write_text(json.dumps(conf, ensure_ascii=False, indent=2), encoding="utf-8")
        journal.append(f"config   {CONFIG}")

    print("\n".join(journal))
    print(f"OK : Brain prêt dans {brain}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
