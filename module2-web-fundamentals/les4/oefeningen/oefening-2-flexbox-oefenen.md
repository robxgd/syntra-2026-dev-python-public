# Oefening 2: De vijf eigenschappen inoefenen

> ± 25 minuten · individueel · je hebt geen bestand nodig

Korte, gerichte oefening. Je maakt één bestand `flex-oefening.html` en je bouwt zes kleine
layouts. Zonder nadenken over inhoud: het gaat enkel om de eigenschappen.

---

## Voorbereiding

Maak een bestand met deze inhoud, en breid het per opdracht uit:

```html
<!DOCTYPE html>
<html lang="nl">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Flexbox oefening</title>
  <style>
    .rij { display: flex; border: 2px dashed #999; padding: 8px; margin-bottom: 24px; }
    .rij div { background: #cfe0ef; border: 1px solid #8fb3cf; padding: 12px; }
  </style>
</head>
<body>
  <div class="rij"><div>Een</div><div>Twee</div><div>Drie</div></div>
</body>
</html>
```

## De zes opdrachten

| # | Opdracht | Eigenschap |
|---|---|---|
| 1 | De drie blokken staan gecentreerd in de rij | `justify-content: center` |
| 2 | Het eerste blok staat links, het laatste rechts, met ruimte ertussen | `justify-content: space-between` |
| 3 | De blokken zijn even hoog, ook als één blok twee regels tekst heeft | `align-items: stretch` (dat is de standaard) |
| 4 | De blokken zijn verticaal gecentreerd in een rij van 120 pixels hoog | `align-items: center` en een `height` |
| 5 | Het middelste blok is twee keer zo breed als de andere | `flex: 2` op het middelste, `flex: 1` op de rest |
| 6 | Op een smal scherm staan de blokken onder elkaar, op een breed scherm naast elkaar | `flex-wrap: wrap` en een media query |

## Waar het bijna altijd misgaat

Bij opdracht 5, en dat is de les van deze oefening. Schrijf je alleen `flex: 2` op het middelste
blok en niets op de andere, dan wordt het middelste blok niet twee keer zo breed maar bijna
alles. Gemeten in de demo van vanavond: de verhouding werd **15,6** in plaats van 2.

De reden: `flex` is een afkorting van drie dingen, en als je `flex: 1` nergens zet, hebben de
andere blokken een basis van hun eigen inhoud. De browser verdeelt dan de **extra** ruimte, niet
de ruimte zelf.

De oplossing is één regel op de rij:

```css
.rij div { flex: 1; }                 /* alle blokken beginnen gelijk */
.rij div:nth-child(2) { flex: 2; }    /* het middelste krijgt dubbel */
```

## Controleren

Gebruik het Elements-paneel en de tab **Computed** om de breedtes te lezen. Bij opdracht 5 moet
de verhouding tussen het middelste en de andere blokken ongeveer **2** zijn, niet 15.

## Klaar en tijd over?

Bouw de kaartlayout van oefening 1 nog een keer, maar van nul en zonder te kijken. Wie dat in
tien minuten haalt, heeft flexbox door.
