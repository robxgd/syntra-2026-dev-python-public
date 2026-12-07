# Oefening 1: Een formulier van nul

> ± 45 minuten · individueel · je hebt `start_inschrijving.html` nodig

Je bouwt het inschrijfformulier voor een kookworkshop. Twee velden zijn al klaar als voorbeeld,
de rest vul jij in. Dit is de oefening waar alles van de eerste vier avonden samenkomt.

---

## Wat er al staat

Open `start_inschrijving.html`. Twee velden zijn afgewerkt en ze zijn je voorbeeld:

- een `label` met een `for` die naar de `id` van het veld wijst
- een `type` dat bij de inhoud past
- `autocomplete` zodat de browser kan aanvullen
- een `aria-describedby` die naar de uitleg én naar de foutmelding wijst
- een lege `p` met `role="alert"` die later de foutmelding krijgt

Kijk goed naar die twee blokken voor je verder gaat. De rest is hetzelfde patroon.

## De opdracht

Vul het formulier aan met deze velden. Elk veld heeft dezelfde vier eisen: een label met een
`for`, een `type`, een `name`, en waar nodig een `aria-describedby`.

| Veld | Type | Verplicht | Bijzonderheid |
|---|---|---|---|
| Naam | `text` | ja | al klaar |
| E-mailadres | `email` | ja | al klaar |
| Aantal personen | `number` | ja | `min="1"` en `max="4"` |
| Datum van de workshop | `date` | ja | |
| Dieetwensen | `select` | nee | met een lege eerste optie |
| Opmerkingen | `textarea` | nee | |
| Akkoord met de voorwaarden | `checkbox` | ja | de enige plek waar een `label` om het veld mag |

## De twee extra opdrachten

**A. Groepeer de dieetwensen.** Zet de `select` voor dieetwensen én een tweede vraag
("Allergieën, of iets anders dat we moeten weten?") samen in een `fieldset` met een `legend`.
Waarom: een `fieldset` hoort bij elkaar, en een schermlezer leest de `legend` mee bij elk veld
erin. Dat is het verschil tussen "Vegetarisch" en "Dieetwensen, Vegetarisch".

**B. Schrijf de validatie.** Voor de twee afgewerkte velden staat er nog geen JavaScript. Voeg
onderaan het bestand een `<script>` toe dat bij het verlaten van een veld controleert of het
geldig is, en zo niet de foutmelding toont.

Gebruik `veld.checkValidity()`, niet je eigen controle. En schrijf je eigen Nederlandse
boodschap op basis van `veld.validity`, want `veld.validationMessage` komt in de taal van de
browser en niet in de taal van je pagina.

Het patroon staat volledig in de demo van vanavond. Je mag het overtypen en aanpassen.

## Waar je op afgerekend wordt

Dit zijn de punten die op het examen ook tellen:

| Eis | Hoe je het controleert |
|---|---|
| Elk veld heeft een naam | klik op elk label: het veld moet focus krijgen |
| De types kloppen | `document.querySelectorAll('input')` en kijk naar `type` |
| De verplichte velden zijn echt verplicht | leeg laten en versturen |
| Een fout is niet alleen een kleur | `aria-invalid` en `role="alert"` in het paneel |
| Het werkt met een toetsenbord | Tab door het hele formulier, je ziet bij elke stap waar je bent |
| Er wordt niets gevraagd dat niet nodig is | kijk naar de lijst hierboven: staat er iets bij dat er niet hoort? |

## Controleren

```javascript
// elk veld heeft een naam?
[...document.querySelectorAll('input,select,textarea')]
  .filter(f => !(f.id && document.querySelector(`label[for="${f.id}"]`)) && !f.closest('label'))
  .map(f => f.name)          // moet een lege lijst zijn

// de types
[...document.querySelectorAll('input')].map(f => f.type)

// de verplichte velden
[...document.querySelectorAll('[required]')].map(f => f.name)
```

En de belangrijkste test, die geen code heeft: **vul het formulier in met alleen je toetsenbord**,
met je ogen dicht als je durft. Als je niet weet waar je bent, klopt er iets niet.

## Klaar en tijd over?

- Voeg een tweede foutmelding toe voor het aantal personen, met dezelfde opbouw.
- Zet de knop op `type="submit"` en zorg dat het formulier niet echt verstuurd wordt. Zoek op
  wat `novalidate` op de `form` doet, en waarom het hier handig is: de browser zou zijn eigen
  Engelse meldingen tonen in plaats van die van jou.
