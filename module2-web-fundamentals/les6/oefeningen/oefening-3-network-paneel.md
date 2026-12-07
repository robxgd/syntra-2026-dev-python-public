# Oefening 3: Het Network-paneel lezen

> ± 25 minuten · individueel · je hebt alleen een browser nodig

Je gaat een echte website analyseren met het Network-paneel. Dat is het gereedschap waarmee je
vanaf nu elke vraag over HTTP beantwoordt, en het is hetzelfde paneel dat op het examen gebruikt
mag worden.

---

## Stap 1: Openen

Open een website naar keuze. Bijvoorbeeld de site van Syntra, van je bank, of van je werk.

Open de DevTools (F12) en klik op de tab **Network**. Herlaad de pagina met Ctrl+R.

Je ziet nu een lijst met **elke** aanvraag die de pagina deed. Bij een gewone nieuwssite zijn dat
er vaak meer dan vijftig.

## Stap 2: Tellen en kijken

Vul in:

| Vraag | Antwoord |
|---|---|
| Hoeveel aanvragen deed de pagina? | |
| Hoeveel daarvan zijn `document` (de pagina zelf)? | |
| Hoeveel zijn `script`, `stylesheet`, `image`, `font`? | |
| Hoeveel kregen een statuscode anders dan 200? | |
| Hoe groot is alles samen? | |

Dat laatste staat onderaan het paneel. Het is de reden dat een pagina van 2 MB tekst toch traag
kan zijn: het zijn de afbeeldingen en de lettertypes.

## Stap 3: Eén aanvraag uitpluizen

Klik de eerste aanvraag aan (die met type `document`). Rechts verschijnen de details, in
verschillende tabbladen:

| Tab | Wat je er vindt |
|---|---|
| **Headers** | de aanvraagheaders, de responseheaders, en de statuscode |
| **Payload** | wat er meegestuurd werd (bij een POST) |
| **Preview** | hoe de browser het antwoord interpreteert |
| **Response** | het antwoord zoals het over de lijn kwam |
| **Timing** | hoeveel tijd elk deel kostte |

Beantwoord:

| Vraag | Antwoord |
|---|---|
| Welke statuscode kreeg deze aanvraag? | |
| Welke `Content-Type` stuurde de server terug? | |
| Hoeveel bytes was het antwoord? | |
| Stond er een `Cache-Control`-header in het antwoord? | |
| Wat was de `User-Agent` van jouw browser? | |

Die laatste is leerrijk: je ziet je eigen browser staan, met je besturingssysteem erin. Dat is
hoe een server weet dat je op een telefoon zit, en dus waarom responsive ontwerp nut heeft.

## Stap 4: Een POST zoeken

Zoek een pagina met een zoekveld of een formulier, en gebruik het met het paneel open.

Je ziet nu een aanvraag met de methode **POST** in plaats van GET. Klik hem aan, en kijk naar:

- de tab **Payload**: hier staat wat je ingevuld hebt
- de `Content-Type`-header: meestal `application/x-www-form-urlencoded` of `application/json`

Vergelijk met een zoekopdracht die met GET werkt (bij de meeste zoekmachines staat je zoekterm in
de adresbalk). Dan staat je zoekterm in de URL en niet in de payload.

## Stap 5: Een 404 uitlokken

Typ in de adresbalk een pad dat zeker niet bestaat, bijvoorbeeld `/dit-bestaat-echt-niet-12345`.

In het paneel zie je een aanvraag met status **404**. Klik hem aan en kijk naar de
**Response**-tab: je ziet de foutpagina die de server terugstuurde. Bij een goed gebouwde site is
dat een nette pagina met een zoekveld, niet een kale foutmelding.

## Wat je zou moeten vinden

Je antwoorden gaan per website verschillen, maar dit zijn de patronen:

- **De meeste aanvragen zijn afbeeldingen, scripts en lettertypes.** De html is zelden het grootste
  bestand. Dat is waarom "de pagina is traag" bijna nooit aan de html ligt.
- **De `Content-Type` van de pagina is `text/html; charset=utf-8`.** Die charset is dezelfde als
  de meta charset uit les 1, maar nu komt hij van de server. Als de twee verschillen, wint de
  header.
- **`Cache-Control` bepaalt of je browser het bestand mag bewaren.** Daar gaat les 7 over.
- **Een 404 levert vaak een volledige pagina op**, met opmaak en al. Dat is met opzet: de server
  stuurt een nette pagina terug met een foutcode, in plaats van niets.

## De drie dingen die je hier leert

1. **Een pagina is geen pagina, het zijn tientallen aanvragen.** Wie dat weet, begrijpt waarom
   prestaties een onderwerp zijn.
2. **Elke aanvraag heeft een statuscode.** Ook de aanvragen die je nooit bewust deed, zoals
   afbeeldingen en lettertypes.
3. **Het paneel is het antwoord op bijna elke HTTP-vraag.** Je hoeft niets te onthouden van wat
   een server deed: je kijkt ernaar.

## Klaar en tijd over?

Zoek de traagste aanvraag van de pagina. Klik op de kolom **Time** om te sorteren. Vraag je af of
dat een grote afbeelding is, of iets anders. Vaak is het een script dat op een andere server staat
en waar de pagina op moet wachten.
