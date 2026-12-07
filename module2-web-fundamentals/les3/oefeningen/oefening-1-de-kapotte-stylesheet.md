# Oefening 1: Zes fouten in een stylesheet

> ± 35 minuten · in duo's · je hebt `kapot.html` en `kapot.css` nodig

Een stylesheet waarin zes dingen niet werken. Elke fout staat in een commentaarblok dat zegt
wat het effect **moet** zijn. Jij zorgt dat het klopt, en je gebruikt het Elements-paneel in
plaats van te gokken.

Dit is de belangrijkste vaardigheid van de avond. Een stylesheet die niet werkt, is bijna nooit
een raadsel: je ziet het in het paneel.

---

## Werkwijze

Open `kapot.html` in de browser en in VS Code. Open het Elements-paneel en klik een element aan.
Rechts staan alle regels die erop van toepassing zijn. Wat doorgestreept is, verliest.

Herlaad na **elke** fix. Niet na alle zes.

## De zes fouten

| # | Wat er moet gebeuren | Waar je het ziet |
|---|---|---|
| 1 | De `h1` wordt donkerblauw | de titel is zwart, en in het paneel staat de regel er wel |
| 2 | De inleiding krijgt een gele achtergrond | geen achtergrond, en in het paneel staat de regel níet |
| 3 | De kaarten worden samen 300 pixels breed, met 16 pixels ruimte binnenin | ze zijn 302 breed en de tekst plakt tegen de rand |
| 4 | De drie links staan naast elkaar | ze staan onder elkaar, en de regel in de stylesheet doet niets |
| 5 | De afbeelding wordt nooit breder dan de kaart | ze loopt eruit, ook al is de kaart 300 breed |
| 6 | De voettekst wordt kleiner en grijzer | hij blijft zwart en 16 pixels, terwijl er een regel voor bestaat |

## Wat je nodig hebt

Je hebt vanavond zeven dingen geleerd, en deze oefening gebruikt ze allemaal:

- een **puntkomma** die ontbreekt of op de verkeerde plek staat (fout 1)
- een **eigenschapsnaam** die verkeerd gespeld is: de browser slikt hem en zegt niets (fout 2)
- **padding** en **`box-sizing: border-box`** (fout 3)
- een **selector** die niet overeenkomt met de html (fout 4)
- **`max-width: 100%`** in plaats van een vaste breedte (fout 5)
- **specificiteit**: een sterkere selector wint, ook als hij lager staat (fout 6)

## Controleren

Na alle zes fixes:

```javascript
getComputedStyle(document.querySelector('h1')).color            // donkerblauw
getComputedStyle(document.querySelector('.intro')).backgroundColor  // geel
document.querySelector('.kaart').getBoundingClientRect().width  // 300
getComputedStyle(document.querySelector('ul.links li')).display // inline-block
getComputedStyle(document.querySelector('main footer p')).color // grijs
```

En de belangrijkste: maak je venster smal. De afbeelding moet meekrimpen en binnen de kaart
blijven.

## Wat je zou moeten vinden

**Fout 1: `color #1a4d7a;` mist een dubbele punt.** De juiste regel is `color: #1a4d7a;`. De
browser gooit de hele declaratie weg en gebruikt de standaardkleur. In het Elements-paneel zie
je de regel met een geel driehoekje ernaast, en hij is doorgestreept.

**Fout 2: `backgroud` is verkeerd gespeld.** De eigenschap heet `background`. Dit is de
gemeenste van de zes, want de browser meldt **niets**: een onbekende eigenschap wordt gewoon
overgeslagen. Het enige wat je ziet is dat de regel niet in het paneel staat.

**Fout 3: twee dingen.** `padding: 16px` toevoegen, en `box-sizing: border-box` zetten. Zonder
dat laatste wordt de kaart 300 + 32 + 2 = 334 breed, want padding en rand komen bovenop de
`width`.

**Fout 4: de selector is `ul.link`, maar de html heeft `class="links"`.** De selector heet dus
`ul.links`. Dit is de fout die je het vaakst gaat maken: een selector die net niet klopt doet
helemaal niets, zonder enige melding.

**Fout 5: `width: 400px` moet `max-width: 100%` worden.** Met een vaste breedte is de
afbeelding altijd 400, ook als de kaart 300 is. Met `max-width` groeit ze nooit voorbij haar vak,
en krimpt ze mee als het scherm smaller wordt.

**Fout 6: `main footer p` is sterker dan `footer p`.** Eén element meer in de selector wint. De
oplossing is niet om er `!important` bij te zetten, maar om de onderste regel weg te halen of
om de bovenste specifieker te maken. Kies en kan het uitleggen.

## Klaar en tijd over?

De `footer` staat per ongeluk binnen de `main`. Dat is de oorzaak van fout 6, en het is ook een
structuurfout: een voettekst hoort geen kind van de hoofdinhoud te zijn. Zet hem buiten de
`main` en kijk of fout 6 dan vanzelf verdwijnt. Dat is de brug naar les 8, waar structuur en
opmaak samen beoordeeld worden.
