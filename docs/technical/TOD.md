# Technisch Ontwerp (TOD) – BookStore

Versie 0.1 (concept). Bronnen: `BRD.md`, `business-rules.md`, `user-stories.md`, `FOD.md`. API-contract: `openapi.yaml` (OpenAPI 3.0).

## 1. Architectuur (C4)

### 1.1 Context

```mermaid
flowchart LR
    Klant([Klant / bezoeker]) --> BS[BookStore platform]
    Admin([Beheerder]) --> BS
    BS --> Mail[(MailHog e-mailserver)]
    BS --> LLM[LLM-API, Claude of OpenAI - fase 6]
```

### 1.2 Containers

```mermaid
flowchart LR
    U([Browser]) --> FE[Angular frontend :4200]
    FE -->|REST + JWT| BE[Spring Boot backend :8080]
    BE --> DB[(PostgreSQL 16 :5432)]
    BE -->|SMTP| MH[MailHog :1025 / UI :8025]
    AI[Python FastAPI + LangGraph :8001] -->|REST of MCP, API key| BE
    BE -->|REST, fase 6| AI
    AI --> LLM[LLM-API]
```

| Container | Technologie | Verantwoordelijkheid |
|---|---|---|
| bookstore-frontend | Angular 17+, Angular Material | UI, state van de winkelwagen, JWT interceptor, route guards |
| bookstore-backend | Java 21, Spring Boot 3.x | Business rules, REST API, beveiliging, mail |
| postgres | PostgreSQL 16, Flyway | Persistentie en migraties |
| bookstore-ai | Python 3.11, FastAPI, LangGraph | AI-agents (fase 6) |
| mailhog | MailHog | Opvangen van bevestigingsmails |

### 1.3 Componenten van de backend

Gelaagd per domein, onder `nl.adtest.bookstore`:

| Component | Inhoud |
|---|---|
| `auth` | Registratie, login, refresh, JWT-filter, wachtwoordregels (BR-008, BR-009) |
| `catalog` | Boeken, categorieen, zoeken en filteren, admin-CRUD |
| `cart` | Winkelwagen, merge na inloggen, limiet per boek (BR-006) |
| `order` | Bestellen, annuleren, statussen, prijsberekening (BR-001, 003, 004, 005, 007) |
| `discount` | Kortingscodes (BR-002) |
| `mail` | Bevestigingsmails (registratie, bestelling, annulering) |
| `common` | Foutafhandeling (ProblemDetail), validatie, tijdbron (`Clock`) |

Elke controller roept een service aan; services bevatten de business rules; repositories zijn Spring Data JPA. DTO-mapping met MapStruct.

## 2. Ontwerpbeslissingen

1. **Winkelwagen van bezoekers leeft in de browser.** De API-endpoints voor de winkelwagen zijn alleen voor klanten (zoals in het plan). Een bezoeker vult de winkelwagen client-side (RxJS `BehaviorSubject`); na inloggen stuurt de frontend deze naar `POST /api/cart/merge`.
2. **Prijzen zijn inclusief BTW.** Het BTW-bedrag wordt berekend als `totaal * 21 / 121`, afgerond op twee decimalen (BR-005).
3. **Bedragen** worden opgeslagen als `NUMERIC(10,2)` en in Java verwerkt met `BigDecimal`. Nooit `double`.
4. **Prijs en adres op moment van bestellen** worden in de orderregel en bestelling vastgelegd (snapshot), zodat latere wijzigingen oude bestellingen niet veranderen.
5. **Alles-of-niets bij bestellen (BR-001).** Eén databasetransactie: voorraad verlagen met `UPDATE ... WHERE stock >= n` per boek; slaagt een update niet, dan rollback van de hele bestelling.
6. **Kortingscode eenmalig per klant (BR-002)** wordt afgedwongen met een unieke database-constraint op (code, klant), niet alleen in code, zodat gelijktijdige verzoeken niet allebei slagen.
7. **Tijd via een injecteerbare `Clock`**, zodat de 24-uursregel (BR-003) in tests exact te testen is (23:59 en 24:01).
8. **Fouten** worden geretourneerd als RFC 7807 `application/problem+json` met een stabiele `code` (bijvoorbeeld `STOCK_INSUFFICIENT`), zodat tests niet op tekst hoeven te vergelijken.
9. **Verzendkosten**: 3,95 euro bij bestelwaarde van 25,00 euro of minder (na korting), anders 0 (BR-004).
10. **Boeken worden gearchiveerd** (`active = false`), niet verwijderd (BR-011). Gearchiveerde boeken geven 404 in zoeken, detail en winkelwagen voor klanten; bestaande orderregels blijven verwijzen naar het boek.

