# Oefening 3: Caching meten in een echte site

> ± 25 minuten · individueel · je hebt alleen een browser nodig

Je gaat meten hoeveel aanvragen een tweede bezoek aan een website bespaart. Dat is geen theorie:
je ziet het in het Network-paneel en in de laadtijd.

---

## Stap 1: Meten zonder cache

Open een website naar keuze (bijvoorbeeld een nieuwsite, of de site van Syntra). Open de DevTools,
tab **Network**, en **vink "Disable cache"** aan. Herlaad de pagina.

Vul in:

| Vraag | Antwoord |
|---|---|
| Aantal aanvragen | |
| Totale grootte | |
| Laadtijd | |

## Stap 2: Meten met cache

Vink **"Disable cache"** uit. Herlaad de pagina opnieuw, en daarna nog een keer.

Vul in, voor de derde keer:

| Vraag | Antwoord |
|---|---|
| Aantal aanvragen | |
| Hoeveel kwamen uit de cache? | |
| Totale grootte die over de lijn ging | |
| Laadtijd | |

De kolom **Size** vertelt je per bestand of het uit de cache kwam: `(disk cache)`,
`(memory cache)`, of een aantal kB.

## Stap 3: Uitzoeken welke bestanden cachebaar zijn

Klik een bestand aan dat uit de cache kwam, en kijk bij de **responseheaders** naar
`Cache-Control`.

| Vraag | Antwoord |
|---|---|
| Welke bestanden kwamen uit de cache? | |
| Welke `Cache-Control` hadden ze? | |
| Welke bestanden kwamen **niet** uit de cache, en waarom? | |

Meestal is het patroon: de html komt nooit uit de cache (of wordt altijd opnieuw gecontroleerd), en
de stylesheets, lettertypes en afbeeldingen wel.

## Wat je zou moeten vinden

Het patroon dat je bij bijna elke site ziet:

| Soort bestand | Cache-Control | Waarom |
|---|---|---|
| de html-pagina | `no-cache` of kort | de inhoud verandert, je wil geen oude nieuwsberichten |
| stylesheets, scripts | `max-age=31536000` met een hash in de naam | de inhoud verandert nooit onder dezelfde naam |
| afbeeldingen, lettertypes | `max-age=31536000` | idem |
| api-antwoorden | `no-store` of kort | dat zijn persoonlijke gegevens |

Die combinatie is de standaardaanpak, en de reden dat je vaak bestanden ziet zoals
`stijl.a3f9c1.css`. Die rare letters zijn een **hash van de inhoud**: verandert het bestand, dan
verandert de naam, en dan is het voor de browser een nieuw bestand dat hij nog niet heeft. Zo kan
je iets een jaar laten cachen zonder dat gebruikers een oude versie blijven zien.

## De getallen die je moet kunnen noemen

Uit de echte meting op de lab-server:

| Situatie | Aanvragen bij de server | `transferSize` |
|---|---|---|
| `Cache-Control: no-store` | elke keer | volledige grootte |
| `Cache-Control: max-age=31536000`, tweede keer | **nul** | **0** |

`transferSize: 0` is het bewijs dat er niets over de lijn ging. De browser heeft het antwoord uit
zijn eigen opslag gehaald, en de server heeft niets gedaan.

## Waarom dit ertoe doet

Twee redenen, en de tweede is de belangrijkste:

1. **Snelheid.** Een pagina die uit de cache komt, is er in milliseconden in plaats van seconden.
2. **Kosten en belasting.** Bij een miljoen bezoekers is het verschil tussen "elk bezoek vraagt
   alles opnieuw" en "elk tweede bezoek vraagt bijna niets" het verschil tussen een server die het
   aankan en een server die omvalt.

En de keerzijde, die je op het examen moet kunnen benoemen: **een verkeerd gecachte pagina is een
gebruiker die een oude versie ziet en denkt dat je site stuk is.** Daarom is `no-cache` op je html
geen slecht idee, en `immutable` alleen voor bestanden met een hash in de naam.

## Klaar en tijd over?

Zoek de `ETag`-header op een pagina. Dat is een vingerafdruk van de inhoud: de browser stuurt hem
terug bij de volgende aanvraag, en de server antwoordt met een **304 Not Modified** als er niets
veranderd is. Dan gaat er geen body over de lijn, enkel de bevestiging dat de kopie nog klopt.
