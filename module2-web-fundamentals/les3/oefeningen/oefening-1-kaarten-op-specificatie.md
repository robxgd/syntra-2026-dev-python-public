# Oefening 1: Drie kaarten op specificatie

> ± 30 minuten · in duo's · je hebt `kaarten.html` en `kaarten.css` nodig

`kaarten.html` staat klaar: de structuur van de pagina en de link naar `kaarten.css`. In die
stylesheet staat één regel, voor alle paragrafen. Jij schrijft de rest, tot de pagina aan de
specificatie hieronder voldoet.

Werk eis per eis, in deze volgorde. Na elke eis herlaad je en meet je in het Elements-paneel:
het paneel is vanavond je meetlat.

---

## De specificatie

| # | Eis |
|---|---|
| 1 | Elke kaart is precies **300 pixels** breed van rand tot rand, met **16 pixels** ruimte binnenin en een rand van **1 pixel** in `#ccc`. |
| 2 | De inleidende alinea heeft achtergrond `#fff4cc` en **12 pixels** ruimte binnenin. |
| 3 | De drie nav-links staan naast elkaar, zonder bolletjes, met **16 pixels** ertussen. |
| 4 | De `h1` is `#1a4d7a` en de `h2`'s in de kaarten zijn **20 pixels**. |
| 5 | De afbeelding in de derde kaart blijft binnen de kaart, ook al staat er `width="300"` in de html. |
| 6 | De voettekst is **13 pixels** en `#777`. |

Eis 6 is de eis waar je iets moet overnemen: de regel `p { color: #444; font-size: 15px; }`
staat al in je stylesheet en geldt voor elke paragraaf, ook voor die in de voettekst. Kijk in
het paneel welke regel daar wint, en schrijf een regel die het overneemt. Er zijn twee soorten
oplossingen die werken; kies er één en kan uitleggen waarom ze wint.

## Meten

Plak dit in de console. De getallen tussen de commentaren zijn wat je hoort te zien.

```javascript
const k = document.querySelector('.kaart');
const cs = getComputedStyle(k);
console.log('kaart totaal:', k.getBoundingClientRect().width);   // 300
console.log('kaart padding:', cs.padding);                       // 16px
console.log('kaart rand:', cs.borderLeftWidth);                  // 1px
console.log('inleiding:', getComputedStyle(document.querySelector('.inleiding')).backgroundColor); // rgb(255, 244, 204)
console.log('nav:', getComputedStyle(document.querySelector('nav li')).display);                   // inline-block
console.log('footer:', getComputedStyle(document.querySelector('footer p')).fontSize);             // 13px
console.log('footer kleur:', getComputedStyle(document.querySelector('footer p')).color);          // rgb(119, 119, 119)
console.log('afbeelding:', document.querySelector('.kaart img').getBoundingClientRect().width);    // 266
```

En klik daarna een kaart aan in het paneel, tab **Computed**, en lees de breedte van de inhoud:
**266**. Dat getal is je bewijs dat de doos klopt.

## Waarom 300 groter wordt dan je denkt

`width: 300px` gaat over de **inhoud**, en padding en rand komen er bovenop zolang
`box-sizing` op zijn standaard staat: 300 + 16 + 16 + 1 + 1 = **334**.

Zet je `box-sizing: border-box`, dan gaat `width` over de **hele doos** en gaan padding en rand
eraf: 300 − 16 − 16 − 1 − 1 = **266** inhoud. Dat is de som van vanavond, en de reden dat
bovenaan elke stylesheet deze regel staat:

```css
*, *::before, *::after {
  box-sizing: border-box;
}
```

## Waarom de voettekst de p-regel overneemt

`p` is één element. `footer p` is een element binnen een element, en die selector is sterker.
Een class op die ene paragraaf werkt ook, en is nog sterker. Beide zijn goede antwoorden. In het
paneel zie je de verliezende regel doorgestreept staan, en dat is het bewijs dat je de juiste
regel te pakken hebt.

## Klaar en tijd over?

- Zet `box-sizing: content-box` op de kaarten en meet opnieuw: de doos wordt **334** en de
  inhoud blijft 300. Zet daarna `border-box` terug.
- Geef de derde kaart een tweede class `breed` en zet die op 360 pixels. Vergelijk dan
  `max-width: 100%` met `width: 100%` op de afbeelding: **300** tegenover **326**. De eerste
  houdt de afbeelding op haar eigen maat, de tweede rekt ze op tot de volle breedte van de
  kaart.
