# BookStore – Showcase project

Online boekwinkel als showcase voor moderne testautomatisering (Playwright, Cucumber, REST Assured) en AI-gedreven testen. Het project is volledig gedocumenteerd vóór er code is geschreven; elke test is traceerbaar naar een user story en een business rule.

Auteur: Ad Antonisse – Senior Test Automation Engineer & AI

## Status

| Fase | Onderdeel | Status |
|---|---|---|
| 1 | Documentatie | Klaar (concept) |
| 2 | Repository, Docker Compose, CI/CD | In uitvoering |
| 3 | Backend (Spring Boot) | Gepland |
| 4 | Frontend (Angular) | Gepland |
| 5 | Testautomatisering | Gepland |
| 6 | AI-agents | Gepland |

## Documentatie

| Document | Locatie |
|---|---|
| Business Requirements (BRD) | `docs/business/BRD.md` |
| Business rules | `docs/business/business-rules.md` |
| Epic en user stories | `docs/business/user-stories.md` |
| Functioneel ontwerp | `docs/functional/FOD.md` |
| Technisch ontwerp | `docs/technical/TOD.md` |
| API-contract (OpenAPI 3.0) | `docs/technical/openapi.yaml` |
| Teststrategie | `docs/test-strategy/test-strategy.md` |
| Traceability matrix | `docs/test-strategy/traceability.xlsx` |
| Ontwikkelhandleiding | `docs/development-setup.md` |

## Structuur

```
bookstore/
├── docs/             documentatie
├── backend/          Spring Boot (Fase 3)
├── frontend/         Angular (Fase 4)
├── ai-agents/        Python, FastAPI, LangGraph (Fase 6)
├── tests/            e2e (Playwright + Cucumber) en api (REST Assured + Cucumber)
├── scripts/          hulpscripts (traceability-controle, labels)
├── .github/          CI-pipeline en templates
└── docker-compose.yml
```

## Snel starten

```
cp .env.example .env
docker compose up -d
```

Dit start PostgreSQL (poort 5432) en MailHog (web-UI op http://localhost:8025). Zodra backend, frontend en AI-service bestaan: `docker compose --profile app up -d --build`.

Zie `docs/development-setup.md` voor vereisten, poorten, branch-strategie en CI.

## Tech stack

Angular 17+ en Angular Material · Java 21 en Spring Boot 3 · PostgreSQL 16 en Flyway · OpenAPI · Spring Security met JWT · Python 3.11, FastAPI, LangGraph en MCP · Playwright, Cucumber 7, REST Assured 5 · Allure · Maven · Docker Compose · GitHub Actions

## Licentie

MIT
