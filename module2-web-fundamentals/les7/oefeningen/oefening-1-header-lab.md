# Oefening 1: Headers, cookies en caching in het echt

> ± 40 minuten · individueel · je hebt `header_lab.py` nodig

Je gaat de drie dingen van vanavond één per keer uitlokken, en telkens kijken wat er in je
terminal en in je browser verandert. Alles blijft op je eigen laptop.

---

## Stap 1: Starten

Open een terminal in de map met `header_lab.py`:

```bash
uv run python header_lab.py
```

Er staat `Header-lab draait op http://127.0.0.1:8096/`. Laat de terminal open en zet hem breed,
want **alles komt daar in te staan**. Open dan `http://127.0.0.1:8096/` in je browser, met het
Network-paneel al open.

## Deel A: Headers lezen

| # | Ga naar | Wat je moet vinden |
|---|---|---|
| 1 | `/taal` | welke talen je browser meestuurt, en wat `q=` betekent |
| 2 | `/wie-ben-ik` | je eigen `User-Agent` |
| 3 | `/eigen-header` | de header `X-Lab-Versie` in het Network-paneel |

Beantwoord:

| Vraag | Antwoord |
|---|---|
| Welke talen stuurde jouw browser mee, in welke volgorde? | |
| Wat staat er in jouw `User-Agent` over je besturingssysteem? | |
| Waar vond je `X-Lab-Versie`: bij de aanvraagheaders of bij de responseheaders? | |

Bij de laatste: een header die de **server** meestuurt, staat bij de response. Een header die
**jij** meestuurt, staat bij de request. Ze staan in hetzelfde tabblad, boven en onder elkaar.

## Deel B: Cookies

Dit is het deel waar je iets gaat zien dat je nog niet wist.

1. Ga naar `/cookie/zet`. De server stuurt `Set-Cookie: lab_bezoek=1`.
2. Ga naar `/cookie/lees`. Kijk in je terminal: de browser stuurde de cookie **vanzelf** mee.
3. Open de console en typ `document.cookie`.
4. Ga naar `/cookie/http-only`.
5. Typ opnieuw `document.cookie` in de console.

Vul in:

| Vraag | Antwoord |
|---|---|
| Stond er iets in `document.cookie` na stap 1? | |
| Stuurde de browser de cookie mee zonder dat jij iets deed? | |
| Zag je `lab_geheim` in `document.cookie`? | |
| Stond `lab_geheim` wél in je terminal bij de aanvraagheaders? | |

Dat laatste is het punt van de oefening: **de browser stuurt de cookie mee, maar JavaScript kan
hem niet lezen.** Dat is wat `HttpOnly` doet, en het is de belangrijkste cookie-instelling die er
bestaat. Een gestolen cookie is genoeg om je sessie over te nemen; `HttpOnly` zorgt dat een script
hem niet kan stelen.

## Deel C: Caching

1. Ga naar `/cache/geen`. Herlaad drie keer. Elke keer staat er een nieuwe aanvraag in je terminal.
2. Ga naar `/cache/lang`. Herlaad drie keer. Kijk naar je terminal, en naar de kolom **Size** in
   het Network-paneel.

| Vraag | Antwoord |
|---|---|
| Hoeveel aanvragen zag je bij `/cache/geen` in je terminal? | |
| Hoeveel bij `/cache/lang`? | |
| Wat staat er in de kolom Size bij de tweede keer `/cache/lang`? | |

Bij `/cache/lang` staat er de tweede keer `(memory cache)` of `(disk cache)`, en **je terminal
blijft stil**. De aanvraag is nooit bij de server geweest. Dat is caching: de browser heeft het
antwoord bewaard omdat de server zei dat het mocht.

Let op de valkuil: zodra je een **andere URL** opvraagt (met `?iets=erachter`), is het een andere
aanvraag en gaat hij opnieuw naar de server. De cache werkt per volledige URL.

## Wat je zou moeten vinden

**Deel A.** Je `Accept-Language` zag er ongeveer zo uit: `en-US,en;q=0.9` of `nl-BE,nl;q=0.9`.
De `q` is een gewicht: hoe hoger, hoe liever. De server mag daarmee beslissen in welke taal hij
antwoordt.

Je `User-Agent` bevat je browser, je versie en je besturingssysteem. En de belangrijke nuance: dat
is wat je browser **zegt** dat hij is. Het is geen bewijs, en elke aanvraag kan het verzinnen.

**Deel B.** Na `/cookie/zet` staat er `lab_bezoek=1` in `document.cookie`. De browser stuurt hem
daarna bij elke aanvraag naar die site mee, zonder dat iemand dat vraagt. Na `/cookie/http-only`
staat er **nog steeds alleen** `lab_bezoek=1`: `lab_geheim` is onzichtbaar voor JavaScript, maar
je ziet hem wel in je terminal bij de aanvraagheaders.

Dat is precies de bedoeling: de browser mag hem meesturen, een script mag hem niet lezen.

**Deel C.** Bij `/cache/geen` zie je drie aanvragen. Bij `/cache/lang` zie je er **één**, en daarna
niets meer in je terminal. In het Network-paneel staat bij de tweede en derde keer
`(memory cache)` of `(disk cache)` in de kolom Size.

De getallen uit de echte meting: een gecachte aanvraag heeft `transferSize: 0`. Er ging niets over
de lijn, en de server heeft niets gedaan.

## Klaar en tijd over?

Open een echte website en kijk in het Network-paneel welke bestanden uit de cache komen. Bij bijna
elke site staan de stylesheets, de lettertypes en de logo's op `(disk cache)` na de eerste
laadsessie. Dat is de hele reden dat een tweede bezoek aan een site veel sneller is dan het
eerste.
