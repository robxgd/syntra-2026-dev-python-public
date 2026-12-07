# Oefening 3: Meten in plaats van gokken

> ± 20 minuten · individueel · je hebt geen bestanden nodig, alleen een browser

Korte oefening om het box model in je vingers te krijgen. Je gaat voorspellen en dan meten. Wie
dit kan, verliest vanaf nu geen halve dag meer aan een element dat "niet wil".

---

## Deel A: voorspellen

Zonder iets te openen. Reken uit, op papier:

```css
.doos {
  width: 200px;
  padding: 20px;
  border: 5px solid black;
  margin: 10px;
}
```

| Vraag | Jouw antwoord |
|---|---|
| Hoe breed is de doos in totaal, van rand tot rand? | |
| Hoeveel ruimte staat er tussen deze doos en de volgende? | |
| Hoeveel pixels gaan er van de 200 af voor de inhoud? | |

En dan dezelfde doos met één extra regel:

```css
.doos {
  box-sizing: border-box;
  width: 200px;
  padding: 20px;
  border: 5px solid black;
  margin: 10px;
}
```

| Vraag | Jouw antwoord |
|---|---|
| Hoe breed is de doos nu in totaal? | |
| Hoe breed is de inhoud nu? | |

## Deel B: meten

Open de console in je browser en plak dit. Je hebt geen bestand nodig: dit maakt de dozen zelf
aan.

```javascript
const d = document.createElement('div');
d.style.cssText = 'width:200px;padding:20px;border:5px solid black;margin:10px;position:absolute;top:-9999px';
document.body.appendChild(d);
console.log('totaal:', d.getBoundingClientRect().width);
console.log('padding:', getComputedStyle(d).padding);
console.log('border:', getComputedStyle(d).borderWidth);
console.log('boxSizing:', getComputedStyle(d).boxSizing);
d.style.boxSizing = 'border-box';
console.log('met border-box:', d.getBoundingClientRect().width);
d.remove();
```

Vergelijk met je antwoorden. Klopte het?

## Deel C: hetzelfde in het Elements-paneel

Open `startpagina.html` van oefening 2, of eender welke pagina. Klik een element aan en kijk
onderaan het paneel naar het vakje met de vier gekleurde ringen. Dat is het box model:
inhoud in het midden, dan padding, dan de rand, dan marge.

Verander één getal in het paneel en kijk wat er gebeurt. Niets wordt opgeslagen: zodra je
herlaadt is het weg. Dat is precies de bedoeling, het is een tekenblad.

## Wat je zou moeten vinden

Zonder `border-box`: de doos is **200 + 40 + 10 = 250** breed. De inhoud is 200. De marge valt
buiten de doos en duwt de volgende 10 pixels opzij, maar telt niet mee in de breedte.

Met `border-box`: de doos is **200** breed, en de inhoud is **200 − 40 − 10 = 150**.

Dat verschil van 50 pixels is precies waarom je layout "niet past" terwijl je getallen kloppen.
Zet daarom bovenaan elke stylesheet:

```css
*, *::before, *::after {
  box-sizing: border-box;
}
```

Dat is één regel die je nooit meer wegdenkt.

## Klaar en tijd over?

Zoek uit wat er gebeurt als je `margin: 0 auto` zet op een blok met een vaste breedte. En wat er
gebeurt als het blok geen vaste breedte heeft. Dat tweede verrast bijna iedereen: `auto` heeft
dan niets om te verdelen.
