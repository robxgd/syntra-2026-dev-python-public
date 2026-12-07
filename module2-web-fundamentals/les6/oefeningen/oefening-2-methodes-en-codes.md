# Oefening 2: Methodes en statuscodes koppelen

> ± 30 minuten · in duo's · je hebt geen server nodig

Papieren oefening, en bewust saai: op het examen wordt gevraagd om methodes en statuscodes
**correct uit te leggen** in een gebruikerscontext. Dat lukt alleen als je ze uit je hoofd kent.

---

## Deel A: Welke methode?

Voor elke situatie: `GET`, `POST`, `PUT`, `PATCH` of `DELETE`. Soms zijn er twee verdedigbaar, en
dan schrijf je op waarom je kiest.

| # | Situatie | Methode |
|---|---|---|
| 1 | Je typt een adres in en wil de pagina zien | |
| 2 | Je verstuurt een inschrijfformulier | |
| 3 | Je wil een artikel van een blog verwijderen | |
| 4 | Je past alleen de titel van een artikel aan | |
| 5 | Je vervangt een heel artikel door een nieuwe versie | |
| 6 | Je zoekt op een website naar "zuurdesem" | |
| 7 | Je klikt op "opnieuw versturen" bij een bestelling | |

De vuistregel: **`GET` haalt iets op en verandert niets. De rest verandert iets.** En: als je een
`GET` twee keer doet, mag het resultaat niet anders zijn dan wanneer je hem één keer doet. Dat
heet idempotent, en het is de reden dat je nooit een bestelling plaatst met een `GET`.

## Deel B: Welke statuscode?

Voor elke situatie: de code, en één zin uitleg in gewone taal.

| # | Situatie | Code |
|---|---|---|
| 1 | De pagina bestaat en je krijgt hem | |
| 2 | Je typt een adres dat niet bestaat | |
| 3 | Een pagina is verhuisd en de server stuurt je door | |
| 4 | Je bent niet ingelogd en de pagina vereist dat | |
| 5 | Je bent ingelogd als cursist en probeert de adminpagina te openen | |
| 6 | Je formulier is verstuurd en er is iets aangemaakt | |
| 7 | De server heeft een fout in zijn eigen code | |
| 8 | De server is tijdelijk overbelast | |
| 9 | Je verstuurt een formulier met een methode die hier niet mag | |

## Deel C: Vertaal naar de gebruiker

Dit is het deel dat op het examen punten oplevert. Voor elke code: wat **hoort de gebruiker**
volgens jou te zien? Niet de code, maar de boodschap.

| Code | Wat de gebruiker ziet |
|---|---|
| 404 | |
| 403 | |
| 500 | |

Denk aan de regel uit les 5: een foutmelding is niet enkel een nummer. Een gebruiker die een 500
ziet, moet weten dat het niet aan hem ligt. Een gebruiker die een 403 ziet, moet weten dat hij
iets kan doen (inloggen met een ander account), en een gebruiker die een 404 ziet moet weten of
hij zich vergist heeft of dat de inhoud weg is.

## Wat je zou moeten vinden

**Deel A.**

| # | Methode | Waarom |
|---|---|---|
| 1 | `GET` | ophalen, niets veranderen |
| 2 | `POST` | er wordt iets aangemaakt |
| 3 | `DELETE` | verwijderen |
| 4 | `PATCH` | een deel aanpassen |
| 5 | `PUT` | het geheel vervangen |
| 6 | `GET` | zoeken verandert niets (het resultaat staat in de query string) |
| 7 | `POST` | er wordt iets aangemaakt, en opnieuw versturen mag geen tweede bestelling maken |

Bij 7 zit de valkuil: "opnieuw versturen" is geen `PUT`. Je maakt een nieuwe bestelling aan, dus
het is een `POST`. Dat je een dubbele bestelling wil vermijden, los je op met iets anders (een
unieke sleutel), niet met een andere methode.

**Deel B.**

| # | Code | Naam |
|---|---|---|
| 1 | **200** | OK |
| 2 | **404** | Not Found |
| 3 | **301** of **302** | Moved Permanently of Found |
| 4 | **401** | Unauthorized |
| 5 | **403** | Forbidden |
| 6 | **201** | Created |
| 7 | **500** | Internal Server Error |
| 8 | **503** | Service Unavailable |
| 9 | **405** | Method Not Allowed |

Het verschil tussen 401 en 403 is het enige dat je echt moet kunnen uitleggen:

- **401**: ik weet niet wie je bent. Log in, en probeer opnieuw.
- **403**: ik weet wie je bent, en jij mag dit niet. Inloggen helpt niet.

En het verschil tussen 301 en 302: bij 301 mag de browser de doorverwijzing onthouden, bij 302
niet. Voor een pagina die tijdelijk ergens anders staat, gebruik je 302.

**Deel C.** Er is geen één juist antwoord, maar er zijn wel foute antwoorden:

| Code | Slecht | Goed |
|---|---|---|
| 404 | "Error 404" | "Deze pagina bestaat niet (meer). Misschien helpt de zoekfunctie, of ga naar de startpagina." |
| 403 | "Forbidden" | "Je hebt geen toegang tot deze pagina. Log in met een account dat wel rechten heeft." |
| 500 | "Internal Server Error" | "Er ging iets mis aan onze kant. Probeer het straks opnieuw. Als het blijft duren, bel ons op." |

De regel: **een foutmelding zegt wat er gebeurde, en wat de gebruiker nu kan doen.** Een 500 zegt
expliciet dat het niet aan de gebruiker ligt, want anders denkt iedereen dat hij iets fout deed.

## Klaar en tijd over?

Zoek op wat `418` is. Het is een echte statuscode, en hij is een grapje van de mensen die de
standaard schreven.
