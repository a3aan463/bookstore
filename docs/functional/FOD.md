# Functioneel Ontwerp (FOD) – BookStore

Versie 0.1 (concept). Bronnen: `BRD.md`, `business-rules.md`, `user-stories.md`. Verwijzingen: US-xxx (user story), BR-xxx (business rule), SC-xx (scherm).

## 1. Sitemap en navigatie

```mermaid
flowchart TD
    H[SC-01 Home] --> Z[SC-02 Zoeken en filteren]
    H --> D[SC-03 Boekdetail]
    Z --> D
    D --> W[SC-04 Winkelwagen]
    W --> C[SC-05 Checkout]
    C --> B[SC-06 Bestelbevestiging]
    H --> L[SC-07 Inloggen]
    L --> R[SC-08 Registreren]
    H --> M[SC-09 Mijn bestellingen]
    M --> MD[SC-10 Besteldetail]
    L --> A1[SC-11 Admin: boekenoverzicht]
    A1 --> A2[SC-12 Admin: boek toevoegen/bewerken]
    L --> A3[SC-13 Admin: bestellingenoverzicht]
```

Hoofdmenu bezoeker: Home, Zoekbalk, Winkelwagen, Inloggen. Klant: Home, Zoekbalk, Winkelwagen, Mijn bestellingen, Uitloggen. Beheerder: Boeken, Bestellingen, Uitloggen (geen winkelwagen, BR-007).

## 2. Schermoverzicht

| Scherm | Naam | User stories | Toegang |
|---|---|---|---|
| SC-01 | Home met uitgelichte boeken | US-002 | Iedereen |
| SC-02 | Zoekpagina met filters | US-002 | Iedereen |
| SC-03 | Boekdetail | US-003 | Iedereen |
| SC-04 | Winkelwagen | US-003 | Bezoeker, klant |
| SC-05 | Checkout (3 stappen) | US-004, US-007 | Klant |
| SC-06 | Bestelbevestiging | US-004 | Klant |
| SC-07 | Inloggen | US-008 | Bezoeker |
| SC-08 | Registreren | US-001 | Bezoeker |
| SC-09 | Mijn bestellingen | US-009 | Klant |
| SC-10 | Besteldetail en annuleren | US-005, US-009 | Klant |
| SC-11 | Admin: boekenoverzicht | US-006 | Beheerder |
| SC-12 | Admin: boek toevoegen/bewerken | US-006 | Beheerder |
| SC-13 | Admin: bestellingenoverzicht | US-010 | Beheerder |

## 3. Schermontwerpen (wireframes)

Eenvoudige tekstwireframes. Ze beschrijven indeling en gedrag; de visuele uitwerking volgt in Angular Material.

### SC-01 Home

```
+--------------------------------------------------------------+
| BookStore    [ Zoek op titel, auteur of ISBN   ] [Zoek]      |
|                             Winkelwagen (2)  Inloggen        |
+--------------------------------------------------------------+
| Uitgelichte boeken                                           |
| [omslag] [omslag] [omslag] [omslag]                          |
|  titel    titel    titel    titel                            |
|  EUR 12,95 ...                                               |
| Categorieen: Romans | Thrillers | Kinderboeken | Non-fictie  |
+--------------------------------------------------------------+
```

### SC-02 Zoeken en filteren

```
+--------------------------------------------------------------+
| Zoekterm: [ harry potter ]  [Zoek]                           |
+--------------+-----------------------------------------------+
| Filters      | 14 resultaten                                 |
| Categorie    | [omslag] Titel - Auteur - EUR 14,95 [Details] |
| (o) Alle     | [omslag] Titel - Auteur - EUR 9,99  [Details] |
| ( ) Romans   | ...                                           |
| Prijs        | < 1 2 3 >                                     |
| [min] [max]  |                                               |
+--------------+-----------------------------------------------+
Geen resultaten: "Geen boeken gevonden voor 'xyz'. Pas je zoekopdracht of filters aan."
```

### SC-03 Boekdetail

```
+--------------------------------------------------------------+
| [omslag]   Titel                                             |
|            Auteur - ISBN 978...  - Categorie                 |
|            EUR 14,95 incl. BTW                               |
|            Op voorraad (voorraad: 7)  |  Niet op voorraad    |
|            Aantal: [1 v]  [In winkelwagen]                   |
|            Beschrijving ...                                  |
+--------------------------------------------------------------+
Aantal-keuze: 1 t/m 10 (BR-006). Knop uitgeschakeld bij voorraad 0.
```

### SC-04 Winkelwagen

