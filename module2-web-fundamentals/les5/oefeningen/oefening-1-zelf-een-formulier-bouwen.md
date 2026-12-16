# Oefening 1: Een formulier van nul

> ± 45 minuten · individueel · je hebt `start_nieuwe_taak.html` nodig

Je bouwt het formulier waarmee je een taak aan een takenlijst toevoegt. Twee velden zijn al klaar
als voorbeeld, de rest vul jij in. Dit is de oefening waar alles van de eerste vier avonden
samenkomt.

---

## Wat er al staat

Open `start_nieuwe_taak.html`. Twee velden zijn afgewerkt en ze zijn je voorbeeld:

- een `label` met een `for` die naar de `id` van het veld wijst
- een `type` dat bij de inhoud past
- `autocomplete` waar dat zin heeft
- een `aria-describedby` die naar de uitleg én naar de foutmelding wijst
- een lege `p` met `role="alert"` die later de foutmelding krijgt

Kijk goed naar die twee blokken voor je verder gaat. De rest is hetzelfde patroon.

## De opdracht

Vul het formulier aan met deze velden. Elk veld heeft dezelfde vier eisen: een label met een
`for`, een `type`, een `name`, en waar nodig een `aria-describedby`.

| Veld | Type | Verplicht | Bijzonderheid |
|---|---|---|---|
| Titel van de taak | `text` | ja | al klaar |
| Deadline | `date` | ja | al klaar |
| Categorie | `select` | ja | met een lege eerste optie, en de opties Werk, Privé en Studies |
| Duur in minuten | `number` | nee | `min="5"`, `max="480"` en `step="5"` |
| Notities | `textarea` | nee | |
| Wekelijks herhalen | `checkbox` | nee | de enige plek waar een `label` om het veld mag |
| Prioriteit | drie `radio`-velden | ja | Laag, Normaal en Hoog, in de `fieldset` van opdracht A |

De klasse `keuze` staat al in de CSS van het startbestand. Gebruik ze voor de radio's en voor de
checkbox, dan staan ze netjes naast hun label.

## De twee extra opdrachten

**A. Groepeer de prioriteit.** Zet de drie radio's in een `fieldset` met een `legend`, en zet de
`legend` op "Prioriteit". Zet `required` op één van de drie radio's: de browser eist dan dat er
één van de groep gekozen is.

Waarom: zonder `legend` leest een schermlezer "Hoog, keuzerondje" en weet de gebruiker niet waar
"Hoog" bij hoort. Met `legend` leest hij "Prioriteit, Hoog, keuzerondje". Dat is het hele verschil,
en het is één element extra.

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

- Voeg een tweede foutmelding toe voor de deadline, met dezelfde opbouw als die van de titel.
- Zet de knop op `type="submit"` en zorg dat het formulier niet echt verstuurd wordt. Zoek op
  wat `novalidate` op de `form` doet, en waarom het hier handig is: de browser zou zijn eigen
  Engelse meldingen tonen in plaats van die van jou.
- Zet de drie prioriteiten in de volgorde Laag, Normaal, Hoog. Kijk in de `Accessibility`-tab
  welke namen de drie radio's krijgen, en waarom de `legend` daarbij hoort.
