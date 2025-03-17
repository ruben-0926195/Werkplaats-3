# 1E2 x Stichting Accessibility
## Teamleden
- [Errol](https://github.com/Errol-0950548)
- [Kevin](https://github.com/Kevin-1111102)
- [Ruben](https://github.com/ruben-0926195)
- [Thomas](https://github.com/thomas-2402548)

## Projectbeschrijving

Dit project is een webapplicatie die bestaat uit drie componenten:

#### Component voor ervaringsdeskundigen
- Ervaringsdeskundigen krijgen een overzicht van zowel onderzoeken (op basis van voorkeuren en overige filters) als aanmeldingen.  
- Ervaringsdeskundigen kunnen meer informatie verkrijgen over een onderzoek door de onderzoeksdetails in te zien.  
- Ervaringsdeskundigen kunnen zich eenvoudig aan- en afmelden voor onderzoeken.  
- Ervaringsdeskundigen kunnen hun eigen gegevens inzien en aanpassen.

#### Component voor beheerders
- Beheerders krijgen een overzicht van nieuwe onderzoeken, ervaringsdeskundigen, organisaties en aanmeldingen (ervaringsdeskundigen die zich hebben aangemeld voor deelname aan een onderzoek).
- Beheerders kunnen de details van alle nieuwe onderzoeken inzien.
- Beheerders kunnen de details van alle nieuwe ervaringsdeskundigen inzien.
- Beheerders kunnen de details van alle nieuwe organisaties inzien.
- Beheerders kunnen de details van alle nieuwe aanmeldingen inzien.

#### Component voor organisaties
- Organisaties krijgen een overzicht van al hun onderzoeken.  
- Organisaties kunnen de details van hun eigen onderzoeken inzien en deze beperkt aanpassen.

#### REST API
- Ons project functioneert ook als een REST API, waarmee verschillende CRUD-functionaliteiten beschikbaar zijn, mits de gebruiker beschikt over de juiste rechten.

## Functionaliteiten

E-mails verzenden
De applicatie bevat een `send_email` functie waarmee e-mails worden verzonden via MailerSend als:
- `Status van account veranderd`
- `Status van onderzoek veranderd`
- `Status van aanmelding op onderzoek veranderd`
***Let op: Zorg ervoor dat meegeleverde .env bestand in de `wp3-2025-rest-1e2` folder is geplaatst***

## Instructies

Volg de onderstaande stappen om deze applicatie correct in te stellen:

### 1. Maak een virtual environment aan:

Zorg ervoor dat je Python geïnstalleerd hebt. We raden versie 3.11 of 3.12 aan. Maak een Virtual Environment aan met dit command:

```bash
python -m venv venv
```

### 2. Activeer de virtual environment
Afhankelijk van je besturingssysteem voer je een van de onderstaande commands uit:

**Windows:**
```bash
venv\Scripts\activate
```

**MacOS/Linux:**
```bash
source venv/bin/activate
```

### 3. Installeer de vereiste python packages

```bash
pip install -r requirements.txt
```

### 4. Env bestand

Plaats de meegeleverde .env bestand in de `wp3-2025-rest-1e2` folder

### 5. Start de applicatie

Na het installeren van de vereiste python packages kun je de applicatie starten met dit command:

```bash
python src/app.py
```

## API Documentatie

***Let op: Zorg ervoor dat applicatie is gestart.***

* [Swagger Documentatie](http://127.0.0.1:5000/apidocs/)

## Bruno

***Let op: Zorg ervoor dat applicatie is gestart.***

De folder 'api_requests_org' is een Bruno-collectie die meerdere requests bevat met betrekking tot de functionaliteiten van organisaties, inclusief tests.

## Inloggegevens

**Ervaringsdeskundige**\
demo@ervaringsdeskundige.nl\
demo123

**Organisatie**\
demo@organisatie.nl\
demo123

**Admin**\
demo@admin.nl\
demo123

## Bronnen

#### Code

* [Flassger (Swagger)](https://github.com/flasgger/flasgger/tree/master)
* [Swagger Auth](https://swagger.io/docs/specification/v2_0/authentication/authentication/)
* [Swagger v2 Example](https://editor.swagger.io/?url=https://petstore.swagger.io/v2/swagger.yaml)
* [Flask-JWT](https://flask-jwt-extended.readthedocs.io/en/stable/)
* [JWT in Cookies](https://flask-jwt-extended.readthedocs.io/en/3.0.0_release/tokens_in_cookies/)
* [Faker (mock_data)](https://faker.readthedocs.io/en/master/index.html)
* [Bruno (testing api-endpoints)](https://docs.usebruno.com/testing/tests/introduction)

#### Fonts

* [Montserrat](https://fonts.google.com/specimen/Montserrat) [©️](https://fonts.google.com/specimen/Montserrat/license)
* [Mulish](https://fonts.google.com/specimen/Mulish) [©️](https://fonts.google.com/specimen/Mulish/license)

#### Afbeeldingen

* [Accessibility logo](https://www.accessibility.nl/themes/sa/images/logo.svg)
* [Accessibility icon](https://www.accessibility.nl/themes/sa/favicon/apple-touch-icon.png)
* [Woman sitting at table](https://unsplash.com/photos/woman-sitting-in-front-of-brown-wooden-table-NoRsyXmHGpI)[©️](https://unsplash.com/license)
* [Man and woman in wheelchair holding hands](https://www.pexels.com/photo/a-man-and-woman-sitting-on-the-wheelchair-8542190/)[©️](https://www.pexels.com/license/)