```
+--------------------------------------------------------------+
| Titel A      EUR 14,95   Aantal [2]  EUR 29,90   [Verwijder] |
| Titel B      EUR  9,99   Aantal [1]  EUR  9,99   [Verwijder] |
|--------------------------------------------------------------|
| Subtotaal                                    EUR 39,89       |
| Verzendkosten (gratis boven EUR 25,00)       EUR  0,00       |
| Totaal incl. BTW                             EUR 39,89       |
| [Verder winkelen]                      [Afrekenen]           |
+--------------------------------------------------------------+
Bezoeker die op Afrekenen klikt, gaat naar SC-07 en komt daarna terug in de winkelwagen (BR-010).
```

### SC-05 Checkout (3 stappen)

```
Stap 1 Adres:      ( ) Opgeslagen adres  ( ) Nieuw adres
                   Straat+nr, Postcode, Plaats, Land      [Volgende]
Stap 2 Betaling:   (o) iDEAL  ( ) Creditcard  ( ) PayPal
                   Kortingscode: [________] [Toepassen]    [Vorige][Volgende]
Stap 3 Bevestigen: Overzicht artikelen, adres, betaalmethode,
                   subtotaal, korting, verzendkosten, BTW, totaal
                                                           [Vorige][Bestelling plaatsen]
```

### SC-06 Bestelbevestiging

```
Bedankt voor je bestelling!  Bestelnummer: 100234
Een bevestiging is gestuurd naar jan@example.nl
Overzicht + BTW-bedrag (BR-005)                 [Naar mijn bestellingen]
```

### SC-07 Inloggen en SC-08 Registreren

```
Inloggen:      E-mailadres [____]  Wachtwoord [____]  [Inloggen]   Nog geen account? Registreren
Registreren:   Voornaam [____] Achternaam [____] E-mailadres [____] Wachtwoord [____]  [Registreren]
```

### SC-09 Mijn bestellingen en SC-10 Besteldetail

```
Mijn bestellingen
Nr      Datum         Totaal     Status        
100234  29-12-2026    EUR 39,89  Geplaatst     [Details]
100198  02-12-2026    EUR 14,95  Verzonden     [Details]

Besteldetail 100234
Artikelen, adres, bedragen, status, geplaatst op 29-12-2026 14:03
[Bestelling annuleren]  (alleen zichtbaar binnen 24 uur en niet Verzonden, BR-003)
```

### SC-11/12/13 Admin

```
Boekenoverzicht:    Zoek [____]   [+ Boek toevoegen]
                    ISBN | Titel | Prijs | Voorraad | [Bewerken] [Verwijderen]
Boek bewerken:      ISBN, Titel, Auteur, Beschrijving, Prijs, Voorraad, Categorie  [Opslaan][Annuleren]
Bestellingen:       Filter status [Alle v]   Nr | Klant | Datum | Totaal | Status [Verzonden zetten]
```

## 4. User flows

### Flow 1: Bestellen (hoofdscenario)

```mermaid
flowchart TD
    A[Boek zoeken] --> B[Boekdetail]
    B --> C[Aan winkelwagen toevoegen]
    C -->|Meer dan 10 van hetzelfde boek| C1[Melding BR-006]
    C --> D[Winkelwagen]
    D --> E{Ingelogd?}
    E -->|Nee| F[Inloggen of registreren BR-010]
    F --> D
    E -->|Ja| G[Checkout stap 1 adres]
    G --> H[Stap 2 betaling en kortingscode]
    H -->|Ongeldige code| H1[Melding, doorgaan zonder korting]
    H --> I[Stap 3 bevestigen]
    I --> J{Voorraad voldoende?}
    J -->|Nee| K[Bestelling geweigerd BR-001]
    J -->|Ja| L[Bestelling geplaatst, voorraad verlaagd]
    L --> M[Bevestigingsscherm en mail]
```

### Flow 2: Annuleren

```mermaid
flowchart TD
    A[Mijn bestellingen] --> B[Besteldetail]
    B --> C{Binnen 24 uur en niet verzonden?}
    C -->|Nee| D[Knop verborgen, API weigert met melding BR-003]
    C -->|Ja| E[Annuleren bevestigen]
    E --> F[Status Geannuleerd, voorraad terug, mail]
```

### Flow 3: Registreren en inloggen

```mermaid
flowchart TD
    A[Registreren] --> B{Gegevens geldig?}
    B -->|Wachtwoord te zwak BR-008| B1[Melding]
    B -->|E-mail bestaat al BR-009| B2[Melding]
    B -->|Ja| C[Account klant aangemaakt, mail]
    C --> D[Ingelogd, naar Home]
```

## 5. Validatieregels per invoerveld

