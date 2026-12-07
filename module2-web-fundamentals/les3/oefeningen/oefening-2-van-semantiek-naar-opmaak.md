# Oefening 2: Je pagina opmaken

> ± 40 minuten · individueel · je hebt `startpagina.html` en `img/brood.svg` nodig

De pagina is semantisch in orde: `header`, `nav`, `main`, drie `section`s, een `footer`. Er is
geen enkele CSS. Jij gaat hem opmaken, en je merkt meteen waarom de semantiek van vorige week
nu van pas komt.

---

## De opdracht

Maak een bestand `stijl.css` en link het vanuit `startpagina.html`. Je mag de html niet
wijzigen, behalve om de `link` toe te voegen.

Eisen, in deze volgorde. Doe ze één per keer, en herlaad na elk:

| # | Eis | Wat je nodig hebt |
|---|---|---|
| 1 | De tekst is leesbaar: een rustig lettertype, ruime regelafstand, en de inhoud staat gecentreerd met een maximum breedte | `font-family`, `line-height`, `max-width`, `margin: 0 auto` |
| 2 | De `nav`-links staan naast elkaar, zonder bolletjes | `list-style`, `display` of `gap` |
| 3 | De `h1` heeft een eigen kleur en er staat ruimte onder | `color`, `margin` |
| 4 | De drie `section`s hebben elk een kader, ruimte binnenin, en lucht ertussen | `border`, `padding`, `margin` |
| 5 | De afbeelding is nooit breder dan haar vak | `max-width: 100%`, `height: auto` |
| 6 | De `footer` heeft een lichtere achtergrond en kleinere tekst | `background`, `font-size` |

## Waarom de semantiek nu van pas komt

Kijk naar eis 2 en eis 6. Je schrijft:

```css
nav ul { list-style: none; padding: 0; }
nav li { display: inline-block; margin-right: 1rem; }
footer { background: #f4f1ea; font-size: 0.9rem; }
```

Drie regels, en ze werken. **De structuur doet het werk**: op deze pagina zegt de html al wat
elk blok is, dus je schrijft je selectors op de elementen die er staan. Op een pagina met alleen
`div`-elementen had je voor elk blok een class moeten verzinnen, en had je die class ook nog
moeten onderhouden.

Dat is de reden dat we vorige week zo veel tijd aan semantiek besteed hebben. Goede html is
opmaak die zichzelf uitlegt.

## De valkuil van de avond

Zet `width: 100%` op de afbeelding en maak je venster smal. Dan gebeurt er iets anders dan je
verwacht, want de afbeelding heeft ook een `width`-attribuut in de html. Zoek uit wat er wint,
en gebruik dan `max-width` in plaats van `width`.

## Controleren

| Vraag | Hoe je het controleert |
|---|---|
| Staat de inhoud gecentreerd met een maximum breedte? | maak het venster heel breed: de tekst moet niet over de hele breedte lopen |
| Staan de links naast elkaar? | tel de hoogte van de `nav` in het Elements-paneel |
| Heeft elke `section` precies evenveel ruimte binnenin? | klik twee sections aan en vergelijk de `padding` |
| Krimpt de afbeelding mee? | maak het venster smal tot 400 pixels |

## Klaar en tijd over?

- Gebruik `:hover` om de links van kleur te laten veranderen, en controleer dat je ze nog
  steeds met het toetsenbord kan bereiken.
- Zet de drie `section`s naast elkaar met `flexbox`. Dat is de stof van volgende week, dus
  probeer het gerust al: `display: flex` op de `main` en dan kijken wat er gebeurt.
