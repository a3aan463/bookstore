# Epic en User Stories – BookStore

Versie 0.1 (concept). Verwijzingen naar business rules (BR-xxx) staan in `business-rules.md`. Testcases verwijzen naar `US-xxx` en `BR-xxx` via tags in de feature files.

Prioriteit: **M** = must have, **S** = should have, **C** = could have (fase 6).

## Epic: BookStore Online Platform

Als klant wil ik online boeken kunnen zoeken, bekijken en bestellen, zodat ik gemakkelijk aan de juiste boeken kom zonder een fysieke winkel te bezoeken.

## Overzicht

| ID | Titel | Rol | Prio | Business rules |
|---|---|---|---|---|
| US-001 | Registreren | Bezoeker | M | BR-008, BR-009 |
| US-002 | Boeken zoeken | Klant, bezoeker | M | – |
| US-003 | Boek toevoegen aan winkelwagen | Klant, bezoeker | M | BR-006, BR-010 |
| US-004 | Bestelling plaatsen | Klant | M | BR-001, BR-004, BR-005, BR-007 |
| US-005 | Bestelling annuleren | Klant | M | BR-003 |
| US-006 | Catalogusbeheer | Beheerder | M | BR-011 |
| US-007 | Kortingscode toepassen (nieuw) | Klant | S | BR-002, BR-004 |
| US-008 | Inloggen (nieuw) | Bezoeker | M | BR-007 |
| US-009 | Bestelgeschiedenis bekijken (nieuw) | Klant | S | – |
| US-010 | Bestellingen beheren (nieuw) | Beheerder | S | – |
| US-011 | Boekenaanbevelingen (nieuw, fase 6) | Klant | C | – |

---

## US-001 – Registreren

Als bezoeker wil ik een account kunnen aanmaken met e-mailadres en wachtwoord, zodat ik bestellingen kan plaatsen en mijn bestelgeschiedenis kan inzien.

Acceptatiecriteria:
1. Registratie vereist voornaam, achternaam, e-mailadres en wachtwoord.
2. Het e-mailadres moet uniek zijn in het systeem (**BR-009**).
3. Het wachtwoord voldoet aan de wachtwoordeisen (**BR-008**).
4. Na succesvolle registratie ontvangt de gebruiker een bevestigingsmail.
5. Validatiemeldingen zijn duidelijk en in het Nederlands.
6. Een nieuw account krijgt standaard de rol klant.

## US-002 – Boeken zoeken

Als klant wil ik op titel, auteur of ISBN kunnen zoeken, zodat ik snel het gewenste boek kan vinden.

Acceptatiecriteria:
1. Zoekresultaten worden getoond binnen 2 seconden (NFR-01).
2. Bij geen resultaten wordt een duidelijke melding getoond.
3. Resultaten zijn te filteren op categorie en prijs.
4. Resultaten zijn gepagineerd.
5. Zoeken werkt ook voor niet-ingelogde bezoekers.

## US-003 – Boek toevoegen aan winkelwagen

Als klant wil ik een boek aan mijn winkelwagen kunnen toevoegen, zodat ik meerdere boeken tegelijk kan bestellen.

Acceptatiecriteria:
1. De winkelwagen toont het aantal artikelen en de totaalprijs.
2. Een niet-ingelogde bezoeker kan de winkelwagen vullen, maar wordt bij het afrekenen gevraagd in te loggen of te registreren (**BR-010**).
3. Maximaal 10 exemplaren per boek (**BR-006**).
4. Een artikel kan uit de winkelwagen worden verwijderd en het aantal kan worden aangepast.
5. Na inloggen blijft de inhoud van de winkelwagen behouden.

## US-004 – Bestelling plaatsen

Als klant wil ik mijn winkelwagen kunnen afrekenen, zodat ik de boeken thuisgestuurd krijg.

Acceptatiecriteria:
1. De klant kan een bezorgadres opgeven of een eerder adres hergebruiken.
2. Een betaalmethode is te kiezen: iDEAL, creditcard of PayPal (mockup).
3. Na succesvol plaatsen ontvangt de klant een bevestigingsmail met bestelnummer en BTW-bedrag (**BR-005**).
4. De bestelling mislukt netjes bij onvoldoende voorraad, met een melding die het boek noemt (**BR-001**).
5. Verzendkosten zijn gratis boven 25,00 euro, anders 3,95 euro (**BR-004**).
6. Een beheerder kan geen bestelling plaatsen (**BR-007**).
7. De checkout loopt in drie stappen: adres, betaling, bevestiging.

