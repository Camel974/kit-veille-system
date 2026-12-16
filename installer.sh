#!/bin/bash
# Installe le Kit Veille SYSTEM (Mac / Linux). Lancer depuis le dossier du kit :  bash installer.sh
# Ne supprime rien. Les 3 skills du kit sont ajoutés ou mis à jour. Ton Brain n'est jamais touché.
set -e
KIT="$(cd "$(dirname "$0")" && pwd)"
DEST="$HOME/.claude/skills"
mkdir -p "$DEST"

for d in "$KIT"/skills/*/; do
  n="$(basename "$d")"
  if [ -d "$DEST/$n" ]; then cp -R "$d". "$DEST/$n/"; echo "à jour  $n"; else cp -R "$d" "$DEST/$n"; echo "ajouté  $n"; fi
done

PY=""
# On garde le premier Python qui répond vraiment (sur Windows, « python3 » est souvent un faux raccourci du Microsoft Store).
for essai in python3 python; do
  if "$essai" --version 2>&1 | grep -q "Python 3"; then PY="$essai"; break; fi
done
if [ -z "$PY" ]; then
  echo; echo "[À FAIRE] Installe Python 3 : https://www.python.org/downloads/ puis relance ce script."
else
  echo "Python : OK"
  if ! "$PY" -c "import openpyxl" 2>/dev/null; then
    echo "Installation d'openpyxl (pour le tableau Excel / Sheets)..."
    "$PY" -m pip install --user --quiet openpyxl 2>/dev/null || "$PY" -m pip install --user --quiet --break-system-packages openpyxl || true
  fi
  if "$PY" -c "import openpyxl" 2>/dev/null; then echo "openpyxl : OK"; else echo "[À FAIRE] Tape : $PY -m pip install openpyxl"; fi
  echo; echo "Test du faux élève :"
  "$PY" "$KIT/tests/test_kit.py" | tail -1 || true
fi
if [ -d "/Applications/Google Chrome.app" ] || command -v google-chrome >/dev/null 2>&1; then echo "Chrome : OK"; else
  echo "[À FAIRE] Installe Google Chrome : https://www.google.com/chrome/"; fi
echo "[À FAIRE si pas déjà fait] Ajoute Claude in Chrome : https://claude.ai/chrome"

echo; echo "Kit Veille SYSTEM installé."
echo "Ouvre une NOUVELLE conversation dans l'app Claude (onglet Code) et écris : installe le kit veille"
