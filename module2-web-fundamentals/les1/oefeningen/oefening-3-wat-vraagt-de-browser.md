# Oefening 3: Wat vraagt de browser eigenlijk?

> ± 30 minuten · individueel · je hebt `tiny_server.py` nodig (staat bij deze oefening)

Je hebt tot nu toe naar pagina's gekeken. Nu ga je kijken naar **de vraag die de browser
stelt** vóór hij een pagina kan tonen. Dat is het onderwerp van les 6 en 7, en vanavond doen
we het gewoon al eens.

---

## Stap 1: De server starten

Open een terminal in de map waar `tiny_server.py` staat en start:

```bash
uv run python tiny_server.py
```

Er staat `Server draait op http://127.0.0.1:8080/`. Laat die terminal open: daar komt alle
uitvoer in. Open dan in je browser `http://127.0.0.1:8080/`.

## Stap 2: Kijken wat er in de terminal verschijnt

Er verschijnt een blok met de vraag van de browser. Kopieer het naar een tekstbestand en
beantwoord deze vragen:

| Vraag | Jouw antwoord |
|---|---|
| Welke methode gebruikt de browser? | |
| Welk pad vraagt hij? | |
| Welke header vertelt de server welk *soort* antwoord de browser graag krijgt? | |
| Welke header vertelt de server welke *talen* de gebruiker aankan? | |
| Hoeveel aanvragen zie je in totaal? | |

Die laatste vraag is de verrassing van de oefening. Er komt meer dan één aanvraag binnen,
terwijl je maar één keer op enter hebt geduwd. Kijk goed naar het tweede pad.

## Stap 3: Een pagina die niet bestaat

Ga naar `http://127.0.0.1:8080/weg`. Je krijgt een 404. Ga nu naar
`http://127.0.0.1:8080/bestaat-ook-niet`.

Beide vragen komen in de terminal te staan, en de server antwoordt in beide gevallen met
dezelfde code. Waarom is dat zo? Kijk in de code van `tiny_server.py`, bij de `if`-takken.

## Stap 4: Zelf een pagina toevoegen

Pas de server aan zodat `/contact` een eigen pagina teruggeeft met je naam erin. Je hebt aan
één `elif`-tak genoeg. Herstart de server met Ctrl+C en opnieuw, en controleer in de browser.

## Wat je zou moeten vinden

De browser vraagt met `GET`. Het pad is `/`. De header `Accept` zegt welk soort antwoord hij
wil, `Accept-Language` welke talen hij aankan.

En dan: er zijn **twee** aanvragen. De tweede is `/favicon.ico`, het kleine pictogram naast de
titel in het tabblad. De browser vraagt dat spontaan, voor elke pagina, ook als je het nergens
vermeld hebt. De server kent het niet en antwoordt met 404. Dat is geen fout van jou.

## Klaar en tijd over?

Zet in de terminal bij de tweede aanvraag een `print` die zegt welk pad het is, en kijk of je
uitleg klopt. Zoek daarna op wat een `Referer`-header is, en waarom de tweede aanvraag die wél
heeft en de eerste niet.
