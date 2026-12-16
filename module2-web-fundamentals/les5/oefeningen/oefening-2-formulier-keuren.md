# Oefening 2: Een formulier keuren

> ± 30 minuten · in duo's · je hebt `te_keuren_formulier.html` nodig

Het taakformulier van deze app: het werkt, en het is op negen punten fout. Jij gaat het keuren, en
dan verbeteren. Dit is precies wat er op het examen gevraagd wordt bij het onderdeel formulieren.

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
| 1 | De titel heeft alleen een placeholder, geen label | geen `label`, dus de zichtbare naam verdwijnt zodra je typt |
| 2 | De deadline heeft alleen een placeholder, geen label | idem |
| 3 | Het prioriteitlabel is niet gekoppeld: geen `for`, geen `id` | klikken op "Prioriteit" doet niets, en in de Accessibility-tab staat er geen naam |
| 4 | Het categorielabel wijst naar `cat`, maar het veld heeft `id="categorie"` | één woord verschil, en de koppeling is weg |
| 5 | Alles is `type="text"` | `date` bestaat voor de deadline, en prioriteit en categorie horen een `select` te zijn |
| 6 | Niets is verplicht, terwijl er "verplicht" bij de notities staat | geen enkel `required` in de code |
| 7 | Er is geen enkele foutmelding, geen `aria-invalid`, geen `role="alert"` | vul onzin in, druk op OK, en er gebeurt niets |
| 8 | Er worden zes gegevens gevraagd die een taak niet nodig heeft | naam, e-mailadres, telefoonnummer, adres, postcode, geboortedatum, werkgever |
| 9 | De knop zegt "OK" | een knop hoort te zeggen wat er gebeurt |

Probleem 5, 7 en 8 zijn de zwaarste. Probleem 1 tot 4 zijn de makkelijkste om te vinden, en
probleem 8 is het enige dat je niet in de browser ziet: dat zie je door na te denken over wat
de taak echt vraagt.

Twee dingen om op te letten bij probleem 1 en 2. De Accessibility-tab geeft die twee velden
**wel** een naam, want de browser gebruikt de placeholder als naam. In de praktijk is dat geen
naam: de tekst is weg zodra er iets in het veld staat. En bij probleem 4 is het net andersom: het
label staat er wel, maar wijst naar een `id` dat niet bestaat, dus het veld heeft geen naam.

## Hoe je probleem 8 verantwoordt

Om een taak in je eigen lijst te zetten heb je één ding nodig: wat er moet gebeuren. Een deadline
is nuttig, een categorie ook. Punt.

Je hebt **niet** nodig: je naam, je e-mailadres, je telefoonnummer, je straat, je postcode, je
geboortedatum en je werkgever. De app is van jou, jij bent al binnen, en niets van dat alles
verandert iets aan de taak.

De GDPR-regel heet **dataminimalisatie**. De vraag die je op het examen moet kunnen beantwoorden:
*waarom vraag je dit, en wat gebeurt ermee?* Als je geen antwoord hebt, vraag je het niet.

## De correcte versie, kort

```html
<form action="#" method="post" novalidate>
  <label for="titel">Titel van de taak</label>
  <input type="text" id="titel" name="titel" required>

  <label for="deadline">Deadline</label>
  <input type="date" id="deadline" name="deadline" required>

  <label for="prioriteit">Prioriteit</label>
  <select id="prioriteit" name="prioriteit">
    <option value="normaal">Normaal</option>
    <option value="hoog">Hoog</option>
    <option value="laag">Laag</option>
  </select>

  <label for="categorie">Categorie</label>
  <select id="categorie" name="categorie">
    <option value="">Kies een categorie</option>
    <option value="werk">Werk</option>
    <option value="prive">Privé</option>
    <option value="studies">Studies</option>
  </select>

  <label for="notities">Notities</label>
  <textarea id="notities" name="notities" rows="3"></textarea>

  <button type="submit">Taak toevoegen</button>
</form>
```

Zeven velden minder dan het origineel, en alles wat ertoe doet zit erin.

## Klaar en tijd over?

Vergelijk het aantal velden voor en na. Het origineel heeft er twaalf, de correcte versie vijf.
Vraag je af wat dat betekent voor het aantal mensen dat het formulier afmaakt. Dat is geen
theorie: elk veld dat je toevoegt, kost je gebruikers.

En de tweede vraag: welke van die vijf zijn echt nodig om de taak te doen? Als je er drie van
schrapt, wat gaat er dan mis?
