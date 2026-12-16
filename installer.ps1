# Installe le Kit Veille SYSTEM (Windows). Lancer depuis le dossier du kit :
#   powershell -ExecutionPolicy Bypass -File .\installer.ps1
# Ne supprime rien. Les 3 skills du kit sont ajoutés ou mis à jour. Ton Brain n'est jamais touché.
$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$kit = Split-Path -Parent $MyInvocation.MyCommand.Path
$dest = Join-Path $HOME '.claude\skills'
New-Item -ItemType Directory -Force -Path $dest | Out-Null

foreach ($d in Get-ChildItem (Join-Path $kit 'skills') -Directory) {
  $cible = Join-Path $dest $d.Name
  if (Test-Path $cible) {
    Copy-Item -Path (Join-Path $d.FullName '*') -Destination $cible -Recurse -Force
    Write-Host "à jour  $($d.Name)"
  } else {
    Copy-Item -Path $d.FullName -Destination $cible -Recurse
    Write-Host "ajouté  $($d.Name)"
  }
}

# À partir d'ici, une erreur de python ne doit jamais arrêter l'installateur (PowerShell 5.1).
$ErrorActionPreference = 'Continue'
$py = $null
foreach ($essai in @('python', 'py')) {
  if (Get-Command $essai -ErrorAction SilentlyContinue) {
    $v = cmd /c "$essai --version 2>&1"
    if ("$v" -match 'Python 3') { $py = $essai; break }
  }
}
if (-not $py) {
  Write-Host "`n[À FAIRE] Installe Python 3 : https://www.python.org/downloads/ (coche « Add python.exe to PATH », la case qui permet de lancer Python partout), puis relance ce script." -ForegroundColor Yellow
} else {
  Write-Host "Python : OK ($py)"
  cmd /c "$py -c ""import openpyxl"" 2>nul"
  if ($LASTEXITCODE -ne 0) {
    Write-Host "Installation d'openpyxl (pour le tableau Excel / Sheets)..."
    cmd /c "$py -m pip install --user --quiet openpyxl"
  }
  cmd /c "$py -c ""import openpyxl"" 2>nul"
  if ($LASTEXITCODE -eq 0) { Write-Host "openpyxl : OK" } else { Write-Host "[À FAIRE] Tape : $py -m pip install openpyxl" -ForegroundColor Yellow }
  Write-Host "`nTest du faux élève :"
  & $py (Join-Path $kit 'tests\test_kit.py') 2>&1 | Select-Object -Last 1
}

$chrome = @("$env:ProgramFiles\Google\Chrome\Application\chrome.exe", "${env:ProgramFiles(x86)}\Google\Chrome\Application\chrome.exe", "$env:LocalAppData\Google\Chrome\Application\chrome.exe") | Where-Object { Test-Path $_ }
if (-not $chrome) { Write-Host "[À FAIRE] Installe Google Chrome : https://www.google.com/chrome/" -ForegroundColor Yellow } else { Write-Host "Chrome : OK" }
Write-Host "[À FAIRE si pas déjà fait] Ajoute Claude in Chrome : https://claude.ai/chrome"

Write-Host "`nKit Veille SYSTEM installé." -ForegroundColor Green
Write-Host "Ouvre une NOUVELLE conversation dans l'app Claude (onglet Code) et écris : installe le kit veille" -ForegroundColor Green
