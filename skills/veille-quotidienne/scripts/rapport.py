#!/usr/bin/env python3
"""Kit Veille SYSTEM : transforme la veille du jour (veille.json) en 3 fichiers dans le Brain.

Usage :
  python rapport.py veille.json [--brain CHEMIN]

Sorties (dossier <Brain>/Veille/rapports/) :
  AAAA-MM-JJ.md    rapport lisible dans Obsidian (liens cliquables)
  AAAA-MM-JJ.xlsx  tableau (Excel ou Google Sheets) : colonnes TikTok et Instagram cliquables
  AAAA-MM-JJ.html  page à ouvrir dans le navigateur (cartes, liens cliquables)
Puis relit le .xlsx et vérifie que chaque ligne a bien ses 2 liens cliquables.

Format de veille.json : voir ../reference/veille-exemple.json.
"""
import argparse
import datetime as dt
import html
import json
import sys
from pathlib import Path
from urllib.parse import quote_plus

CONFIG = Path.home() / ".claude" / "veille-system.json"
VOLCAN = {"fond": "#1A110D", "carte": "#2A1A13", "ligne": "#4A2E22", "lave": "#FF6B1A",
          "braise": "#FFB27A", "texte": "#FBF4EE", "doux": "#C9B3A3"}


def brain_par_defaut() -> Path:
    if CONFIG.exists():
        b = json.loads(CONFIG.read_text(encoding="utf-8")).get("brain")
        if b:
            return Path(b)
    return Path.home() / "Documents" / "Brain"


def profil_tiktok(v: dict) -> tuple:
    """(url, texte) : le profil TikTok, sinon une recherche Google du pseudo sur TikTok."""
    if v.get("tiktok"):
        return v["tiktok"], "Ouvrir"
    q = quote_plus(f"site:tiktok.com {v['compte'].lstrip('@')}")
    return f"https://www.google.com/search?q={q}", "Chercher"


def profil_instagram(v: dict) -> tuple:
    if v.get("instagram"):
        return v["instagram"], "Ouvrir"
    q = quote_plus(f"site:instagram.com {v['compte'].lstrip('@')}")
    return f"https://www.google.com/search?q={q}", "Chercher"


def nombre(x) -> str:
    if x in (None, ""):
        return "non vérifié"
    if isinstance(x, (int, float)):
        return f"{int(x):,}".replace(",", " ")
    return str(x)


def ratio(v: dict) -> str:
    try:
        return f"{v['vues'] / v['mediane']:.1f}x"
    except (KeyError, TypeError, ZeroDivisionError):
        return "non vérifié"


def engagement(v: dict) -> str:
    try:
        return f"{100 * v['likes'] / v['vues']:.1f} %"
    except (KeyError, TypeError, ZeroDivisionError):
        return "non vérifié"


