# Oplossingen voor les 4 · Flexbox en responsief ontwerp

Open de HTML-bestanden in je browser vanuit een lokale kopie van deze repository.

## 1. Een pagina die op elk scherm werkt

[Opdracht](../oefeningen/oefening-1-van-niets-naar-flexbox.md) · [Oplossing](responsief.html)

De startpagina vraagt op een iPhone SE 1132 pixels en de header is 1100 pixels breed. Op 1200
pixels staan er twee kaarten naast elkaar, terwijl er drie moeten passen. De afbeelding is
400 pixels breed en steekt uit haar kaart van 340 pixels.

De viewport-meta laat de browser de echte schermbreedte gebruiken. De containers krijgen een
maximumbreedte en de afbeeldingen schalen mee met hun kaart. De kaarten beginnen met één per rij.
Vanaf 600 pixels passen er twee en vanaf 900 pixels drie. Voor de berekening van de kaartbreedte trekt de CSS de
tussenruimtes af van de rijbreedte.

| Viewport | Kaarten per rij | Horizontale overloop |
|---|---:|---|
| 375 px | 1 | Geen |
| 768 px | 2 | Geen |
| 1200 px | 3 | Geen |

## 2. De vijf eigenschappen inoefenen

[Opdracht](../oefeningen/oefening-2-flexbox-oefenen.md) · [Oplossing](flex-oefening.html)

Het bestand toont alle zes opdrachten onder elkaar. Meet bij opdracht 5 de drie breedtes in
DevTools. Met `flex: 1` op de buitenste blokken en `flex: 2` op het middelste verdeelt Flexbox
de beschikbare ruimte ongeveer in de verhouding 1:2:1. De randen tellen mee in de gemeten
breedte, waardoor de verhouding iets kan afwijken. Verklein voor opdracht 6 het venster tot onder
600 pixels om de blokken onder elkaar te zien.

## 3. Toegankelijkheid in styling

[Opdracht](../oefeningen/oefening-3-toegankelijkheid-in-styling.md) · [Oplossing](focus-en-contrast.html)

- **Focus.** Eén regel met `a:focus-visible` geeft elke link in beide groepen dezelfde zichtbare
  ring. Druk meermaals op Tab om de vier links te doorlopen.
- **Contrast.** `#767676` op wit geeft ongeveer 4,54:1 en haalt de vereiste 4,5:1 voor gewone
  tekst. De tweede paragraaf gebruikt donkerder grijs.
- **Inhoud.** Zet tekst als HTML op de pagina, zodat bezoekers die kunnen selecteren, vergroten
  en laten voorlezen. Een link met `display: none` verdwijnt uit de tabvolgorde en uit de
  toegankelijkheidsboom. Laat belangrijke navigatielinks zichtbaar en bereikbaar.