## 3. Domeinmodel (ERD)

```mermaid
erDiagram
    USER ||--o{ ADDRESS : heeft
    USER ||--o{ ORDER : plaatst
    USER ||--o{ CART_ITEM : heeft
    USER ||--o{ REFRESH_TOKEN : heeft
    CATEGORY ||--o{ BOOK : bevat
    BOOK ||--o{ CART_ITEM : in
    BOOK ||--o{ ORDER_ITEM : in
    ORDER ||--|{ ORDER_ITEM : bevat
    DISCOUNT_CODE ||--o{ ORDER : toegepast_op
    DISCOUNT_CODE ||--o{ DISCOUNT_USAGE : gebruikt
    USER ||--o{ DISCOUNT_USAGE : gebruikt

    USER {
        bigint id PK
        varchar first_name
        varchar last_name
        varchar email UK
        varchar password_hash
        varchar role
        timestamptz created_at
    }
    CATEGORY {
        bigint id PK
        varchar name
        varchar slug UK
    }
    BOOK {
        bigint id PK
        varchar isbn UK
        varchar title
        varchar author
        text description
        numeric price
        int stock
        bigint category_id FK
        boolean active
    }
    ADDRESS {
        bigint id PK
        bigint user_id FK
        varchar street
        varchar city
        varchar postal_code
        varchar country
    }
    CART_ITEM {
        bigint id PK
        bigint user_id FK
        bigint book_id FK
        int quantity
    }
    ORDER {
        bigint id PK
        bigint user_id FK
        varchar status
        numeric subtotal
        numeric discount_amount
        numeric shipping_cost
        numeric vat_amount
        numeric total_amount
        bigint discount_code_id FK
        varchar payment_method
        timestamptz created_at
        timestamptz shipped_at
        timestamptz cancelled_at
    }
    ORDER_ITEM {
        bigint id PK
        bigint order_id FK
        bigint book_id FK
        int quantity
        numeric unit_price
    }
    DISCOUNT_CODE {
        bigint id PK
        varchar code UK
        int percentage
        int max_uses
        int used_count
        date valid_until
    }
    DISCOUNT_USAGE {
        bigint id PK
        bigint discount_code_id FK
        bigint user_id FK
    }
    REFRESH_TOKEN {
        bigint id PK
        bigint user_id FK
        varchar token_hash UK
        timestamptz expires_at
    }
```

Verschillen met de kernentiteiten in het plan: `CART_ITEM`, `DISCOUNT_USAGE` en `REFRESH_TOKEN` zijn toegevoegd, `ORDER` kreeg de bedragsvelden, `DISCOUNT_CODE` kreeg `valid_until`. Het afleveradres van een bestelling wordt als snapshot in de bestelling opgeslagen (zie schema).

## 4. Databaseschema (Flyway `V1__init.sql`)

