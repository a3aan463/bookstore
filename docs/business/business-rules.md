# Business Rules – BookStore

Versie 0.1 (concept). Elke regel heeft een uniek ID. Testcases en feature files verwijzen hiernaar met tags zoals `@BR-001`.

Status: **Voorstel** = nog te bevestigen, **Vastgesteld** = akkoord.

## Bestellen en voorraad

### BR-001 – Bestellen alleen bij voldoende voorraad
Een bestelling kan alleen worden geplaatst als van elk artikel voldoende voorraad is.
- Bij onvoldoende voorraad wordt de bestelling geweigerd met een duidelijke melding die het betreffende boek noemt.
- Er wordt geen deel van de bestelling geplaatst (alles of niets).
- Voorraad wordt verlaagd op het moment dat de bestelling is geplaatst, en teruggezet bij annulering (zie BR-003).
- Testideeën: voorraad exact gelijk aan aantal (slaagt), voorraad één te weinig (faalt), twee boeken waarvan één niet voldoende (hele bestelling faalt).
- Status: Vastgesteld. Herkomst: US-004.

### BR-006 – Maximaal 10 exemplaren per boek
Een klant kan per boek maximaal 10 exemplaren in de winkelwagen hebben of bestellen.
- Geldt per boek en per winkelwagen, niet per bestelling over meerdere bestellingen heen.
- Bij overschrijding wordt de wijziging geweigerd met een melding.
- Testideeën: 10 (slaagt), 11 (faalt), 6 + 5 via twee toevoegacties (faalt bij de tweede).
- Status: Vastgesteld. Herkomst: US-003.

## Annuleren

### BR-003 – Annuleren binnen 24 uur
Een bestelling kan alleen worden geannuleerd binnen 24 uur na plaatsing en zolang de status nog niet "Verzonden" is.
- Na annuleren krijgt de bestelling status "Geannuleerd" en komt de voorraad terug.
- Buiten de termijn wordt de annulering geweigerd met een melding.
- Testideeën: na 23 u 59 min (slaagt), na 24 u 01 min (faalt), binnen termijn maar status Verzonden (faalt).
- Status: Voorstel (de extra voorwaarde over de status "Verzonden" is nieuw). Herkomst: US-005.

## Prijzen en kosten

### BR-004 – Gratis verzending boven 25 euro
Verzendkosten zijn gratis bij een bestelwaarde van meer dan 25,00 euro. Bij 25,00 euro of minder gelden verzendkosten van 3,95 euro.
- De bestelwaarde is het totaal van de orderregels na korting en inclusief BTW, exclusief verzendkosten.
- Let op het randgeval: precies 25,00 euro is niet gratis ("boven").
- Testideeën: 24,99, 25,00 en 25,01 euro.
- Status: Voorstel (verzendkosten van 3,95 euro en de grensinterpretatie zijn nieuw). Herkomst: US-004.

### BR-005 – Prijzen inclusief 21% BTW
Alle getoonde prijzen zijn inclusief 21% BTW voor particulieren. Het BTW-bedrag wordt op de bestelbevestiging apart getoond.
- Afronding op twee decimalen per orderregel.
- Status: Vastgesteld.

### BR-002 – Kortingscode eenmalig per klant
Een kortingscode kan door elke klant slechts één keer worden gebruikt.
- Een code heeft daarnaast een maximaal totaal aantal gebruiken (`max_uses`); bij bereiken daarvan is de code verlopen.
- Korting is een percentage over de orderregels en wordt toegepast vóór de berekening van verzendkosten (zie BR-004).
- Ongeldige, verlopen of al gebruikte codes geven een duidelijke melding.
- Testideeën: eerste gebruik (slaagt), tweede gebruik door dezelfde klant (faalt), tweede klant na bereiken `max_uses` (faalt).
- Status: Voorstel. Herkomst: US-007.

## Accounts en toegang

### BR-007 – Admins kunnen niet bestellen
Gebruikers met de rol beheerder kunnen geen bestellingen plaatsen en hebben geen winkelwagen.
- De API weigert bestelacties van admins met een autorisatiefout, de UI toont de winkelwagenfuncties niet.
- Status: Vastgesteld.

