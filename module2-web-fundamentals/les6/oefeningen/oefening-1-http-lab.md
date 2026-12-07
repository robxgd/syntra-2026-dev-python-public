# Oefening 1: Zelf HTTP-lab draaien

> ± 35 minuten · individueel · je hebt `http_lab.py` nodig

Je gaat kijken naar wat er écht over de lijn gaat. Geen schema's uit een boek: een eigen server,
en een terminal die alles toont.

Je hebt geen account nodig en er gaat niets naar het internet. Alles blijft op je eigen laptop.

---

## Stap 1: De server starten

Open een terminal in de map waar `http_lab.py` staat, en start:

```bash
uv run python http_lab.py
```

Er staat `HTTP-lab draait op http://127.0.0.1:8095/`. Laat die terminal open. **Daar komt de
hele oefening in te staan**, dus zet het venster breed genoeg.

Open dan in je browser: `http://127.0.0.1:8095/`

## Stap 2: Zes knoppen, zes soorten antwoorden

Klik ze één per keer aan. Kijk telkens naar je terminal, naar het nummer dat de server terugstuurt,
en naar wat je browser doet.

| # | Ga naar | Statuscode | Wat je ziet in de browser |
|---|---|---|---|
| 1 | `/` | | |
| 2 | `/bestaat-niet` | | |
| 3 | `/verboden` | | |
| 4 | `/kapot` | | |
| 5 | `/oud` | | |
| 6 | `/groet?naam=JouwNaam` | | |

Vul de statuscodes zelf in. Voor je begint: welke denk je dat `403` en `500` betekenen? Schrijf je
gok op.

## Stap 3: GET tegenover POST

Dit is de kern van de oefening. Er staan twee formulieren op de pagina met **hetzelfde veld**,
maar een andere `method`.

1. Vul het **POST**-formulier in en verstuur het. Kijk dan naar het adres in je adresbalk, en
   naar je terminal.
2. Ga terug, en doe hetzelfde met het **GET**-formulier.

Vul deze tabel in:

| | GET | POST |
|---|---|---|
| Staat je naam in de adresbalk? | | |
| Staat je naam in het pad van de aanvraag? | | |
| Staat je naam in de body? | | |
| Wat is het `Content-Length` als je "Rob" invult? | | |

Je gaat één verschil vinden dat er direct uitspringt, en één dat je alleen in de terminal ziet.

## Stap 4: Hetzelfde met curl

Open een **tweede** terminal. `curl` is een programma dat een aanvraag doet en het antwoord toont,
zonder browser.

```bash
curl -i http://127.0.0.1:8095/
```

Met `-i` zie je ook de **response-headers**. Dat zijn precies de headers die je in de browser
alleen in het Network-paneel ziet.

```bash
curl -i http://127.0.0.1:8095/oud
curl -i -X POST -d "naam=Rob" http://127.0.0.1:8095/groet
```

Bij de tweede zie je de `Location: /`-header. Dat is een doorverwijzing: de server zegt niet "hier
is de pagina", hij zegt "de pagina staat daar, ga zelf kijken".

## Stap 5: Zelf een statuscode toevoegen

Pas `http_lab.py` aan zodat `/geheim` een **401** teruggeeft met de tekst "Je moet eerst
inloggen". Herstart de server (Ctrl+C, dan opnieuw), en test.

Het verschil tussen 401 en 403, daar komt les 7 op terug:

| Code | Betekenis |
|---|---|
| 401 | ik weet niet wie je bent, log eerst in |
| 403 | ik weet wie je bent, en je mag het niet |

## Wat je zou moeten vinden

De statuscodes:

| Pad | Code | Betekenis |
|---|---|---|
| `/` | **200** | OK |
| `/bestaat-niet` | **404** | niet gevonden |
| `/verboden` | **403** | verboden |
| `/kapot` | **500** | fout aan de kant van de server |
| `/oud` | **302** | gevonden, maar ergens anders |
| `/groet?naam=...` | **200** | OK |

Bij `500` staat er in je terminal een echte `ZeroDivisionError`. Dat is met opzet: het is de
soort fout die een server elke dag maakt. Het verschil met een `404` is belangrijk: bij een 404
is de aanvraag verkeerd, bij een 500 is de server kapot en kan de gebruiker er niets aan doen.

En het GET/POST-verschil:

| | GET | POST |
|---|---|---|
| Naam in de adresbalk | **ja**, `?naam=Rob` | **nee** |
| Naam in het pad | **ja** | nee |
| Naam in de body | nee | **ja**, `naam=Rob` |
| `Content-Length` bij "Rob" | geen | **8** |

Bij "Rob uit de browser" wordt de body `naam=Rob+uit+de+browser`: **23 bytes**, en de spaties
worden `+`. Dat is URL-codering, en dat is de reden dat je nooit zelf een query string in elkaar
mag knutselen.

## Klaar en tijd over?

Start de server, open de browser op `http://127.0.0.1:8095/`, en open het **Network**-paneel
(F12, tab Network) voor je iets klikt. Herlaad de pagina. Je ziet nu elke aanvraag die de browser
doet, met de statuscode, de headers en de tijd. Dat paneel is vanaf les 7 je belangrijkste
gereedschap, samen met het Elements-paneel.