```sql
CREATE TABLE users (
  id BIGSERIAL PRIMARY KEY,
  first_name VARCHAR(50) NOT NULL,
  last_name VARCHAR(50) NOT NULL,
  email VARCHAR(255) NOT NULL,
  password_hash VARCHAR(100) NOT NULL,
  role VARCHAR(10) NOT NULL CHECK (role IN ('CUSTOMER','ADMIN')),
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE UNIQUE INDEX uq_users_email ON users (lower(email));          -- BR-009

CREATE TABLE categories (
  id BIGSERIAL PRIMARY KEY,
  name VARCHAR(100) NOT NULL,
  slug VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE books (
  id BIGSERIAL PRIMARY KEY,
  isbn VARCHAR(13) NOT NULL UNIQUE,
  title VARCHAR(200) NOT NULL,
  author VARCHAR(200) NOT NULL,
  description TEXT,
  price NUMERIC(10,2) NOT NULL CHECK (price > 0),
  stock INT NOT NULL CHECK (stock >= 0),                              -- BR-001
  category_id BIGINT NOT NULL REFERENCES categories(id),
  active BOOLEAN NOT NULL DEFAULT TRUE                                -- BR-011
);
CREATE INDEX ix_books_title ON books (lower(title));
CREATE INDEX ix_books_author ON books (lower(author));
CREATE INDEX ix_books_category_price ON books (category_id, price);

CREATE TABLE addresses (
  id BIGSERIAL PRIMARY KEY,
  user_id BIGINT NOT NULL REFERENCES users(id),
  street VARCHAR(100) NOT NULL,
  city VARCHAR(50) NOT NULL,
  postal_code VARCHAR(10) NOT NULL,
  country VARCHAR(2) NOT NULL DEFAULT 'NL'
);

CREATE TABLE cart_items (
  id BIGSERIAL PRIMARY KEY,
  user_id BIGINT NOT NULL REFERENCES users(id),
  book_id BIGINT NOT NULL REFERENCES books(id),
  quantity INT NOT NULL CHECK (quantity BETWEEN 1 AND 10),            -- BR-006
  UNIQUE (user_id, book_id)
);

CREATE TABLE discount_codes (
  id BIGSERIAL PRIMARY KEY,
  code VARCHAR(30) NOT NULL UNIQUE,
  percentage INT NOT NULL CHECK (percentage BETWEEN 1 AND 100),
  max_uses INT NOT NULL CHECK (max_uses > 0),
  used_count INT NOT NULL DEFAULT 0 CHECK (used_count <= max_uses),
  valid_until DATE
);

CREATE TABLE discount_usages (
  id BIGSERIAL PRIMARY KEY,
  discount_code_id BIGINT NOT NULL REFERENCES discount_codes(id),
  user_id BIGINT NOT NULL REFERENCES users(id),
  UNIQUE (discount_code_id, user_id)                                  -- BR-002
);

CREATE TABLE orders (
  id BIGSERIAL PRIMARY KEY,
  user_id BIGINT NOT NULL REFERENCES users(id),
  status VARCHAR(12) NOT NULL CHECK (status IN ('PLACED','SHIPPED','CANCELLED')),
  subtotal NUMERIC(10,2) NOT NULL,
  discount_amount NUMERIC(10,2) NOT NULL DEFAULT 0,
  shipping_cost NUMERIC(10,2) NOT NULL,
  vat_amount NUMERIC(10,2) NOT NULL,
  total_amount NUMERIC(10,2) NOT NULL,
  discount_code_id BIGINT REFERENCES discount_codes(id),
  payment_method VARCHAR(10) NOT NULL CHECK (payment_method IN ('IDEAL','CREDITCARD','PAYPAL')),
  ship_street VARCHAR(100) NOT NULL,
  ship_city VARCHAR(50) NOT NULL,
  ship_postal_code VARCHAR(10) NOT NULL,
  ship_country VARCHAR(2) NOT NULL,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  shipped_at TIMESTAMPTZ,
  cancelled_at TIMESTAMPTZ
);
CREATE INDEX ix_orders_user_created ON orders (user_id, created_at DESC);
CREATE INDEX ix_orders_status ON orders (status);

CREATE TABLE order_items (
  id BIGSERIAL PRIMARY KEY,
  order_id BIGINT NOT NULL REFERENCES orders(id),
  book_id BIGINT NOT NULL REFERENCES books(id),
  quantity INT NOT NULL CHECK (quantity BETWEEN 1 AND 10),
  unit_price NUMERIC(10,2) NOT NULL
);

CREATE TABLE refresh_tokens (
  id BIGSERIAL PRIMARY KEY,
  user_id BIGINT NOT NULL REFERENCES users(id),
  token_hash VARCHAR(64) NOT NULL UNIQUE,
  expires_at TIMESTAMPTZ NOT NULL
);
```

## 5. API-ontwerp

Basis-URL `/api`. Alle bodies zijn JSON. Het volledige contract met schema's staat in `openapi.yaml`; de Swagger UI draait via springdoc op `/swagger-ui.html`.

