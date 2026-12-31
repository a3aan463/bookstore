# Teststrategie – BookStore

Versie 0.1 (concept). Bronnen: `BRD.md`, `business-rules.md`, `user-stories.md`, `FOD.md`, `TOD.md`. De bijbehorende `traceability.xlsx` bevat alle testcases en de dekking.

## 1. Doelstellingen en scope

Doelen:
1. Aantonen dat elke user story en elke business rule aantoonbaar is getest (traceerbaarheid).
2. Snelle feedback: een falende regel wordt binnen minuten in CI zichtbaar, met het ID van de regel.
3. Een testsuite die zelf als documentatie leesbaar is (BDD in het Nederlands).
4. Aantonen dat AI-ondersteunde testautomatisering werkt (fase 6: testgeneratie en rapportanalyse).

In scope: backend (unit, integratie, API), frontend (E2E in de browser), de AI-service (contract en gedrag), niet-functionele eisen NFR-01 en NFR-02 (prestatie) en NFR-03 en NFR-04 (basisbeveiliging).

Buiten scope: echte betalingen, vervoerders, volledige belastingstests, penetratietests, toegankelijkheidscertificering.

## 2. Testpyramide

| Niveau | Doel | Tooling | Aandeel | Wie schrijft |
|---|---|---|---|---|
| Unit | Business rules en berekeningen in isolatie (prijs, BTW, verzendkosten, 24-uursregel, wachtwoordregels) | JUnit 5, AssertJ, Mockito; Angular: Jasmine/Karma | Veel, snel | Ontwikkeling (hier: opgezet door Ad) |
| Integratie | Repository's, transacties, constraints (unieke e-mail, voorraadupdate, unieke kortingsgebruik) | Spring Boot Test, Testcontainers (PostgreSQL 16) | Middel | Ontwikkeling |
| API | Contract en business rules via HTTP, rollen en foutcodes | REST Assured 5, Cucumber, JSON Schema uit `openapi.yaml` | 36 scenario's | Testautomatisering |
| E2E | Kritieke gebruikersflows in de browser | Playwright (Java), Cucumber, Page Object Model | 36 scenario's | Testautomatisering |
| AI | Gedrag van agents en de aanbevelingsendpoint | pytest, gemockte LLM, deterministische fixtures | 2 tot 4 scenario's | Testautomatisering |

Richtlijn: elke business rule wordt eerst in een unit-test vastgelegd. API- en E2E-tests bewijzen de rule end-to-end en de rolafhandeling; ze herhalen niet elke rekenvariant. Rekenvarianten (zoals de grenzen 24,99/25,00/25,01 euro) zitten in unit- en API-tests, niet in E2E.

De traceability matrix telt op dit moment 72 geautomatiseerde scenario's (36 E2E en 36 API). De unit- en integratietests staan niet in de matrix; ze worden via code coverage bewaakt (zie 7).

## 3. Testomgevingen

| Omgeving | Doel | Hoe |
|---|---|---|
| Lokaal | Ontwikkelen en debuggen | `docker compose up` (postgres, backend, frontend, ai, mailhog); tests draaien met `mvn verify` |
| CI (GitHub Actions) | Elke push naar `develop` en `main` | Dezelfde compose-stack in de pipeline; Testcontainers voor integratietests; Playwright headless |
| Staging (optioneel) | Rooktest na deploy | Compose op een VM of container-service; alleen `@smoke`-scenario's |

Elke omgeving start met een schone database via Flyway; testdata komt uit stap 6.

## 4. Traceability

Keten: **US-xxx → BR-xxx → feature file → scenario → testresultaat**.

Regels voor feature files:
- Bestandsnaam: `{US-ID zonder streepje}_{omschrijving}.feature`, bijvoorbeeld `US001_registreren.feature`. API-varianten krijgen het achtervoegsel `_api`.
- Elke `Feature` noemt de user story in de titel.
- Elk scenario krijgt drie soorten tags: `@TC-xxx` (uniek testcase-ID), `@US-xxx` en `@BR-xxx` (een of meer). Daarnaast optioneel `@smoke`, `@e2e` of `@api`.
- Scenario's en stappen zijn in het Nederlands (Gegeven, Als, Dan).

Voorbeeld:

```gherkin
Feature: Gebruiker registratie (US-001)

  @TC-001 @US-001 @BR-008 @BR-009 @e2e @smoke
  Scenario: Succesvolle registratie
    Gegeven de bezoeker is op de registratiepagina
    Als de bezoeker geldige gegevens invult
    En op "Registreren" klikt
    Dan wordt de bezoeker doorgestuurd naar de homepagina
    En ontvangt de bezoeker een bevestigingsmail
```

Bewaking: een CI-stap (kleine Java- of Python-tool) leest alle tags uit de feature files en `traceability.xlsx` en laat de build falen als:
- een `@TC-`, `@US-` of `@BR-`-tag niet in de matrix voorkomt;
- een testcase in de matrix met status Geautomatiseerd geen scenario heeft;
- een user story geen positief scenario heeft, of een business rule geen positief én negatief scenario.

## 5. Dekkingsnormen en definition of done

Een user story is **klaar voor testen** als de acceptatiecriteria uitgeschreven zijn en elk criterium naar minstens één testcase verwijst. Een user story is **klaar** als:

