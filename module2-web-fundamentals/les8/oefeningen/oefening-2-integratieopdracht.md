# Oefening 2: De integratieopdracht

> ± 45 minuten · individueel · je hebt je eigen pagina uit les 2 tot 5 nodig

Dit is de oefening die alles samenbrengt: semantiek, toegankelijkheid, responsiviteit, een
formulier, en veilige defaults. Als je dit af hebt, heb je een pagina op het niveau van het
examen.

---

## De opdracht

Neem je eigen pagina (de `mijn_pagina.html` uit les 2, of de bakkerijpagina uit les 3) en breid
hem uit tot een complete pagina met een formulier.

**Je bouwt één pagina met:**

| Onderdeel | Eis |
|---|---|
| Structuur | `header` met `nav`, één `main`, `footer`. Correcte koppenhiërarchie |
| Toegankelijkheid | de checklist van les 2, alle vijftien punten |
| Responsiviteit | werkt op 375, 768 en 1200 pixels, mobile first gebouwd |
| Een formulier | minstens vier velden, met labels, types en validatie |
| Foutfeedback | `aria-invalid`, `aria-describedby` en `role="alert"` |
| Veilige defaults | geen invoer via `innerHTML`, geen geheimen in de code |
| Dataminimalisatie | elk veld dat je vraagt, kan je verantwoorden |

## Kies een scenario

Kies er één. Ze zijn alle drie evenwaardig, en ze hebben alle drie een verborgen eis.

**A. Een afspraak maken bij een kapper.** Naam, e-mailadres, behandeling, datum, opmerkingen.

**B. Een sollicitatie voor een vakantiejob.** Naam, e-mailadres, geboortedatum, motivatie, en een
vraag of je een rijbewijs hebt.

**C. Een klacht indienen bij een gemeente.** Naam, e-mailadres, adres, categorie, omschrijving, en
een foto-upload.

De verborgen eis:

| Scenario | De verborgen eis |
|---|---|
| A | Een datum in het verleden is geen geldige afspraak |
| B | Een geboortedatum vraagt om een `min` en `max`, en om een goede reden |
| C | Een adres en een foto zijn allebei gegevens die je moet kunnen verantwoorden |

## Stap 1: Afbakenen (10 minuten)

Schrijf eerst op, als commentaar bovenaan je html:

- **Must:** wat moet er zeker in staan
- **Should:** wat erin moet als er tijd is
- **Could:** wat je laat vallen als de tijd op is

Dit is dezelfde werkwijze als in module 1, en op het examen staat er een punt op.

## Stap 2: Bouwen (25 minuten)

Werk in deze volgorde, want dat is ook de volgorde waarin je het op het examen aanpakt:

1. Structuur: `header`, `nav`, `main`, `footer`, koppen.
2. Formulier: velden met labels, types, `name`.
3. Validatie: de Nederlandse foutmeldingen met `role="alert"`.
4. Opmaak: mobile first, dan de media queries.
5. Toegankelijkheid: de checklist, en de toetsenbordtest.

## Stap 3: Kwaliteitscontrole (10 minuten)

Loop deze lijst af, en wees streng voor jezelf:

| Controle | Hoe |
|---|---|
| Eén `h1`, geen sprongen | `document.querySelectorAll('h1').length` en de Accessibility-tab |
| Alle afbeeldingen hebben `alt` | `document.querySelectorAll('img[alt]').length` |
| Elk veld heeft een label | klik op elk label |
| De foutmeldingen komen door | `role="alert"` in het Elements-paneel |
| Het werkt met een toetsenbord | Tab door de hele pagina |
| Het werkt op 375 pixels | het device-paneel in de DevTools |
| Er staat geen enkel geheim in de code | Ctrl+F op "sleutel", "wachtwoord", "token" |
| Er is geen `innerHTML` met invoer | Ctrl+F op "innerHTML" |

## Waar je op afgerekend wordt

Dit is de rubric van het examen, toegepast op deze oefening:

| Criterium | Punten | Waar het op staat |
|---|---|---|
| HTML-structuur en semantiek | 15 | stap 1 en 3 |
| CSS en responsief gedrag | 15 | stap 4 |
| Formulieren en gebruikersinteractie | 15 | stap 2 en 3 |
| Basis websecurity | 10 | de laatste twee controles |
| Structuur en leesbaarheid van je code | 10 | je inspringing en je namen |

De andere 35 punten gaan over HTTP-begrip en het no-AI moment, en die kan je hier niet halen.

## De verborgen eisen, en het juiste antwoord

**A. Een datum in het verleden.** Gebruik `min` op het datumveld:

```html
<input type="date" id="datum" name="datum" min="2027-01-01" required>
```

Dat is client-side, dus een hint. De server moet het opnieuw controleren, en dat is de zin die je
moet kunnen zeggen.

**B. Geboortedatum met `min` en `max`.** Een vakantiejob heeft een minimumleeftijd. Met `min` en
`max` op de datum beperk je het bereik:

```html
<input type="date" id="geb" name="geboortedatum" min="2004-01-01" max="2012-12-31" required>
```

En de vraag die erbij hoort: **waarom vraag je een geboortedatum voor een vakantiejob?** Omdat er
een leeftijdsgrens is, en dat is een geldige reden. Maar dan moet de gebruiker dat ook weten, dus
zet het in de uitleg bij het veld.

**C. Adres en foto.** Dit is de dataminimalisatie-vraag. Een gemeente heeft je adres nodig om je
klacht te behandelen, dus dat is verdedigbaar. Een foto is verdedigbaar als de klacht over iets
zichtbaars gaat, en niet als het over geluidsoverlast gaat. Schrijf die verantwoording op, in één
zin per veld. Dat is precies wat de rubric vraagt.

## Klaar en tijd over?

Laat je pagina door iemand anders keuren met de checklist van les 2. Je gaat dingen vinden die je
zelf niet meer ziet, en dat is de reden dat er in een echt team een tweede paar ogen is.