## US-005 – Bestelling annuleren

Als klant wil ik een bestelling kunnen annuleren, zodat ik niet vastzit aan een foute bestelling.

Acceptatiecriteria:
1. Annuleren is mogelijk binnen 24 uur na plaatsing en zolang de status niet "Verzonden" is (**BR-003**).
2. Buiten de termijn volgt een duidelijke foutmelding.
3. Na annuleren krijgt de bestelling de status "Geannuleerd" en komt de voorraad terug (**BR-001**, **BR-003**).
4. De klant ontvangt een bevestiging van de annulering.

## US-006 – Catalogusbeheer

Als beheerder wil ik boeken kunnen toevoegen, wijzigen en verwijderen, zodat de catalogus actueel blijft.

Acceptatiecriteria:
1. Een beheerder kan boeken toevoegen, bewerken en verwijderen.
2. De voorraad is aanpasbaar per boek.
3. Admin-schermen en -endpoints zijn niet toegankelijk voor klanten of bezoekers.
4. Een ISBN is uniek in de catalogus.
5. Verwijderen archiveert het boek: het verdwijnt uit het aanbod, maar bestaande bestellingen blijven het tonen (**BR-011**).

## US-007 – Kortingscode toepassen (nieuw)

Als klant wil ik tijdens het afrekenen een kortingscode invullen, zodat ik korting krijg op mijn bestelling.

Acceptatiecriteria:
1. Een geldige code geeft het bijbehorende kortingspercentage over de orderregels (**BR-002**).
2. Een code kan per klant maar één keer worden gebruikt (**BR-002**).
3. Een verlopen of onbekende code geeft een duidelijke melding en de bestelling blijft zonder korting mogelijk.
4. De korting wordt toegepast vóór de berekening van de verzendkosten (**BR-004**).
5. Het totaal in de bevestiging toont de korting apart.

## US-008 – Inloggen (nieuw)

Als bezoeker met een account wil ik kunnen inloggen, zodat ik bij mijn winkelwagen, bestellingen en (als beheerder) beheerfuncties kan.

Acceptatiecriteria:
1. Inloggen kan met e-mailadres en wachtwoord.
2. Bij foute gegevens volgt een algemene melding, zonder te verraden welk veld fout is.
3. Na inloggen ziet de gebruiker menu-opties passend bij zijn rol (klant of beheerder; **BR-007**).
4. Een sessie verloopt na 1 uur zonder verlenging; met een refresh token blijft de gebruiker ingelogd (NFR-04).
5. Uitloggen beëindigt de sessie.

## US-009 – Bestelgeschiedenis bekijken (nieuw)

Als klant wil ik mijn eerdere bestellingen en hun status kunnen zien, zodat ik weet wat er met mijn bestelling gebeurt.

Acceptatiecriteria:
1. De klant ziet alleen zijn eigen bestellingen, nieuwste eerst.
2. Een besteldetail toont orderregels, bedragen, adres en status.
3. De statussen zijn: Geplaatst, Verzonden, Geannuleerd.
4. Een klant kan bestellingen van andere klanten niet opvragen (ook niet via de API).

## US-010 – Bestellingen beheren (nieuw)

Als beheerder wil ik alle bestellingen kunnen inzien en de status kunnen aanpassen, zodat ik de afhandeling kan volgen.

Acceptatiecriteria:
1. De beheerder ziet alle bestellingen en kan filteren op status.
2. De beheerder kan een bestelling op "Verzonden" zetten (relevant voor **BR-003**).
3. Het overzicht is niet toegankelijk voor klanten.

## US-011 – Boekenaanbevelingen (nieuw, fase 6)

Als klant wil ik persoonlijke boekaanbevelingen zien op basis van mijn bestelgeschiedenis, zodat ik nieuwe boeken ontdek.

Acceptatiecriteria:
1. De aanbevelingen komen van de AI-service en zijn gebaseerd op eerdere bestellingen.
2. Elke aanbeveling heeft een korte uitleg waarom.
3. Een klant zonder bestelgeschiedenis ziet populaire boeken.
4. Bij uitval van de AI-service werkt de rest van de site gewoon door.

---

## Openstaande punten

1. ~~US-006 criterium 5~~ Besloten: boeken worden gearchiveerd (BR-011).
2. US-008 en US-009 ontbraken in je oorspronkelijke selectie, maar de schermen (login, mijn bestellingen) stonden wel in het functioneel ontwerp.
3. Statuswaarden van een bestelling moeten in het technisch ontwerp worden vastgelegd.
