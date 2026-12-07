# Oefening 3: Toegankelijkheid die je met CSS stukmaakt

> ± 25 minuten · individueel · je hebt `focus_en_contrast.html` nodig

Je kan een pagina perfect semantisch maken (les 2) en hem daarna met CSS onbruikbaar maken. Dat
gebeurt elke dag, en het staat op het examen bij het onderdeel toegankelijkheid.

---

## Deel A: De focus-ring

Open `focus_en_contrast.html`. Klik in de adresbalk en druk op Tab.

Je gaat door twee groepen links. Bij de eerste groep zie je **niets**, bij de tweede zie je een
duidelijke rode ring.

De eerste groep heeft deze regel, en die kom je in het wild constant tegen:

```css
a:focus { outline: none; }
```

Waarom doen mensen dat? Omdat die standaardring lelijk is. Waarom is het fout? Omdat iemand die
met een toetsenbord werkt dan niet meer weet waar hij is. Hij is de cursor kwijt.

De goede oplossing is niet de ring weghalen, maar hem mooier maken:

```css
a { color: #1a4d7a; }

a:focus-visible {
  outline: 3px solid #b34;
  outline-offset: 2px;
}
```

`:focus-visible` is belangrijk: die ring verschijnt bij toetsenbordnavigatie, en niet wanneer je
met de muis klikt. Zo krijg je het beste van beide.

**Je opdracht:** zoek in `focus_en_contrast.html` de twee regels en zorg dat beide groepen een
duidelijke ring hebben. Test daarna opnieuw met Tab.

## Deel B: Contrast

Kijk naar de twee paragrafen onderaan. De eerste is nauwelijks leesbaar, de tweede wel.

De regel is een contrastverhouding van minstens **4,5 tegen 1** voor gewone tekst, en **3 tegen
1** voor grote tekst (vanaf ongeveer 24 pixels, of 19 pixels vet).

Je gaat het niet uitrekenen met de hand. Open de DevTools, klik de lichte paragraaf aan, en klik
op het kleurvakje naast `color` in het paneel. Er verschijnt een pipet met een contrastmeter, en
die zegt je of het genoeg is.

**Je opdracht:** zoek een grijstint die net genoeg contrast haalt op wit, en schrijf de waarde
op. Vergelijk met je buur: de getallen gaan verschillen, en dat is goed.

## Deel C: Wat er nog meer stukgaat

Drie dingen die je met CSS kan slopen en die je moet herkennen:

| Wat | Waarom het fout is |
|---|---|
| `outline: none` zonder vervanging | de cursor is onzichtbaar voor toetsenbordgebruikers |
| tekst in een afbeelding zetten | niet voorleesbaar, niet schaalbaar, en niet aanpasbaar |
| `display: none` op een link die belangrijk is | de link is weg voor iedereen, ook voor een schermlezer |

Die laatste is subtiel: `display: none` haalt een element uit de accessibility tree. Soms is dat
precies wat je wil, en soms verwijder je per ongeluk de enige manier om ergens te komen.

## Controleren

| Vraag | Hoe |
|---|---|
| Is de focus zichtbaar? | Tab door de pagina, en je moet bij elke stap zien waar je staat |
| Is het contrast genoeg? | de contrastmeter in het kleurenpaneel van de DevTools |
| Is er niets verdwenen dat ertoe doet? | vergelijk je pagina met CSS uitgeschakeld |

Die laatste controle is een goede gewoonte: zet je stylesheet even uit in het paneel. Wat er dan
nog staat, is je inhoud. Wat verdwijnt, was opmaak. Als er iets belangrijks verdwijnt, heb je
een fout gemaakt.

## Klaar en tijd over?

Open de website van Syntra of van je werk, en doe dezelfde drie controles. Je gaat minstens één
overtreding vinden.
