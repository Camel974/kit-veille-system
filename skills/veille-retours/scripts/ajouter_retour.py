#!/usr/bin/env python3
"""Kit Veille SYSTEM : enregistre un retour dans le carnet de l'élève (effet immédiat)
et dans le journal des retours à envoyer à Brennan.

Usage :
  python ajouter_retour.py --regle "ce qui n'allait pas → règle" [--source moi|Brennan] [--brain CHEMIN]
"""
import argparse
import datetime as dt
import json
import sys
from pathlib import Path

TALLY = "https://tally.so/r/bZkx2e"
CONFIG = Path.home() / ".claude" / "veille-system.json"


def main() -> int:
    # Console Windows en cp1252 : sans ça, un accent ou une flèche fait planter le script.
    for flux in (sys.stdout, sys.stderr):
        if hasattr(flux, "reconfigure"):
            flux.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser()
    ap.add_argument("--regle", required=True)
    ap.add_argument("--source", default="moi")
    ap.add_argument("--brain", default=None)
    ap.add_argument("--date", default=dt.date.today().isoformat())
    a = ap.parse_args()
    if not a.brain and not CONFIG.exists():
        print("Le kit n'est pas encore installé. Écris d'abord à Claude : installe le kit veille")
        return 2
    brain = Path(a.brain) if a.brain else Path(json.loads(CONFIG.read_text(encoding="utf-8"))["brain"])
    date_fr = dt.date.fromisoformat(a.date).strftime("%d/%m/%Y")
    texte = " ".join(a.regle.split()).replace("|", "/")
    ligne = f"- {date_fr} · {a.source} · {texte}"

    carnet = brain / "Veille" / "carnet-veille.md"
    if not carnet.exists():
        print(f"Carnet introuvable : {carnet}. Lance d'abord le questionnaire (veille-installation).")
        return 2
    contenu = carnet.read_text(encoding="utf-8")
    if ligne in contenu:
        print("Déjà noté dans le carnet (rien ajouté).")
    else:
        with carnet.open("a", encoding="utf-8") as f:
            f.write(ligne + "\n")
        print(f"Carnet : {ligne}")

    journal = brain / "Veille" / "retours" / "journal-retours.md"
    journal.parent.mkdir(parents=True, exist_ok=True)
    if not journal.exists():
        journal.write_text("# Retours envoyés à Brennan\n\n| Date | Retour | Envoyé sur Tally |\n|---|---|---|\n",
                           encoding="utf-8")
    if a.source.lower() != "brennan":
        with journal.open("a", encoding="utf-8") as f:
            f.write(f"| {date_fr} | {texte} | à envoyer |\n")
        print(f"À envoyer à Brennan : {TALLY}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