1. Alle bijbehorende scenario's in CI slagen op `develop`.
2. Elke gekoppelde business rule minimaal één positief en één negatief scenario heeft (stand nu: 11 van 11 business rules en 11 van 11 user stories gedekt in de matrix).
3. Er geen open defect van prioriteit Hoog is.
4. De scenario's in de Allure-rapportage onder de juiste user story zichtbaar zijn.
5. Een nieuwe of gewijzigde business rule is eerst aangepast in `business-rules.md` en de matrix, vóór de code.

Code coverage (aanvullend, niet de hoofdmaatstaf): JaCoCo backend minimaal 80% regels; services met business rules (`order`, `discount`, `cart`, `auth`) minimaal 90%. Angular: Istanbul/NYC minimaal 70%, met nadruk op services en guards.

## 6. Testdata

- **Referentiedata** (categorieën, enkele standaardboeken, een beheerder, een klant, twee kortingscodes) via Flyway-migratie `R__testdata.sql`, alleen actief in de profielen `local` en `test`.
- **Per test eigen data.** Testen die iets wijzigen maken hun eigen data via een factory (API-call of builder) met een unieke waarde (e-mailadres met timestamp, ISBN uit een generator). Ze hangen nooit af van data uit een andere test.
- **Opruimen** in `@After`-hooks via de API of een testbeheer-endpoint dat alleen in profiel `test` bestaat. Voorraad en kortingsgebruik worden zo teruggezet.
- **Vaste tijd.** De 24-uursregel (BR-003) wordt getest door de `Clock` in het testprofiel te verzetten, niet door te wachten.
- **Betaling.** Een mock-`PaymentGateway` is per test te sturen op succes of falen.
- **Mail.** Bevestigingsmails worden via de MailHog-API (`/api/v2/messages`) uitgelezen.

## 7. Rapportage (Allure)

- Allure Cucumber 7 JVM schrijft resultaten per scenario; E2E-mislukkingen krijgen screenshot, trace en video van Playwright als bijlage.
- Tag-mapping: `@US-xxx` wordt het Allure-label *story* en `@BR-xxx` het label *feature*, zodat het rapport een dekkingsweergave per user story en per business rule toont.
- Het rapport wordt per run in CI gegenereerd en gepubliceerd naar GitHub Pages (job 5 in de pipeline); trendgrafieken bewaren de laatste 20 runs.
- De matrix-kolom Status wordt na elke run bijgewerkt op basis van de resultaten (Geslaagd of Gefaald).

## 8. Aanpak per soort risico

| Onderwerp | Aanpak |
|---|---|
| Gelijktijdigheid (BR-001, BR-002) | Integratietest met parallelle threads: twee bestellingen om de laatste voorraad, twee klanten om de laatste kortingsgebruik; er mag er maar één slagen |
| Rolbeveiliging | Per beveiligd endpoint een negatieve test met verkeerde rol en zonder token; een parameterized test loopt de volledige toegangsmatrix uit het FOD af |
| Prestatie (NFR-01, NFR-02) | Bij het API-zoekscenario een meetassert (2 seconden); aparte lichte belastingstest met 50 gelijktijdige gebruikers in staging, buiten de standaard-pipeline |
| Validatiemeldingen | Alle meldingen uit het FOD (par. 5 en 6) komen uit één bestand met teksten, zodat tests de bron niet dubbel hoeven te typen |
| Stabiliteit E2E | Wachten op toestand (Playwright auto-wait), geen vaste pauzes; maximaal één automatische herhaling in CI en elke herhaling wordt als flaky gemarkeerd in Allure |
| AI-onderdelen (fase 6) | LLM wordt gemockt met vaste antwoorden; getest wordt of de agent de juiste tools aanroept en of de uitvoer aan het schema voldoet. Een kleine set echte LLM-aanroepen draait alleen handmatig of nachtelijk, niet bij elke push |

## 9. Rollen en proces

1. Wijziging in de regels: eerst `business-rules.md` en `user-stories.md`, daarna de matrix, dan pas code en tests.
2. Per user story: feature files schrijven vanuit de acceptatiecriteria, daarna stap-definities, daarna Page Objects (E2E) of request-specs (API).
3. Elke pull request draait de volledige API-suite en de `@smoke`-E2E-scenario's; de volledige E2E-suite draait bij push naar `develop` en `main`.
4. Defects krijgen in GitHub Issues het label `testing` en verwijzen naar de TC-, US- en BR-ID's.

## 10. Risico's en aannames

- De NFR-getallen (2 seconden, 500 ms, 99%) zijn aannames uit het BRD en worden hier als testdoel gebruikt.
- De matrix telt alleen scenario's. De totalen voor unit- en integratietests komen uit de code coverage en niet uit deze matrix.
- Fase 6 (US-011) is meegenomen in de matrix; tot de AI-service gebouwd is blijven die twee scenario's op Status Gepland.
- E2E-scenario's zijn de duurste en meest breekbare tests. De verdeling 36/36 met veel rekenwerk in unit- en API-tests is bewust; bij tijdnood vervallen eerst de E2E-scenario's met prioriteit Laag of Midden.
