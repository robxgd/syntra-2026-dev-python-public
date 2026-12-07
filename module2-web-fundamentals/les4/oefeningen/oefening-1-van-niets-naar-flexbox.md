# Oefening 1: Een pagina die op elk scherm werkt

> ± 40 minuten · in duo's · je hebt `niet_responsief.html` nodig

Een pagina die op een breed scherm werkt en op een telefoon onbruikbaar is. Je moet hem
responsief maken, en je doet het in de volgorde van de avond: **mobile first**.

Dit is de oefening die het dichtst bij het examen staat. Op het examen krijg je ook een
bestaande pagina die je moet verbeteren.

---

## Eerst meten hoe erg het is

Open `niet_responsief.html` in de browser. Open de DevTools (F12) en klik op het pictogram met
de telefoon en de tablet (naast het Elements-tabblad). Kies **iPhone SE** of sleep het venster
smal.

Beantwoord eerst, zonder iets te veranderen:

| Vraag | Antwoord |
|---|---|
| Moet je horizontaal scrollen? | |
| Hoe breed is de `header` op een scherm van 375 pixels? | |
| Hoeveel kaarten staan er naast elkaar op een breed scherm? | |
| Hoeveel zouden het er moeten zijn? | |
| Loopt de afbeelding binnen haar kaart? | |

De gemeten antwoorden staan onderaan deze oefening, maar kijk eerst zelf.

## De vier fouten

Er zitten vier soorten fouten in deze pagina. Ze zijn allemaal vanavond aan bod gekomen.

| # | Fout | Waar je hem ziet |
|---|---|---|
| 1 | Er ontbreekt een `meta viewport`-regel in de head | op een telefoon doet de browser alsof het scherm 980 pixels breed is |
| 2 | Alles heeft een vaste breedte van 1100 pixels | `header`, `main`, `.kaarten` en `footer` |
| 3 | De kaarten staan met `inline-block` naast elkaar, met vaste breedtes | er passen maar twee per rij, en er is een gat van een paar pixels |
| 4 | De afbeelding heeft een vaste breedte van 400 pixels | ze loopt uit een kaart van 340 |

## De opdracht

Maak `responsief.html`. Werk in deze volgorde, en herlaad na elke stap op drie breedtes:
**375** (telefoon), **768** (tablet), **1200** (desktop).

**Stap 1.** Zet de `meta viewport`-regel in de head. Meet opnieuw op een breedte van 375. Het
getal dat je eerst zag (980) is nu 375, en dat is de hele reden dat die regel bestaat.

**Stap 2.** Haal alle vaste breedtes weg. `max-width` in plaats van `width`, en `margin: 0 auto`
om te centreren. Op 375 moet er niets meer buiten het scherm vallen.

**Stap 3.** Vervang `inline-block` door `flexbox` op `.kaarten`. Gebruik `flex-wrap: wrap` en
`gap` in plaats van `margin-right`. Op 375 zie je één kaart per rij, op 768 twee, op 1200 drie.

**Stap 4.** Zet `max-width: 100%` en `height: auto` op de afbeeldingen.

**Stap 5.** Bekijk de bestaande media query. Er staat `@media (max-width: 900px)`. Vraag je af
of dat past bij een mobile-first aanpak, en herschrijf hem naar `min-width`.

## De volgorde die je aanhoudt

Dit is het belangrijkste van de avond, dus het staat er expliciet:

```css
/* 1. de smalle versie, zonder media query */
.kaarten { display: flex; flex-wrap: wrap; gap: 16px; }
.kaart   { flex: 1 1 100%; }

/* 2. vanaf 600px: twee per rij */
@media (min-width: 600px) {
  .kaart { flex: 1 1 calc(50% - 16px); }
}

/* 3. vanaf 900px: drie per rij */
@media (min-width: 900px) {
  .kaart { flex: 1 1 calc(33.333% - 16px); }
}
```

Waarom `min-width` en niet `max-width`: je schrijft de eenvoudigste versie eerst, en je voegt
ruimte toe naarmate er meer scherm is. Bij `max-width` begin je met de complexe versie en
neem je dingen weg, en dan vergeten mensen de smalste versie.

## Controleren

| Breedte | Verwacht |
|---|---|
| 375 | geen horizontale scrollbar, één kaart per rij, afbeelding binnen haar kaart |
| 768 | twee kaarten per rij |
| 1200 | drie kaarten per rij |

En de controle die je op het examen moet kunnen doen: **sleep het venster langzaam van smal
naar breed**. Ergens moet er niets meer buiten vallen, en er mag geen sprong zijn waarbij de
inhoud even buiten het scherm loopt.

## De gemeten antwoorden, voor je begint

| Vraag | Gemeten |
|---|---|
| Horizontaal scrollen op 375? | **ja**, de pagina vraagt 1132 pixels |
| Breedte van de `header` op 375 | **1100 pixels** |
| Kaarten naast elkaar op 1200 | **2**, en dat zouden er 3 moeten zijn |
| Afbeelding binnen de kaart? | **nee**, 400 in een kaart van 340 |

Die 1132 tegenover 980 is een detail dat je moet kunnen uitleggen: zonder `meta viewport` doet
de telefoon alsof het scherm 980 pixels breed is, en dan past er alsnog niets in.

## Klaar en tijd over?

- Maak de navigatie in de `header` responsief met `justify-content: space-between`, zodat de
  naam links staat en het menu rechts.
- Zet de drie kaarten op een breed scherm even hoog, ook als de tekst verschilt. Ontdek zelf
  welke eigenschap van flexbox dat gratis doet.
