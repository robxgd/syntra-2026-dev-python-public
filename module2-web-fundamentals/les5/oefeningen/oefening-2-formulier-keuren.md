# Oefening 2: Een formulier keuren

> ± 30 minuten · in duo's · je hebt `te_keuren_formulier.html` nodig

Een inschrijfformulier dat werkt en dat op negen punten fout is. Jij gaat het keuren, en dan
verbeteren. Dit is precies wat er op het examen gevraagd wordt bij het onderdeel formulieren.

---

## Stap 1: Keuren zonder iets te veranderen

Open `te_keuren_formulier.html` in de browser en in VS Code. Vul de tabel in.

Werk in deze volgorde, en gebruik telkens het gereedschap dat erbij hoort:

| Vraag | Gereedschap |
|---|---|
| Hoeveel velden zijn er? | het Elements-paneel |
| Klik op elk label. Krijgt het juiste veld focus? | je muis, en dan Tab |
| Welke velden hebben geen naam? | de tab **Accessibility** in het paneel |
| Kunnen er ongeldige dingen verstuurd worden? | vul onzin in en druk op OK |
| Wordt er iets gevraagd dat niet nodig is? | lees het formulier als een gebruiker |

Vul je eigen tabel in:

| # | Wat er mis is | Waar je het ziet |
|---|---|---|
| | | |

Er zijn **negen** problemen. Vind je er minder, dan heb je een controle overgeslagen.

## Stap 2: Verbeteren

Maak `gekeurd_formulier.html` en los alle negen op. Je mag niets weghalen dat de gebruiker moet
invullen, behalve de velden die er niet horen (dat is probleem 8, en daar moet je een keuze in
maken en verantwoorden).

## Stap 3: Opnieuw keuren

Doe dezelfde vijf controles op je eigen versie. Alles moet groen zijn.

## Wat je zou moeten vinden

De negen problemen, allemaal nagekeken in de browser:

| # | Probleem | Bewijs |
|---|---|---|
| 1 | Voornaam heeft alleen een placeholder, geen label | geen `label`, dus de naam van het veld verdwijnt zodra je typt |
| 2 | Achternaam heeft alleen een placeholder, geen label | idem |
| 3 | Het e-maillabel is niet gekoppeld: geen `for`, geen `id` | klikken op "E-mailadres" doet niets |
| 4 | Het telefoonlabel wijst naar `tel`, maar het veld heeft `id="telefnr"` | één letter verschil, en de koppeling is weg |
| 5 | Alles is `type="text"` | `email`, `date` en `tel` bestaan, en elk heeft eigen controle en eigen toetsenbord |
| 6 | Niets is verplicht, terwijl er "verplicht" bij het telefoonnummer staat | geen enkel `required` in de code |
| 7 | Er is geen enkele foutmelding, geen `aria-invalid`, geen `role="alert"` | vul onzin in, druk op OK, en er gebeurt niets |
| 8 | Er worden zes gegevens gevraagd die niet nodig zijn | adres, postcode, gemeente, geboortedatum, rijksregisternummer, telefoonnummer |
| 9 | De knop zegt "OK" | een knop hoort te zeggen wat er gebeurt |

Probleem 5, 7 en 8 zijn de zwaarste. Probleem 1 tot 4 zijn de makkelijkste om te vinden, en
probleem 8 is het enige dat je niet in de browser ziet: dat zie je door na te denken over wat
de taak echt vraagt.

## Hoe je probleem 8 verantwoordt

Voor elke cursusavond heb je nodig: wie je bent, hoe we je bereiken, en met hoeveel je komt.
Dat is een naam, een e-mailadres en een aantal. Punt.

Je hebt **niet** nodig: je straat, je postcode, je gemeente, je geboortedatum en je
rijksregisternummer. Dat laatste is een bijzondere categorie persoonsgegeven, en het is precies
het soort gegeven waar een datalek pijn doet.

Telefoonnummer is een twijfelgeval: de zaak kan het nodig vinden voor een last-minute
annulering. Als je het vraagt, maak het dan optioneel en zeg erbij waarom je het vraagt.

De GDPR-regel heet **dataminimalisatie**. De vraag die je op het examen moet kunnen beantwoorden:
*waarom vraag je dit, en wat gebeurt ermee?* Als je geen antwoord hebt, vraag je het niet.

## De correcte versie, kort

```html
<form action="#" method="post" novalidate>
  <label for="voornaam">Voornaam</label>
  <input type="text" id="voornaam" name="voornaam" required autocomplete="given-name">

  <label for="email">E-mailadres</label>
  <input type="email" id="email" name="email" required autocomplete="email">

  <label for="aantal">Met hoeveel personen kom je?</label>
  <input type="number" id="aantal" name="aantal" min="1" max="4" required>

  <button type="submit">Schrijf me in</button>
</form>
```

Vijf regels minder dan het origineel, en alles wat ertoe doet zit erin.

## Klaar en tijd over?

Vergelijk het aantal velden voor en na. Het origineel heeft er twaalf, de correcte versie drie.
Vraag je af wat dat betekent voor het aantal mensen dat het formulier afmaakt. Dat is geen
theorie: elk veld dat je toevoegt, kost je gebruikers.
