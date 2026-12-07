# Oefening 3: Reflectie op kwaliteit en veiligheid

> ± 15 minuten · individueel · schriftelijk, in je eigen woorden

Korte schrijfoefening, en de enige van de module waar geen code bij hoort. Op het examen zit een
reflectiegesprek, en dit is de oefening daarvoor.

---

## De drie vragen

Schrijf voor elke vraag een halve pagina. Geen bullet points, doorlopende tekst.

**Vraag 1.** Je hebt vanavond vijf beveiligingsfouten gezien. Welke daarvan zou jij het makkelijkst
zelf maken, en waarom? Wees eerlijk: de vraag is niet welke het ergste is, maar welke het meest
waarschijnlijk in jouw code zou sluipen.

**Vraag 2.** Je hebt in deze module geleerd dat de frontend van de gebruiker is en de server van
jou. Noem één ding dat je tot nu toe in de frontend deed en dat eigenlijk op de server hoort.
Als je niets kan vinden: noem één ding dat je in de toekomst niet in de frontend gaat doen.

**Vraag 3.** Je hebt een formulier gebouwd dat om vijf gegevens vraagt. Kies één van die vijf en
verdedig waarom je het vraagt. Kies dan een tweede en schrap het, met een reden.

## Waarom deze oefening

De examenrubric heeft een criterium "inzicht zonder AI", en de gespreksvragen zijn van de vorm
"waarom heb je dit gekozen" en "welke alternatieven heb je overwogen". Wie alleen kan zeggen *wat*
hij gebouwd heeft, haalt dat criterium niet. Wie kan zeggen *waarom*, en *wat hij niet deed*, wel.

Dat is ook de reden dat deze oefening geen code heeft: schrijven over je eigen keuzes is een andere
vaardigheid dan ze maken, en je moet ze allebei kunnen.

## Hoe een goed antwoord eruitziet

Niet zo:

> Fout 1 is XSS en dat is gevaarlijk. Je moet textContent gebruiken in plaats van innerHTML.

Wel zo:

> Van de vijf fouten is fout 1 degene die ik zelf het makkelijkst zou maken. Ik gebruik
> `innerHTML` omdat het korter is, en omdat ik het gewend ben van voorbeelden op het internet. Het
> probleem is dat ik aan de code niet zie of de invoer van een gebruiker komt of niet: dezelfde
> regel is veilig voor een vaste tekst en onveilig voor een naam uit een formulier. Wat ik ga
> veranderen is niet alleen mijn code, maar mijn gewoonte: als er een variabele in de rechterkant
> staat, gebruik ik `textContent`.

Het verschil: het tweede antwoord gaat over **jou**, over je gewoonte, en over wat je gaat doen.
Dat is het niveau van het examen.

## Inleveren

Schrijf het in een bestand `reflectie.md` naast je integratieopdracht. In les 9 gebruik je het als
voorbereiding op het gesprek.
