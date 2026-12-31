# Business Requirements Document – BookStore

Versie 0.1 (concept) – december 2026
Auteur: Ad Antonisse

## 1. Projectachtergrond en aanleiding

BookStore is een fictieve online boekwinkel. De applicatie wordt gebouwd als showcase: een volledig gedocumenteerd en geteste systeem waarmee de opdrachtnemer tijdens intakegesprekken zijn werkwijze kan tonen, van business rules tot geautomatiseerde tests en AI-ondersteuning. Het domein is bewust universeel begrijpelijk en bevat voldoende business rules om rijke testscenario's op te baseren.

Fictieve zakelijke aanleiding: een kleine uitgever-boekhandel wil haar fysieke verkoop aanvullen met een webwinkel, zodat klanten boeken kunnen zoeken, bestellen en hun bestellingen kunnen volgen zonder de winkel te bezoeken.

## 2. Doelstellingen

- D1: Klanten kunnen zelfstandig een boek vinden en bestellen.
- D2: Beheerders kunnen de catalogus en voorraad beheren en bestellingen inzien.
- D3: Bestellingen verlopen betrouwbaar: geen verkoop van niet-leverbare boeken.
- D4: Alle functionaliteit is traceerbaar naar user stories en business rules, zodat testdekking meetbaar is.
- D5 (fase 6): Klanten ontvangen gepersonaliseerde boekenaanbevelingen.

## 3. Doelgroep en stakeholders

| Stakeholder | Rol | Belang |
|---|---|---|
| Bezoeker | Niet-ingelogde gebruiker | Kan de catalogus bekijken en een account aanmaken |
| Klant | Ingelogde gebruiker met rol klant | Zoeken, winkelwagen, bestellen, bestelgeschiedenis |
| Beheerder | Gebruiker met rol admin | Catalogus, voorraad en bestellingen beheren |
| Opdrachtgever (fictief) | Eigenaar boekwinkel | Omzet, betrouwbaarheid, lage beheerlast |
| Test engineer | Ad Antonisse | Testbaarheid, traceerbaarheid, rapportage |

## 4. Scope

### In scope

- Registreren, inloggen en rolgebaseerde toegang (klant, beheerder)
- Boeken zoeken, filteren en bekijken
- Winkelwagen en checkout in 3 stappen (adres, betaling, bevestiging)
- Betaling als mockup (iDEAL, creditcard, PayPal): geen echte transacties
- Bestelgeschiedenis, statustracking en annuleren
- Catalogus- en voorraadbeheer door beheerders
- Bevestigingsmails (lokaal via MailHog)
- Kortingscodes
- AI-boekenaanbevelingen (fase 6)

### Buiten scope

- Echte betalingsverwerking en facturatie
- Verzending via externe vervoerders en track-and-trace
- Retourneren en terugbetalen
- Meertaligheid (alleen Nederlands) en meerdere valuta (alleen euro)
- Zakelijke klanten en BTW-verlegging
- Native mobiele apps

## 5. Overzicht hoofdfunctionaliteiten

1. Accountbeheer: registreren en inloggen
2. Catalogus: zoeken op titel, auteur, ISBN; filteren op categorie en prijs
3. Winkelwagen: toevoegen, verwijderen, totaalprijs
4. Bestellen: adres, betaalmethode, bevestiging, mail
5. Bestelbeheer klant: overzicht, detail, annuleren binnen termijn
6. Beheer: boeken en voorraad (CRUD), alle bestellingen inzien
7. Aanbevelingen (fase 6)

## 6. Niet-functionele eisen

| ID | Categorie | Eis |
|---|---|---|
| NFR-01 | Performance | Zoekresultaten binnen 2 seconden bij een catalogus van 10.000 boeken |
| NFR-02 | Performance | API-responses voor standaardacties binnen 500 ms (p95) onder normale last |
| NFR-03 | Security | Wachtwoorden worden gehasht opgeslagen (BCrypt); verkeer via HTTPS |
| NFR-04 | Security | Authenticatie via JWT met beperkte geldigheid; admin-functies alleen voor rol admin |
| NFR-05 | Beschikbaarheid | Doel 99% beschikbaarheid in de (gesimuleerde) productieomgeving |
| NFR-06 | Bruikbaarheid | Alle gebruikersmeldingen zijn in begrijpelijk Nederlands |
| NFR-07 | Onderhoudbaarheid | Database-wijzigingen uitsluitend via Flyway-migraties |
| NFR-08 | Testbaarheid | Omgeving is lokaal reproduceerbaar via Docker Compose; testdata is automatisch op te zetten en op te ruimen |

Opmerking: de cijfers in NFR-01, -02 en -05 zijn aannames voor de showcase en horen in de teststrategie bevestigd te worden.

## 7. Aannames en beperkingen

- Het systeem draait lokaal en in CI; er is geen echte productieomgeving.
- Betaling slaagt altijd in de mockup, tenzij een test een falende betaling simuleert.
- Mailverkeer wordt opgevangen door MailHog.

## 8. Begrippenlijst

| Term | Betekenis |
|---|---|
| BRD | Business Requirements Document |
| Business rule (BR) | Harde bedrijfsregel met uniek ID (BR-XXX) |
| User story (US) | Gebruikerswens met acceptatiecriteria (US-XXX) |
| Bestelling | Een geplaatste order met een of meer orderregels |
| Orderregel | Een boek met aantal en stukprijs op moment van bestellen |
| Kortingscode | Code met een kortingspercentage en een maximaal aantal keer gebruik |
| Voorraad | Aantal beschikbare exemplaren van een boek |
| Mockup-betaling | Gesimuleerde betaling zonder echte geldstroom |