| Veld | Scherm | Regel | Melding |
|---|---|---|---|
| Voornaam, Achternaam | SC-08 | Verplicht, 1 tot 50 tekens | "Vul je voornaam in." / "Vul je achternaam in." |
| E-mailadres | SC-07, SC-08 | Verplicht, geldig formaat, niet hoofdlettergevoelig | "Vul een geldig e-mailadres in." |
| E-mailadres (uniek) | SC-08 | Bestaat nog niet (BR-009) | "Dit e-mailadres is al in gebruik." |
| Wachtwoord | SC-08 | Minimaal 8 tekens, minimaal 1 cijfer (BR-008) | "Wachtwoord minimaal 8 tekens en 1 cijfer." |
| Inloggegevens | SC-07 | Combinatie moet kloppen | "E-mailadres of wachtwoord onjuist." |
| Aantal | SC-03, SC-04 | Geheel getal 1 tot 10 (BR-006) | "Je kunt maximaal 10 exemplaren van een boek bestellen." |
| Straat en huisnummer | SC-05 | Verplicht, max. 100 tekens | "Vul je straat en huisnummer in." |
| Postcode | SC-05 | Verplicht, Nederlands formaat 1234 AB | "Vul een geldige postcode in." |
| Plaats | SC-05 | Verplicht, max. 50 tekens | "Vul je woonplaats in." |
| Betaalmethode | SC-05 | Een keuze verplicht | "Kies een betaalmethode." |
| Kortingscode | SC-05 | Optioneel; bestaat, niet verlopen, niet eerder gebruikt door klant (BR-002) | "Deze kortingscode is niet geldig." |
| ISBN | SC-12 | Verplicht, ISBN-13, uniek | "Vul een geldig, uniek ISBN in." |
| Titel, Auteur | SC-12 | Verplicht, max. 200 tekens | "Vul een titel in." / "Vul een auteur in." |
| Prijs | SC-12 | Groter dan 0, max. 2 decimalen | "Vul een geldige prijs in." |
| Voorraad | SC-12 | Geheel getal 0 of hoger | "Voorraad moet 0 of hoger zijn." |
| Categorie | SC-12 | Een keuze verplicht | "Kies een categorie." |

## 6. Foutafhandeling en gebruikersmeldingen

| Situatie | Gedrag | Melding |
|---|---|---|
| Voorraad onvoldoende bij bestellen (BR-001) | Hele bestelling geweigerd, winkelwagen blijft bewaard | "Van '[titel]' is nog maar [n] op voorraad. Pas je winkelwagen aan." |
| Annuleren te laat (BR-003) | Annulering geweigerd | "Annuleren kan alleen binnen 24 uur na plaatsen en voordat de bestelling is verzonden." |
| Admin probeert te bestellen (BR-007) | Actie niet beschikbaar in de UI, API geeft 403 | "Beheerders kunnen geen bestellingen plaatsen." |
| Geen rechten voor pagina | Doorsturen naar inloggen of Home | "Je hebt geen toegang tot deze pagina." |
| Sessie verlopen | Terug naar SC-07, daarna terug naar vorige pagina | "Je sessie is verlopen. Log opnieuw in." |
| Betaling mislukt (mockup) | Terug naar checkout stap 2 | "De betaling is niet gelukt. Probeer een andere betaalmethode." |
| Server niet bereikbaar | Algemene foutpagina met herlaadknop | "Er ging iets mis. Probeer het later opnieuw." |

## 7. Rolgebaseerde toegangsmatrix

| Functie | Bezoeker | Klant | Beheerder |
|---|---|---|---|
| Boeken zoeken en bekijken | Ja | Ja | Ja |
| Winkelwagen gebruiken | Ja | Ja | Nee (BR-007) |
| Afrekenen | Nee (inloggen, BR-010) | Ja | Nee (BR-007) |
| Eigen bestellingen bekijken en annuleren | Nee | Ja | Nee |
| Registreren | Ja | Nee | Nee |
| Boeken en voorraad beheren | Nee | Nee | Ja |
| Alle bestellingen zien en status wijzigen | Nee | Nee | Ja |

## 8. Traceerbaarheid scherm naar user story

| User story | Schermen |
|---|---|
| US-001 | SC-08 |
| US-002 | SC-01, SC-02 |
| US-003 | SC-03, SC-04 |
| US-004 | SC-05, SC-06 |
| US-005 | SC-10 |
| US-006 | SC-11, SC-12 |
| US-007 | SC-05 |
| US-008 | SC-07 |
| US-009 | SC-09, SC-10 |
| US-010 | SC-13 |
| US-011 | SC-01 (blok "Voor jou aanbevolen", fase 6) |

## 9. Openstaande punten

1. Het Nederlandse postcodeformaat past bij het adresveld; buitenlandse adressen vallen nu buiten scope. Bevestig dit of voeg een landkeuze met eigen validatie toe.
2. De bestelstatussen (Geplaatst, Verzonden, Geannuleerd) moeten in het technisch ontwerp worden vastgelegd.
3. Wireframes zijn tekstueel. Als je ze visueel in je documentatie wilt, kan ik ze als afbeelding of Figma-achtig ontwerp uitwerken.