def md(data: dict, retenues: list) -> str:
    d = data
    out = [f"# Veille du {dt.date.fromisoformat(d['date']).strftime('%d/%m/%Y')}", ""]
    out.append(f"Mode : {d.get('mode', 'débutant')} · relevé à {d.get('heure', '?')} · "
               f"{d.get('comptes_lus', '?')} comptes lus · {len(retenues)} vidéos retenues "
               f"(objectif {d.get('objectif', 20)})")
    if len(retenues) < d.get("objectif", 20):
        out.append(f"\n**Il en manque {d.get('objectif', 20) - len(retenues)}** : la barre n'a pas été baissée. "
                   f"{d.get('pourquoi_manque', '')}".rstrip())
    out += ["", "## Résumé en 3 lignes"] + [f"- {l}" for l in d.get("resume", [])]
    out += ["", "## Les 3 formats à refaire"]
    for i, f in enumerate(d.get("formats_a_refaire", []), 1):
        out.append(f"### {i}. {f['titre']}")
        out.append(f"- Hook : « {f['hook']} »")
        for nom, t in zip(("Début", "Milieu", "Fin"), f.get("temps", [])):
            out.append(f"- {nom} : {t}")
        out.append(f"- CTA : {f.get('cta', '')}")
        if f.get("etage"):
            out.append(f"- Étage : {f['etage']}")
        out.append(f"- Tournage : {f.get('duree', '?')}")
        out.append(f"- Vidéo d'origine : [voir]({f['lien']})" if f.get("lien") else "")
    out += ["", "## Toutes les vidéos du jour (triées par note)", "",
            "| # | Réseau | Compte | Vidéo | TikTok | Instagram | Format | Vues | Médiane | Ratio | Likes/vues | Note | Idée pour moi |",
            "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for i, v in enumerate(retenues, 1):
        tt, ttx = profil_tiktok(v)
        ig, igx = profil_instagram(v)
        out.append(f"| {i} | {v['reseau']} | {v['compte']} | [voir]({v['lien_video']}) | [{ttx}]({tt}) | "
                   f"[{igx}]({ig}) | {v.get('format', '')} | {nombre(v.get('vues'))} | {nombre(v.get('mediane'))} | "
                   f"{ratio(v)} | {engagement(v)} | {v.get('note', '?')} | {v.get('idee', '')} |")
    if d.get("ecartees"):
        out += ["", "## Écartées"] + [f"- [{e['lien']}]({e['lien']}) : {e['raison']}" for e in d["ecartees"]]
    if d.get("a_rescanner"):
        out += ["", "## À re-scanner demain"] + [f"- {x}" for x in d["a_rescanner"]]
    if d.get("comptes_a_ajouter"):
        out += ["", "## Comptes à ajouter (à toi de dire oui ou non)"]
        for c in d["comptes_a_ajouter"]:
            tt, _ = profil_tiktok(c)
            ig, _ = profil_instagram(c)
            out.append(f"- {c['compte']} : [TikTok]({tt}) · [Instagram]({ig}) · {c.get('pourquoi', '')}")
    out += ["", "Chiffres relevés à la main sur les pages publiques, à l'heure indiquée. "
            "« non vérifié » = pas lu, jamais deviné.", ""]
    return "\n".join(x for x in out if x is not None)


def xlsx(data: dict, retenues: list, chemin: Path) -> int:
    try:
        from openpyxl import Workbook
        from openpyxl.styles import Font, PatternFill
    except ImportError:
        print("openpyxl absent : pas de .xlsx (installe-le : pip install openpyxl). Le .md et le .html sont faits.")
        return 0
    wb = Workbook()
    ws = wb.active
    ws.title = "Veille"
    tetes = ["#", "Réseau", "Compte", "Vidéo", "TikTok (clic)", "Instagram (clic)", "Format", "Vues",
             "Médiane", "Ratio", "Likes/vues", "Note /100", "Idée pour moi", "Relevé"]
    ws.append(tetes)
    for c in ws[1]:
        c.font = Font(bold=True, color="FBF4EE")
        c.fill = PatternFill("solid", fgColor="1A110D")
    for i, v in enumerate(retenues, 1):
        tt, ttx = profil_tiktok(v)
        ig, igx = profil_instagram(v)
        # Dans le FICHIER .xlsx la formule s'écrit toujours avec une virgule (format interne).
        # Excel ou Google Sheets l'affichent ensuite avec un point-virgule en français.
        ws.append([i, v["reseau"], v["compte"], f'=HYPERLINK("{v["lien_video"]}","Voir")',
                   f'=HYPERLINK("{tt}","{ttx}")', f'=HYPERLINK("{ig}","{igx}")', v.get("format", ""),
                   v.get("vues"), v.get("mediane"), ratio(v), engagement(v), v.get("note"), v.get("idee", ""),
                   v.get("releve", data.get("heure", ""))])
    for col, w in zip("ABCDEFGHIJKLMN", (4, 10, 22, 8, 12, 14, 24, 11, 11, 8, 10, 9, 50, 10)):
        ws.column_dimensions[col].width = w
    wb.save(chemin)
    return len(retenues)


def verifier_xlsx(chemin: Path, attendu: int) -> bool:
    """Relit les cellules : chaque ligne doit avoir 3 formules HYPERLINK (vidéo, TikTok, Instagram)."""
    try:
        from openpyxl import load_workbook
    except ImportError:
        return True
    ws = load_workbook(chemin).active
    ok = 0
    for row in ws.iter_rows(min_row=2):
        liens = [c.value for c in row[3:6]]
        if all(isinstance(x, str) and x.startswith('=HYPERLINK("http') for x in liens):
            ok += 1
    print(f"Contrôle tableau : {ok}/{attendu} lignes avec lien vidéo + TikTok + Instagram cliquables")
    return ok == attendu


def page_html(data: dict, retenues: list) -> str:
    c = VOLCAN
    cartes = []
    for i, v in enumerate(retenues, 1):
        tt, ttx = profil_tiktok(v)
        ig, igx = profil_instagram(v)
        e = html.escape
        cartes.append(f"""<article><div class=n>{i}</div><div class=t>{e(v['compte'])} · {e(v['reseau'])}</div>
<div class=f>{e(v.get('format', ''))}</div>
<div class=s>{nombre(v.get('vues'))} vues · {ratio(v)} sa médiane · {engagement(v)} · note {e(str(v.get('note', '?')))}</div>
<p>{e(v.get('idee', ''))}</p>
<div class=l><a href="{e(v['lien_video'])}" target=_blank>Voir la vidéo</a><a href="{e(tt)}" target=_blank>TikTok · {ttx}</a><a href="{e(ig)}" target=_blank>Instagram · {igx}</a></div></article>""")
    return f"""<!DOCTYPE html><html lang=fr><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1">
<title>Veille du {data['date']}</title>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;800&display=swap" rel=stylesheet>
<style>body{{margin:0;background:{c['fond']};color:{c['texte']};font-family:Poppins,system-ui,sans-serif;padding:32px}}
h1{{font-weight:800;margin:0 0 6px}}h1 span{{color:{c['lave']}}}.sub{{color:{c['doux']};margin-bottom:24px}}
main{{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:16px}}
article{{background:{c['carte']};border:1px solid {c['ligne']};border-radius:16px;padding:18px;position:relative}}
.n{{position:absolute;top:14px;right:16px;color:{c['lave']};font-weight:800;font-size:22px}}.t{{font-weight:600}}
.f{{color:{c['braise']};margin:4px 0}}.s{{color:{c['doux']};font-size:13px}}p{{font-size:14px}}
.l a{{display:inline-block;margin:4px 6px 0 0;padding:6px 10px;border-radius:10px;background:{c['lave']};color:{c['fond']};text-decoration:none;font-weight:600;font-size:13px}}
footer{{margin-top:28px;color:{c['doux']};font-size:12px}}</style></head><body>
<h1>Veille du <span>{dt.date.fromisoformat(data['date']).strftime('%d/%m/%Y')}</span></h1>
<div class=sub>{len(retenues)} vidéos · mode {html.escape(data.get('mode', 'débutant'))} · triées par note</div>
<main>{''.join(cartes)}</main><footer>Kit Veille SYSTEM · par Brennan SONNET</footer></body></html>"""


def main() -> int:
    # Console Windows en cp1252 : sans ça, un accent ou une flèche fait planter le script.
    for flux in (sys.stdout, sys.stderr):
        if hasattr(flux, "reconfigure"):
            flux.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser()
    ap.add_argument("veille")
    ap.add_argument("--brain", default=None)
    a = ap.parse_args()
    data = json.loads(Path(a.veille).read_text(encoding="utf-8"))
    brain = Path(a.brain) if a.brain else brain_par_defaut()
    dossier = brain / "Veille" / "rapports"
    dossier.mkdir(parents=True, exist_ok=True)
    retenues = sorted(data.get("videos", []), key=lambda v: (-(v.get("note") or 0), v.get("abonnes") or 0))
    base = dossier / data["date"]
    Path(f"{base}.md").write_text(md(data, retenues), encoding="utf-8")
    Path(f"{base}.html").write_text(page_html(data, retenues), encoding="utf-8")
    n = xlsx(data, retenues, Path(f"{base}.xlsx"))
    ok = verifier_xlsx(Path(f"{base}.xlsx"), n) if n else True
    log = brain / "log.md"
    ligne = (f"- {dt.date.fromisoformat(data['date']).strftime('%d/%m/%Y')} · veille du jour : "
             f"{len(retenues)} vidéos → Veille/rapports/{data['date']}.md\n")
    if ligne not in (log.read_text(encoding="utf-8") if log.exists() else ""):
        with log.open("a", encoding="utf-8") as f:
            f.write(ligne)
    print(f"Rapport : {base}.md\nTableau : {base}.xlsx\nPage    : {base}.html")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
