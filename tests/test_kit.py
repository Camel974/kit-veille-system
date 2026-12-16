#!/usr/bin/env python3
"""Test du kit sur un faux élève : questionnaire → Brain → retour → rapport.

Lancer depuis le dossier du kit :  python tests/test_kit.py
Tout se passe dans un dossier temporaire, supprimé à la fin. Rien n'est écrit chez toi.
"""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
PY = sys.executable
ok = True


def lance(*args) -> str:
    r = subprocess.run([PY, *map(str, args)], capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        raise SystemExit(f"ÉCHEC {args[0]}\n{r.stdout}\n{r.stderr}")
    return r.stdout


def verifie(cond: bool, texte: str) -> None:
    global ok
    print(("OK    " if cond else "ÉCHEC ") + texte)
    ok &= cond


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    brain = Path(tempfile.mkdtemp(prefix="brain-faux-eleve-"))
    try:
        rep = KIT / "tests" / "faux-eleve" / "reponses.json"
        lance(KIT / "skills/veille-installation/scripts/creer_brain.py", "--reponses", rep,
              "--brain", brain, "--date", "2026-12-16", "--sans-config")
        for f in ("00-Moi/profil-veille.md", "Veille/reglages-veille.md", "Veille/concurrents.md",
                  "Veille/carnet-veille.md", "Veille/_medianes.json", "Veille/retours/journal-retours.md", "log.md"):
            verifie((brain / f).exists(), f"fichier créé : {f}")
        reg = (brain / "Veille/reglages-veille.md").read_text(encoding="utf-8")
        verifie("Mode : débutant" in reg and "14 Instagram + 6 TikTok" in reg, "réglages : mode + répartition")
        conc = (brain / "Veille/concurrents.md").read_text(encoding="utf-8")
        verifie(conc.count("](https://www.tiktok.com/@") == 2 and conc.count("](https://www.instagram.com/") == 2,
                "concurrents : 1 lien TikTok + 1 lien Instagram par compte")

        # 2e passage : rien d'effacé
        carnet = brain / "Veille/carnet-veille.md"
        carnet.write_text(carnet.read_text(encoding="utf-8") + "- 16/12/2026 · moi · règle perso → gardée\n", encoding="utf-8")
        lance(KIT / "skills/veille-installation/scripts/creer_brain.py", "--reponses", rep,
              "--brain", brain, "--date", "2026-12-16", "--sans-config")
        verifie("règle perso → gardée" in carnet.read_text(encoding="utf-8"), "2e installation : carnet non écrasé")

        # Retour
        lance(KIT / "skills/veille-retours/scripts/ajouter_retour.py", "--brain", brain,
              "--regle", "vidéos de luxe → jamais de voiture ni de montre de luxe", "--date", "2026-12-16")
        verifie("jamais de voiture" in carnet.read_text(encoding="utf-8"), "retour : règle écrite dans le carnet")
        verifie("à envoyer" in (brain / "Veille/retours/journal-retours.md").read_text(encoding="utf-8"),
                "retour : ligne « à envoyer » pour Brennan")

        # Rapport
        sortie = lance(KIT / "skills/veille-quotidienne/scripts/rapport.py",
                       KIT / "skills/veille-quotidienne/reference/veille-exemple.json", "--brain", brain)
        base = brain / "Veille/rapports/2026-12-16"
        verifie(all(Path(f"{base}.{e}").exists() for e in ("md", "xlsx", "html")), "rapport : .md + .xlsx + .html")
        verifie("3/3 lignes" in sortie, "tableau relu : 3/3 lignes avec 3 liens cliquables")
        try:
            from openpyxl import load_workbook
            ws = load_workbook(f"{base}.xlsx").active
            # Trié par note : ligne 3 = compte sans TikTok (78), ligne 4 = compte sans Instagram (71)
            verifie(ws["E3"].value.startswith('=HYPERLINK("https://www.google.com/search') and
                    ws["F3"].value.startswith('=HYPERLINK("https://www.instagram.com/'),
                    "compte sans TikTok : lien « Chercher » cliquable à la place")
            verifie(ws["E4"].value.startswith('=HYPERLINK("https://www.tiktok.com/') and
                    ws["F4"].value.startswith('=HYPERLINK("https://www.google.com/search'),
                    "compte sans Instagram : lien « Chercher » cliquable à la place")
        except ImportError:
            print("(openpyxl absent : contrôle du .xlsx sauté)")
        rapport = Path(f"{base}.md").read_text(encoding="utf-8")
        verifie("Il en manque 17" in rapport, "rapport : dit combien de vidéos manquent")
        print("\nArbre du Brain du faux élève :")
        for f in sorted(p.relative_to(brain).as_posix() for p in brain.rglob("*") if p.is_file()):
            print("  " + f)
    finally:
        shutil.rmtree(brain, ignore_errors=True)
    print("\nRÉSULTAT :", "tout est bon" if ok else "il y a des échecs")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
