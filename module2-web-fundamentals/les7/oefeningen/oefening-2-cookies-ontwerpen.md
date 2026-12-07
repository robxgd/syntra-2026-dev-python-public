# Oefening 2: Cookies beoordelen

> ± 25 minuten · in duo's · je hebt geen server nodig

Je krijgt vier situaties. Voor elke situatie beslis je welke cookie-instellingen nodig zijn, en
waarom. Dit is het onderdeel dat het dichtst bij de echte wereld staat, en waar de meeste fouten
gemaakt worden.

---

## De instellingen die je kan kiezen

| Instelling | Wat het doet |
|---|---|
| `HttpOnly` | JavaScript kan de cookie niet lezen |
| `Secure` | de cookie gaat alleen over https, nooit over http |
| `SameSite=Strict` | de cookie gaat niet mee als je van een andere site komt |
| `SameSite=Lax` | de cookie gaat mee als je op een link klikt, maar niet bij een formulier van een andere site |
| `SameSite=None` | de cookie gaat altijd mee, en dan is `Secure` verplicht |
| `Max-Age` / `Expires` | hoe lang de cookie blijft bestaan |
| `Path` | voor welke paden de cookie meegaat |

## De vier situaties

**1. Een sessiecookie na inloggen.** De gebruiker logt in, en de server geeft een cookie met een
sessie-id. Zolang die cookie er is, is de gebruiker ingelogd.

| Instelling | Jouw keuze | Waarom |
|---|---|---|
| HttpOnly | | |
| Secure | | |
| SameSite | | |
| Max-Age | | |

**2. Een cookie die de taalkeuze onthoudt.** De gebruiker koos Nederlands in plaats van Frans.

| Instelling | Jouw keuze | Waarom |
|---|---|---|
| HttpOnly | | |
| Secure | | |
| SameSite | | |
| Max-Age | | |

**3. Een cookie die bijhoudt welke advertentie je zag, en die ook op een andere site gelezen
wordt.** (Dit is de cookie waar de GDPR over gaat.)

| Instelling | Jouw keuze | Waarom |
|---|---|---|
| HttpOnly | | |
| Secure | | |
| SameSite | | |
| Max-Age | | |

**4. Een cookie die een formulier-vervolgkeuze onthoudt, en die alleen op `/inschrijven` nodig is.**

| Instelling | Jouw keuze | Waarom |
|---|---|---|
| HttpOnly | | |
| Secure | | |
| SameSite | | |
| Max-Age | | |

## De regel die je moet kunnen uitleggen

Er zijn twee vragen, en in deze volgorde:

1. **Moet een script deze cookie kunnen lezen?** Bijna altijd nee. Als het nee is: `HttpOnly`.
   Alleen als je eigen JavaScript hem écht nodig heeft (bijvoorbeeld om iets in de interface te
   tonen dat je niet in de html kan zetten), laat je `HttpOnly` weg.
2. **Moet deze cookie naar andere sites meegaan?** Bijna altijd nee. Als het nee is: `SameSite=Lax`
   of `Strict`. Alleen als je echt cross-site nodig hebt (een ingebedde betaling, een iframe),
   gebruik je `None` met `Secure`.

En altijd: **`Secure` aan**, tenzij je lokaal aan het testen bent op `http://localhost`.

## Wat je zou moeten vinden

**1. Sessiecookie: de strengste instellingen.**

| Instelling | Keuze | Waarom |
|---|---|---|
| HttpOnly | **aan** | een script heeft het sessie-id nooit nodig, en een gestolen sessie-id is een volledige accountovername |
| Secure | **aan** | over http kan iedereen op het netwerk meekijken |
| SameSite | **Lax** | `Strict` breekt het inloggen via een link in een mail: je komt dan aan op de site zonder cookie, en moet opnieuw inloggen |
| Max-Age | **kort**, bijvoorbeeld 30 minuten, of een sessiecookie | hoe korter, hoe minder schade bij diefstal |

`Lax` tegenover `Strict` is de nuance die bijna niemand kent: met `Strict` werkt een link naar je
site vanuit een mail niet meer zoals verwacht, want de cookie gaat niet mee en de gebruiker lijkt
uitgelogd. `Lax` is de standaard van alle moderne browsers, en dat is met een reden.

**2. Taalkeuze: geen HttpOnly nodig, wel lang.**

| Instelling | Keuze | Waarom |
|---|---|---|
| HttpOnly | **niet nodig** | je eigen JavaScript mag hem lezen, het is geen geheim |
| Secure | **aan** | geen reden om hem onbeveiligd te versturen |
| SameSite | **Lax** | hij hoeft nergens anders te werken |
| Max-Age | **een jaar** | de gebruiker wil niet elke maand opnieuw kiezen |

**3. Advertentiecookie: dit is het probleemgeval.**

| Instelling | Keuze | Waarom |
|---|---|---|
| HttpOnly | **aan** | een advertentiescript hoeft hem niet te lezen, de server doet dat |
| Secure | **aan** | |
| SameSite | **None, met Secure** | hij moet cross-site werken, dat is het hele doel |
| Max-Age | **zo kort als kan** | |

En dan het echte antwoord: **deze cookie mag in de EU alleen met toestemming.** `SameSite=None`
betekent dat de cookie op elke site meegaat waar de advertentiedienst staat. Dat is tracking, en
daarvoor is een geldige toestemming nodig volgens de GDPR en de ePrivacy-richtlijn.

Benoem dit expliciet: de techniek is niet illegaal, het **gebruik** is aan regels gebonden.
Dat is het verschil tussen "kan ik dit bouwen" en "mag ik dit bouwen", en het is precies wat
de examenrubric bedoelt met "kan 1 risico benoemen".

**4. Formulier-cookie: kort en beperkt.**

| Instelling | Keuze | Waarom |
|---|---|---|
| HttpOnly | **aan** | de server leest hem, de pagina hoeft dat niet |
| Secure | **aan** | |
| SameSite | **Lax** | |
| Max-Age | **kort**, enkele minuten | een halffertig formulier is geen langdurige toestand |
| Path | **`/inschrijven`** | beperk waar hij meegaat |

Die `Path` is de vergeten instelling. Zonder `Path` gaat de cookie naar **elk** pad op je domein,
ook naar je api en je statische bestanden. Met `Path=/inschrijven` gaat hij alleen daarheen, en is
de schade bij een lek kleiner.

## Klaar en tijd over?

Zoek op wat `__Host-` en `__Secure-` als prefix voor een cookienaam doen. Het is een manier om een
cookie-instelling af te dwingen die je niet kan omzeilen, en het is één woord voor de naam.
