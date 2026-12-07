# Oefening 1: Vijf fouten in een klantportaal

> ± 35 minuten · in duo's · je hebt `onveilige_code.html` nodig

Een klein klantportaal met **vijf** beveiligingsproblemen. Ze zijn allemaal vanavond aan bod
gekomen, en je kan ze alle vijf vinden zonder iets te installeren.

Dit is de oefening die het dichtst bij het examen staat: risico's herkennen in voorbeeldcode.

---

## Stap 1: Spelen met de pagina

Open `onveilige_code.html` in de browser en probeer dit:

1. Plaats een reactie met de tekst `<img src=x onerror="alert('xss')">`.
2. Open de console en typ `verwijderAlleKlanten()`.
3. Open de console en typ `API_SLEUTEL`.
4. Verander het aantal naar 3 en kijk naar het totaal. Verander dan in de console de prijs, en
   kijk of de berekening nog klopt.
5. Open het Elements-paneel en zoek de knop met `hidden`.

Vul in wat er gebeurde:

| # | Wat je deed | Wat er gebeurde |
|---|---|---|
| 1 | | |
| 2 | | |
| 3 | | |
| 4 | | |
| 5 | | |

## Stap 2: Benoemen

Vul de tabel in. Voor elke fout: wat is het risico, en wat is de oplossing?

| # | De fout | Het risico | De oplossing |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |
| 4 | | | |
| 5 | | | |

## Stap 3: Verbeteren

Maak `veilig.html` en los alle vijf op. Je mag de functionaliteit niet veranderen: een bezoeker
moet nog steeds een reactie kunnen plaatsen en een bestelling kunnen doen.

## Wat je zou moeten vinden

| # | De fout | Het risico | De oplossing |
|---|---|---|---|
| 1 | `p.innerHTML = '<strong>' + naam + '</strong>: ' + tekst` | **XSS**. De invoer wordt als html geïnterpreteerd, dus `<img onerror>` voert code uit met de rechten van je pagina | de invoer als tekst behandelen, niet als html |
| 2 | De client berekent `totaal` en stuurt het mee | de gebruiker bestelt 10 stoelen voor 1 euro | de server berekent de prijs opnieuw uit product en aantal |
| 3 | `API_SLEUTEL` staat in de JavaScript | iedereen kan hem lezen, en dus de api gebruiken | de sleutel hoort op de server, nooit in de browser |
| 4 | `localStorage.getItem('isBeheerder')` als toegangscontrole | iedereen typt `localStorage.setItem('isBeheerder','1')` in de console | de controle hoort op de server, bij elke aanvraag |
| 5 | `<button hidden>` | `hidden` verbergt, het beveiligt niet: attribuut weghalen in het paneel volstaat | geen enkele adminfunctie in de frontend; de server weigert |

### Hoe je fout 1 oplost

```javascript
// fout
p.innerHTML = '<strong>' + naam + '</strong>: ' + tekst;

// goed: elementen maken, en de invoer als tekst zetten
const sterk = document.createElement('strong');
sterk.textContent = naam;
p.appendChild(sterk);
p.appendChild(document.createTextNode(': ' + tekst));
```

Dat is meer regels, en het is de enige juiste manier. `innerHTML` met invoer van een gebruiker is
de bekendste beveiligingsfout in de webgeschiedenis, en hij staat nog steeds in de top tien.

Er is een tweede oplossing die ook goed is: alles in één keer met `textContent`, en de naam niet
vet maken. Dan verlies je de opmaak, maar win je de veiligheid. Voor een gastenboek is dat een
prima ruil.

### Hoe je fout 2, 3 en 4 oplost

Ze hebben alle drie hetzelfde antwoord, en dat is de les van de avond:

> **De frontend is van de gebruiker. Alles wat je daar neerzet, is te lezen en te veranderen.**

- **Fout 2:** de client stuurt alleen `product` en `aantal`. De server zoekt de prijs op en
  berekent het totaal. De client rekent voor het gemak, de server rekent voor het geld.
- **Fout 3:** de sleutel verhuist naar de server. De browser vraagt aan jouw eigen api, en jouw api
  praat met de betaaldienst. De browser ziet de sleutel nooit.
- **Fout 4:** de check verhuist naar de server. De browser mag hem ook doen (voor de gebruikers-
  ervaring), maar de server doet hem opnieuw, bij elke aanvraag. Een check in de browser is een
  hint, geen beveiliging.

## De vraag die je op het examen moet kunnen beantwoorden

Voor elke fout: **wie kan dit misbruiken, en wat heeft hij dan?**

Bij fout 1: iedereen die de pagina bezoekt, en hij kan alles wat jouw pagina kan.
Bij fout 3: iedereen die de pagina opent, en hij heeft je betaalsleutel.
Bij fout 4: iedereen die de console opent, en hij is beheerder.

Dat is de vorm van antwoord die punten oplevert. Niet "dit is onveilig", maar "wie, en wat dan".

## Klaar en tijd over?

Zoek in je eigen oefeningen van les 5 naar `innerHTML`. Als je het gebruikt hebt met invoer van een
gebruiker, heb je net je eigen XSS geschreven. Dat is geen schande: het overkomt iedereen één keer.