| Methode | Endpoint | Omschrijving | Rol | User story |
|---|---|---|---|---|
| POST | /api/auth/register | Registreren | Publiek | US-001 |
| POST | /api/auth/login | Inloggen, geeft access en refresh token | Publiek | US-008 |
| POST | /api/auth/refresh | Nieuw access token via refresh token | Publiek | US-008 |
| POST | /api/auth/logout | Refresh token intrekken | Klant, Admin | US-008 |
| GET | /api/books | Zoeken met `q`, `categoryId`, `minPrice`, `maxPrice`, `page`, `size`; admin kan `includeArchived=true` meegeven | Publiek | US-002 |
| GET | /api/books/{id} | Boekdetail | Publiek | US-002, US-003 |
| GET | /api/categories | Categorielijst | Publiek | US-002 |
| POST | /api/books | Boek toevoegen | Admin | US-006 |
| PUT | /api/books/{id} | Boek bijwerken (incl. voorraad) | Admin | US-006 |
| DELETE | /api/books/{id} | Boek archiveren (soft delete, BR-011) | Admin | US-006 |
| GET | /api/cart | Winkelwagen ophalen | Klant | US-003 |
| POST | /api/cart/items | Artikel toevoegen | Klant | US-003 |
| PATCH | /api/cart/items/{id} | Aantal wijzigen | Klant | US-003 |
| DELETE | /api/cart/items/{id} | Artikel verwijderen | Klant | US-003 |
| POST | /api/cart/merge | Bezoekerswagen samenvoegen na inloggen | Klant | US-003 |
| POST | /api/discount-codes/validate | Kortingscode controleren | Klant | US-007 |
| GET | /api/addresses | Opgeslagen adressen | Klant | US-004 |
| POST | /api/orders | Bestelling plaatsen | Klant | US-004 |
| GET | /api/orders | Mijn bestellingen | Klant | US-009 |
| GET | /api/orders/{id} | Besteldetail (alleen eigen) | Klant | US-009 |
| POST | /api/orders/{id}/cancel | Bestelling annuleren | Klant | US-005 |
| GET | /api/admin/orders | Alle bestellingen, filter op status | Admin | US-010 |
| PATCH | /api/admin/orders/{id}/status | Status op SHIPPED zetten | Admin | US-010 |
| GET | /api/recommendations | Aanbevelingen (fase 6) | Klant | US-011 |

Toevoegingen ten opzichte van het plan: refresh, logout, categories, cart merge en PATCH op cart items, discount validate, addresses, de admin-statuswijziging en recommendations.

### Foutcodes

| HTTP | `code` | Wanneer |
|---|---|---|
| 400 | `VALIDATION_ERROR` | Ongeldige invoer (met lijst velden) |
| 400 | `PASSWORD_TOO_WEAK` | BR-008 |
| 401 | `UNAUTHENTICATED` | Geen of verlopen token |
| 403 | `FORBIDDEN` | Verkeerde rol, ook BR-007 (admin bestelt) |
| 404 | `NOT_FOUND` | Onbekend of niet-eigen resource |
| 409 | `EMAIL_TAKEN` | BR-009 |
| 409 | `QUANTITY_LIMIT_EXCEEDED` | BR-006 |
| 409 | `STOCK_INSUFFICIENT` | BR-001 (met boek en beschikbare voorraad) |
| 409 | `CANCELLATION_NOT_ALLOWED` | BR-003 (termijn of status) |
| 422 | `DISCOUNT_INVALID` | BR-002: onbekend, verlopen, al gebruikt |

Een klant die de bestelling van een ander opvraagt krijgt 404 (niet 403), om het bestaan niet te verraden.

### Berekening van een bestelling

1. Subtotaal = som van `unit_price * quantity`.
2. Korting = subtotaal * percentage / 100, afgerond op 2 decimalen (BR-002).
3. Bestelwaarde = subtotaal minus korting.
4. Verzendkosten = 0 als bestelwaarde > 25,00, anders 3,95 (BR-004).
5. Totaal = bestelwaarde + verzendkosten.
6. BTW-bedrag = totaal * 21 / 121, afgerond op 2 decimalen (BR-005).

## 6. Security design

### 6.1 Authenticatie

