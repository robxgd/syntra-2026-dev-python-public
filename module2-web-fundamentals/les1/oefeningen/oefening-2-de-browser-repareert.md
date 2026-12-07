# Oefening 2: Voorspel wat de browser doet

> ± 30 minuten · in duo's · je hebt de drie bestanden `structuur_1.html`, `structuur_2.html` en
> `structuur_3.html` nodig

De browser klaagt nooit over kapotte html. Hij repareert en gaat door. Jij gaat voorspellen
*wat* hij repareert, en daarna controleren of je gelijk had. Wie hier alles juist voorspelt,
heeft de les van vanavond begrepen.

Werk in duo's: eerst allebei opschrijven, dan pas vergelijken, dan pas openen.

---

## Stap 1: Voorspellen zonder te openen

Open de drie bestanden in VS Code, **niet** in de browser. Lees de broncode en vul deze tabel
in op papier. Bij elke rij: wat is er mis, en wat gaat de browser daarmee doen?

| Bestand | Wat ontbreekt of fout is | Wat de browser ermee doet |
|---|---|---|
| `structuur_1.html` | | |
| `structuur_2.html` | | |
| `structuur_3.html` | | |

Zet in de laatste kolom telkens één van deze drie: **valt niet op**, **valt op in de console**,
of **valt op aan de pagina**.

## Stap 2: Controleren

Open nu pas elk bestand in de browser. Open telkens ook het Elements-paneel en de console.

Wat je in de console zoekt:

```javascript
document.compatMode      // "CSS1Compat" is de goede stand, "BackCompat" de oude
document.characterSet    // welke tekencodering de browser gebruikt
document.title           // wat er in het tabblad staat
```

En in het Elements-paneel: klap de `head` en de `body` open en kijk hoe de structuur er
werkelijk uitziet.

## Wat je zou moeten vinden

**`structuur_1.html`**

`<!DOCTYPE html>` ontbreekt. De pagina ziet er ongeveer hetzelfde uit, want er is nog geen
CSS. In de console staat `document.compatMode` op `BackCompat`. Dat is de oude
compatibiliteitsmodus. Vanaf les 3, als CSS meekomt, gaat dat verschil maken.

**`structuur_2.html`**

`lang="nl"`, `meta charset="utf-8"` en `title` ontbreken. Aan de pagina zelf valt niets op: er
staan geen speciale tekens in, en er is geen tabbladtekst om te missen. Een screenreader leest
de pagina wel voor met de verkeerde uitspraak, en in het tabblad staat het bestandspad. Dit is
de gevaarlijkste van de drie: **je ziet niets, dus je merkt niets.**

**`structuur_3.html`**

`h1`, `p` en `div` zijn nooit gesloten. Alles staat er nog, maar de hele inhoud is kind geworden
van de `h1`. Open het Elements-paneel en klap de `h1` open: je ziet alle paragrafen en de lijst
erin zitten. Alles staat in titelstijl.

## Stap 3: Repareren

Repareer alle drie de bestanden. Elk bestand heeft één soort fout, en je mag niets weghalen:
enkel toevoegen en aanvullen. Controleer daarna opnieuw met `document.compatMode`,
`document.title` en het Elements-paneel.

## Klaar en tijd over?

Zoek zelf een pagina op het internet die er verzorgd uitziet, en open het Elements-paneel.
Zoek naar `div`-elementen zonder enige betekenis, en tel hoeveel `h1`-koppen de pagina heeft.
Meer dan één `h1` is bijna altijd een fout.
