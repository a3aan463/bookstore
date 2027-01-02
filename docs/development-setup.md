# Ontwikkelhandleiding

## 1. Vereisten

| Hulpmiddel | Versie | Opmerking |
|---|---|---|
| Git | recent | Windows: Git for Windows |
| Docker Desktop | recent | Windows: met WSL 2-backend |
| Java (JDK) | 21 | Temurin of vergelijkbaar |
| Maven | 3.9+ | of de Maven-wrapper in `backend/` |
| Node.js | 20 LTS | voor Angular |
| Python | 3.11 | voor de AI-service en `scripts/check_traceability.py` |
| GitHub CLI (`gh`) | recent | alleen voor het aanmaken van labels |

Aanbevolen IDE's: IntelliJ IDEA voor `backend/` en `tests/`, VS Code voor `frontend/`, `ai-agents/` en documentatie (zie `.vscode/extensions.json`).

## 2. Eerste keer instellen

1. Kloon de repo en kopieer de omgevingsvariabelen:
   ```
   git clone https://github.com/<jouw-gebruikersnaam>/bookstore.git
   cd bookstore
   cp .env.example .env        # Windows PowerShell: Copy-Item .env.example .env
   ```
2. Pas in `.env` het wachtwoord en het JWT-geheim aan. `.env` staat in `.gitignore`.
3. Start de infrastructuur: `docker compose up -d`.
4. Controleer: PostgreSQL draait en http://localhost:8025 toont MailHog.

## 3. Poorten en services

| Service | Poort | Profiel |
|---|---|---|
| PostgreSQL 16 | 5432 | altijd |
| MailHog (SMTP) | 1025 | altijd |
| MailHog (web-UI en API) | 8025 | altijd |
| Backend (Spring Boot) | 8080 | `app` |
| Swagger UI | 8080/swagger-ui.html | `app` |
| Frontend (Angular) | 4200 | `app` |
| AI-service (FastAPI) | 8001 | `app` |

Alles starten: `docker compose --profile app up -d --build`. Stoppen: `docker compose down` (data behouden) of `docker compose down -v` (database wissen).

## 4. Branch-strategie

- `main`: stabiele, werkende versie. Alleen via pull request vanaf `develop`.
- `develop`: integratiebranch. Alleen via pull request vanaf een feature-branch.
- `feature/<omschrijving>`: een branch per user story of taak, bijvoorbeeld `feature/US-001-registreren`.

Commitberichten in de gebruiksvorm `US-001: korte omschrijving` of `docs: ...`, `ci: ...`, `test: ...`.

Branch protection (instellen in GitHub, Settings, Branches) voor `main` en `develop`:
- Pull request verplicht.
- Statuscontrole `docs` moet slagen (later aangevuld met `backend`, `frontend`, `api-tests`, `e2e-tests`).

## 5. CI/CD (GitHub Actions)

Bestand: `.github/workflows/ci.yml`. Trigger: push en pull request op `develop` en `main`.

| Job | Wat | Draait wanneer |
|---|---|---|
| `detect` | Bepaalt welke onderdelen al bestaan | altijd |
| `docs` | OpenAPI valideren, Compose valideren, traceability controleren | altijd |
| `backend` | Maven build, unit- en integratietests, JaCoCo | als `backend/pom.xml` bestaat |
| `frontend` | Lint, build, unit-tests | als `frontend/package.json` bestaat |
| `api-tests` | REST Assured + Cucumber tegen de Compose-stack | als `tests/api/pom.xml` bestaat |
| `e2e-tests` | Playwright + Cucumber | als `tests/e2e/pom.xml` bestaat |
| `allure-report` | Rapport genereren en naar GitHub Pages publiceren | bij push, na de testjobs |
| `docker-images` | Images bouwen en naar ghcr.io pushen | alleen `main` |

Eenmalig in GitHub instellen:
- **Settings, Pages, Source: GitHub Actions** (voor het Allure-rapport).
- **Settings, Actions, General, Workflow permissions**: Read and write permissions (voor het pushen van images).

## 6. Handige commando's

```
python scripts/check_traceability.py      # traceability controleren (ook lokaal)
./scripts/create-labels.sh                # GitHub-labels aanmaken (Windows: .\scripts\create-labels.ps1)
docker compose logs -f bookstore-backend  # logs volgen
docker compose --profile app config -q    # Compose-bestand valideren
```

## 7. Regeleinden op Windows

`.gitattributes` forceert LF in de repo. Zet voor de zekerheid `git config core.autocrlf false`, zodat Git geen onverwachte regeleindewijzigingen toont.
