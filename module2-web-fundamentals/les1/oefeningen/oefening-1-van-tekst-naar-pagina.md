# Oefening 1: Van tekst naar pagina

> ± 30 minuten · individueel · maak een map `module2` aan met daarin `index.html`

Je gaat de vijf regels van een HTML-document **overtypen**, niet kopiëren. Overtypen is traag
en vervelend, en dat is precies het punt: over tien weken typ je ze nog steeds uit je hoofd.

---

## De opdracht

Maak een bestand `index.html` en typ dit over. Elk lijntje moet erin staan.

```html
<!DOCTYPE html>
<html lang="nl">
<head>
  <meta charset="utf-8">
  <title>Mijn eerste pagina</title>
</head>
<body>

</body>
</html>
```

Tussen `<body>` en `</body>` vul je zelf drie dingen in:

1. Een titel van de pagina, in de grootste koppenmaat die HTML kent.
2. Twee paragrafen over jezelf: wat je nu doet, en waarom je deze opleiding volgt.
3. Eén losse regel met een woord in het **vet**.

Open het bestand daarna in je browser. Het adres in de adresbalk begint met `file://`, dat is
goed.

## Wat je zou moeten zien

- In het tabblad van je browser staat `Mijn eerste pagina`.
- Je titel staat groot en vet bovenaan.
- Je twee paragrafen staan onder elkaar, met een beetje ruimte ertussen.
- Het vette woord valt op tussen de rest.

## Controleren of het klopt

Open het Elements-paneel (rechtsklikken op de pagina, dan **Inspecteren**). Je ziet jouw html
terug, maar door de browser opgebouwd. Klap alles open en controleer:

| Vraag | Waar je kijkt |
|---|---|
| Zitten je drie blokken ín de `body`? | de `body` helemaal openklappen |
| Is het vette woord een eigen element? | het staat tussen `<strong>` en `</strong>` |
| Staan er geen elementen in je `head` die er niet horen? | de `head` openklappen: alleen `meta` en `title` |

!!! warning "Het vette woord is een valkuil"

    `<b>` en `<strong>` zien er hetzelfde uit in de browser, en toch is het verschil belangrijk.
    `<b>` zegt: maak dit dik. `<strong>` zegt: dit is belangrijk. Volgende week gaan we daar
    dieper op in. Gebruik nu al `<strong>`.

## Tijd over?

- Zet een tweede pagina ernaast (`over.html`) en link erheen. Een link maak je met
  `<a href="over.html">naar de andere pagina</a>`.
- Zet de taal op `en` in plaats van `nl` en kijk wat er gebeurt. Het antwoord: op het scherm
  niets. Voor een screenreader verandert alles. Dat is meteen de les van volgende week.
