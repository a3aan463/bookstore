# Maakt de GitHub-labels aan (Windows PowerShell). Vereist de GitHub CLI (gh) en 'gh auth login'.
# Gebruik: .\scripts\create-labels.ps1
$ErrorActionPreference = "Stop"
gh label create documentation --color 0075ca --description "BRD, rules, stories, ontwerp" --force
gh label create backend       --color 5319e7 --description "Spring Boot" --force
gh label create frontend      --color e99695 --description "Angular" --force
gh label create testing       --color 0e8a16 --description "Testautomatisering en defects" --force
gh label create ai            --color fbca04 --description "AI-service en agents" --force