### BR-008 – Wachtwoordeisen
Een wachtwoord bevat minimaal 8 tekens, waarvan minimaal 1 cijfer.
- Foutmelding: "Wachtwoord minimaal 8 tekens en 1 cijfer".
- Testideeën: 7 tekens met cijfer (faalt), 8 tekens zonder cijfer (faalt), 8 tekens met cijfer (slaagt).
- Status: Vastgesteld. Herkomst: US-001.

### BR-009 – Uniek e-mailadres (nieuw)
Een e-mailadres kan maar bij één account horen. De vergelijking is niet hoofdlettergevoelig en negeert spaties aan begin en eind.
- Bij een bestaand adres meldt het systeem dat het adres al in gebruik is, zonder te verraden of het om een klant of beheerder gaat.
- Status: Voorstel. Dit corrigeert de verwijzing in US-001, waar de uniciteit onterecht aan BR-008 (wachtwoord) was gekoppeld.

### BR-010 – Toegang voor niet-ingelogde klanten (nieuw)
Een bezoeker mag de catalogus bekijken en een winkelwagen vullen, maar moet inloggen of registreren om af te rekenen.
- Na inloggen blijft de inhoud van de winkelwagen behouden.
- Status: Voorstel. Herkomst: US-003, acceptatiecriterium 2.

### BR-011 – Boeken worden gearchiveerd, niet verwijderd (nieuw)
Een beheerder die een boek verwijdert, archiveert het: het boek wordt onzichtbaar voor klanten maar blijft bestaan voor bestaande bestellingen.
- Een gearchiveerd boek komt niet meer voor in zoekresultaten en categorielijsten, het detail geeft "niet gevonden" en het is niet aan de winkelwagen toe te voegen.
- Bestaande bestellingen en de bestelgeschiedenis tonen het boek nog steeds met de prijs van destijds.
- Een boek dat al in een winkelwagen zit, wordt bij het ophalen van de winkelwagen uit die winkelwagen gehaald met een melding.
- Status: Vastgesteld. Herkomst: US-006.

## Opmerkingen en open punten

1. ~~BR-002 mist een user story.~~ Opgelost: US-007 "Kortingscode toepassen" is toegevoegd in `user-stories.md`.
2. ~~US-001 en BR-008/BR-009.~~ Opgelost in `user-stories.md`: uniek e-mailadres verwijst naar BR-009. TC-001 in de traceability matrix moet nog worden aangepast.
3. **Aannames die ik heb toegevoegd en jij moet bevestigen:** verzendkosten 3,95 euro (BR-004), de statusvoorwaarde bij annuleren (BR-003), en dat ongeldige kortingscodes een melding geven (BR-002).
4. ~~Open: verwijderen van boeken met bestellingen.~~ Besloten: soft delete, zie BR-011.
5. **Positief en negatief scenario.** Je plan eist per business rule minimaal één positief en één negatief scenario. Voor BR-005 (BTW) en BR-007 (admins) is het negatieve scenario nog uit te werken.

## Overzicht

| ID | Korte omschrijving | Status | User story |
|---|---|---|---|
| BR-001 | Alleen bestellen bij voldoende voorraad | Vastgesteld | US-004 |
| BR-002 | Kortingscode eenmalig per klant | Voorstel | US-007 |
| BR-003 | Annuleren binnen 24 uur | Voorstel | US-005 |
| BR-004 | Gratis verzending boven 25 euro | Voorstel | US-004 |
| BR-005 | Prijzen incl. 21% BTW | Vastgesteld | US-004 |
| BR-006 | Max. 10 exemplaren per boek | Vastgesteld | US-003 |
| BR-007 | Admins kunnen niet bestellen | Vastgesteld | US-004, US-008 |
| BR-008 | Wachtwoord min. 8 tekens + cijfer | Vastgesteld | US-001 |
| BR-009 | Uniek e-mailadres | Voorstel | US-001 |
| BR-010 | Inloggen vereist bij afrekenen | Voorstel | US-003 |
| BR-011 | Boeken archiveren in plaats van verwijderen | Vastgesteld | US-006 |
