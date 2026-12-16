# Oefening 3: Het formulier testen zonder muis

> ± 15 minuten · individueel · je hebt je eigen formulier van oefening 1 nodig

Korte, harde oefening. Je test je eigen formulier zoals iemand het gebruikt die geen muis kan
gebruiken. Dit is de test die een keuring het eerst doet, en hij kost je een kwartier.

---

## De regel

**Je muis gaat van tafel.** Letterlijk: schuif hem weg, of leg je hand naast je toetsenbord.
Je mag hem niet aanraken tot de oefening klaar is.

## De test

1. Klik bovenaan in de adresbalk van je browser. Dat mag, dat is de enige klik.
2. Druk nu enkel op **Tab**, en op **Shift+Tab** om terug te gaan.
3. Vul het hele formulier in met je toetsenbord.

Vul deze tabel in terwijl je gaat:

| Controle | Ja of nee | Waar het misging |
|---|---|---|
| Raak je elk invulveld? | | |
| Zie je bij elke stap waar je focus staat? | | |
| Is de volgorde logisch (van boven naar beneden)? | | |
| Kan je de keuzelijst met het toetsenbord openen en sluiten? | | |
| Kan je het selectievakje aanvinken met de spatiebalk? | | |
| Geraak je bij de knop, en werkt Enter? | | |
| Komt de foutmelding in beeld als je een veld fout invult? | | |

## Waar het bijna altijd misgaat

Drie dingen die je gaat vinden, en ze zijn alle drie te repareren met HTML of een paar regels CSS:

| Wat je ziet | Oorzaak | Oplossing |
|---|---|---|
| Je ziet niet waar je staat | `outline: none` in de CSS | `:focus-visible` met een eigen ring |
| Je slaat een veld over dat je wel ziet | het veld is met de muis bereikbaar maar niet met Tab, of de volgorde klopt niet | kijk of er een `tabindex` staat die het verstoort |
| De foutmelding verschijnt maar je hoort niets | geen `role="alert"` op de melding | `role="alert"` toevoegen |

## De tweede test: voorlezen

Zet de voorleesfunctie van je browser aan, of gebruik een schermlezer als je die hebt. Ga met Tab
door je formulier en luister naar wat er gezegd wordt bij elk veld.

Je wil dit horen:

> "Titel van de taak, invoerveld, verplicht"

En niet dit:

> "Invoerveld"

Als je het tweede hoort, heeft je veld geen naam. Ga terug naar de `label` en de `for`.

## Wat je moet kunnen zeggen

Na deze oefening moet je drie dingen kunnen uitleggen, in één zin elk:

1. Waarom een foutmelding niet enkel een rode rand mag zijn.
2. Waarom `outline: none` een fout is en niet een stijlkeuze.
3. Waarom je een veld nooit mag benoemen met alleen een `placeholder`.

Dat zijn precies de drie vragen die op het examen onder het onderdeel toegankelijkheid kunnen
komen.

## Klaar en tijd over?

Doe dezelfde test op het formulier van je bank, van je energieleverancier of van je werk. Je gaat
dingen vinden die al jaren fout zijn. Dat is geen reden tot wanhoop: het is de reden dat hier
iemand voor betaald wordt.