```mermaid
sequenceDiagram
    participant FE as Angular
    participant BE as Spring Boot
    FE->>BE: POST /auth/login (email, wachtwoord)
    BE-->>FE: access token (JWT, 1 uur) + refresh token (7 dagen)
    FE->>BE: GET /orders  Authorization: Bearer access
    BE-->>FE: 200
    Note over FE,BE: access verlopen
    FE->>BE: POST /auth/refresh (refresh token)
    BE-->>FE: nieuw access token
```

- JWT bevat `sub` (gebruikers-ID), `role`, `iat`, `exp`. Ondertekend met HS256 en een geheim uit omgevingsvariabele (nooit in de repo).
- Refresh tokens zijn willekeurige waarden; alleen de SHA-256-hash staat in de database. Bij refresh wordt het oude token ingetrokken en een nieuw uitgegeven (rotatie).
- Wachtwoorden worden gehasht met BCrypt (kostfactor 10 of hoger).

### 6.2 Autorisatie

| Pad | Toegang |
|---|---|
| `/api/auth/**`, `GET /api/books/**`, `GET /api/categories` | Publiek |
| `POST/PUT/DELETE /api/books/**`, `/api/admin/**` | Rol ADMIN |
| `/api/cart/**`, `/api/orders/**`, `/api/addresses`, `/api/discount-codes/**`, `/api/recommendations` | Rol CUSTOMER |

Rolcontrole gebeurt in de Spring Security filter chain en aanvullend met `@PreAuthorize` op servicemethoden. Eigendomscontrole (klant ziet alleen eigen bestellingen) zit in de service, niet in de controller.

### 6.3 Overige maatregelen

- CORS: alleen de oorsprong van de frontend (`http://localhost:4200` lokaal).
- HTTPS in alle niet-lokale omgevingen.
- Algemene loginmelding en een beperking op mislukte pogingen (bijvoorbeeld 5 per 15 minuten per e-mailadres).
- Geen persoonsgegevens of tokens in logs.
- Agent-naar-service verkeer (fase 6) gebruikt een API-key in de header `X-API-Key`, apart van gebruikers-JWT's.

## 7. Integratiepunten

| Integratie | Protocol | Details |
|---|---|---|
| E-mail | SMTP naar MailHog (poort 1025) | Registratie-, bestel- en annuleringsmail; inspectie via MailHog UI op 8025 |
| AI-service (fase 6) | REST (fase 6a), MCP later (fase 6b) | Backend roept `/recommendations` aan; agents roepen de backend eerst aan via REST, later ook via MCP-tools `search_books`, `get_order`, `get_user_history` |
| LLM-API (fase 6) | HTTPS | Sleutels via omgevingsvariabelen |
| Betaling | Gemockt | Interface `PaymentGateway` met een mock-implementatie die in tests succes of falen kan simuleren |

## 8. Performance-eisen

| Eis | Doel | Maatregel |
|---|---|---|
| Zoeken (NFR-01) | binnen 2 s bij 10.000 boeken | Indexen op titel, auteur, categorie en prijs; paginering (standaard 20) |
| API-responses (NFR-02) | p95 onder 500 ms | Geen N+1-queries (fetch joins), paginering, connection pool |
| Gelijktijdige bestellingen | Geen oververkoop | Atomaire voorraadupdate in transactie (zie ontwerpbeslissing 5) |

Een eenvoudige belastingtest (bijvoorbeeld 50 gelijktijdige gebruikers) hoort bij de teststrategie.

## 9. Teststrategie-haakjes (voor het volgende document)

- `Clock` en `PaymentGateway` zijn injecteerbaar, dus tijd en betaling zijn in tests te sturen.
- Foutcodes zijn stabiel en in tests te asserten.
- Testdata kan via een niet-productie seed-endpoint of Flyway-testmigraties (`R__testdata.sql` alleen in profiel `test`).
- Swagger/OpenAPI dient als bron voor schemavalidatie in REST Assured.

## 10. Openstaande punten

1. ~~Verwijderbaarheid van boeken~~ Besloten: soft delete, zie BR-011.
2. ~~REST of MCP voor de AI-service~~ Besloten: eerst REST (fase 6a), MCP daarna (fase 6b).
3. Het versleutelen van het JWT-geheim en de wachtwoorden van de database vragen een aparte afspraak voor CI (GitHub Secrets).
