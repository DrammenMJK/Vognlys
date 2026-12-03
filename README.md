# Vognlys

Vognbelysning for modelljernbane. KiCad 9-prosjekt.

## Skjema

![Skjema](docs/Vognlys.svg)

Skjemaet har tre kretser. Alle tar strøm fra hjulene via en likeretterbro ([B40D](https://www.digikey.no/en/products/detail/diotec-semiconductor/B40D/22192299)) og en elektrolyttkondensator:

1. **Prinsipp** (øverst): to grener, hver med formotstand og LED.
2. **Praktisk** (midten): formotstand og fire LED-er i serie.
3. **Praktisk** (nederst): formotstand og en Velleman 12V LED-stripe.

KiCad har ikke noe symbol for en LED-stripe. Symbolet for stripen (D9) er bare en illustrasjon.

## LED-stripe

1. Velleman 12V LED-stripe. Hver seksjon er 5 cm, med 3 LED-er i serie og en 180 ohm motstand.
2. Ved 12V er spenningsfallet over motstanden ca. 3V, og seksjonen trekker ca. 17 mA (målt). Den lyser veldig sterkt.
3. Obs: med 15V dobles strømmen, og med 18V tredobles den.
4. 2-3 mA er nok. Spenningen over elektrolyttkondensatoren er ca. 20V, og formotstanden skal ta spenningen over stripen ned til ca. 8-9V.
5. Alternativ: koble 2 seksjoner på 5 cm i serie, pluss en formotstand.

## LED-buffer

Kondensatoren holder lyset oppe når vognen mister kontakt med skinnene, for eksempel på skitne skinner, i sporveksler og ved skinneskjøter.

![LED-buffer](docs/led_buffer_plot.png)

Plottet viser hvor lenge kondensatoren holder LED-ene tent:

1. Tre paneler, for 3, 5 og 10 LED-er i parallell, hver med egen formotstand.
2. X-aksen er strømmen per LED ved full spenning, 1-10 mA.
3. Y-aksen er tiden kondensatoren bruker på å falle fra 20V til 10V, i sekunder (logaritmisk skala).
4. Én kurve per kondensatorverdi: 100, 220, 470, 1000, 2200 og 4700 µF. Mørkere blå er større kondensator.
5. Den stiplede linjen er målet på 0,1 s, som er et typisk strømbrudd fra skitne skinner, sporveksler og skinneskjøter.

Forutsetninger:

1. Kondensatoren er ladet til 20V, og så forsvinner kontakten med skinnene helt.
2. LED-ens spenningsfall er konstant 2,5V.
3. Formotstanden er R = (20 - 2,5) / I, dimensjonert for valgt strøm ved 20V.
4. Grensen er 10V. Der er strømmen ca. 43 % av nominell, så LED-ene lyser svakere, men er fortsatt tent.

Tiden er t = C · (20 - Vf) / (N · I) · ln((20 - Vf) / (10 - Vf)), der N er antall LED-er og I er strømmen per LED.

Konklusjon:

1. Tiden øker med C / (N · I). Færre LED-er eller mindre strøm per LED gir like mye som en større kondensator.
2. 10 LED-er på 5 mA: 220 µF gir 0,065 s (for kort), 470 µF gir 0,14 s, og 1000 µF gir 0,30 s. Anbefalt: 1000 µF, som gir 3 ganger margin.
3. Moderne LED-er lyser ofte sterkt nok på 1-2 mA. Ved 2 mA holder 1000 µF 10 LED-er tent i ca. 0,74 s.

Praktisk:

1. Bruk en kondensator med spenningsklasse 25V. Klubben kjører på 14V rms.
2. På DCC: bruk likeretterbro.
3. Sett ca. 100 ohm mellom likeretterbroen og kondensatoren, og koble LED-ene over kondensatoren. Når boosteren slår på strømmen igjen, for eksempel etter en kortslutning, lader alle vognene kondensatorene samtidig. Motstanden begrenser startstrømmen, så boosteren ikke tror det er en ny kortslutning.
4. Hele LED-strømmen går gjennom motstanden og gir et spenningsfall: 10 LED-er på 2 mA gir 20 mA, som er 2V over 100 ohm.
5. På analog DC blir lyset svakere når farten går ned. Det hjelper ikke med en kondensator.

Plottet lages av `docs/led_buffer_plot.py` (konstantene `V0`, `V_END`, `VF`, `LED_COUNTS` og `CAPACITORS_UF` står øverst i skriptet). Skriptet trenger `matplotlib` og `numpy`, og skriver `led_buffer_plot.png` til arbeidsmappen:

```sh
cd docs
python led_buffer_plot.py
```

## Filer

| Fil                        | Innhold                             |
|----------------------------|-------------------------------------|
| `Vognlys.kicad_sch`        | Skjema                              |
| `Vognlys.kicad_pcb`        | Kretskort                           |
| `Vognlys.kicad_pro`        | Prosjektfil                         |
| `docs/Vognlys.svg`         | Skjemaet eksportert som SVG         |
| `docs/led_buffer_plot.png` | Plott av LED-bufferen               |
| `docs/led_buffer_plot.py`  | Skript som lager plottet            |
| `docs/elko_polaritet.svg`  | Polaritet på elektrolyttkondensator |

## Oppdatere skjemabildet

Kjør etter endringer i skjemaet:

```sh
kicad-cli sch export svg -o docs Vognlys.kicad_sch
```

## Komponenter

Med brolikeretteren får du vel en ca 20V DCV ut. Lysdiodene slutter å lyse på ca 3V. Og det blir selvfølgelig mindre etterhvert. Hver lysdiode trenger egentlig ikke mer enn ca 3 mA pr stk. Max 5mA. (Man sier de skal ha 20mA, men da blir du blendet.)
Kjører du 10stk, så har du 50 mA max.

Så med en 1000 uF/25V electrolytic capacitor så holder dette ca 0.5 sekunder.
Det er nok til at den lyser pent når den mister litt strømkontakt når den kjører.
Har du 5 dioder, så dobler tiden seg. Du trenger ikke mer enn det.

1000 µF er en rimelig en, men den er litt stor. Så du må kanskje ned i 470uF eller 220 uF.

Alle er 25V. Størrelse er diameter x høyde. Prisen er pr stk ved kjøp av 100 stk, uten mva.

| Kapasitans | Komponent                                                                                                  | Størrelse      | Pris    |
|------------|------------------------------------------------------------------------------------------------------------|----------------|---------|
| 1000 µF    | [Würth 860020475018](https://www.digikey.no/en/products/detail/w%C3%BCrth-elektronik/860020475018/5727072) | 10 x 21,5 mm   | kr 3,98 |
| 470 µF     | [Würth 860020474014](https://www.digikey.no/en/products/detail/w%C3%BCrth-elektronik/860020474014/5727068) | 8 x 13 mm      | kr 2,47 |
| 220 µF     | [Würth 860020474012](https://www.digikey.no/en/products/detail/w%C3%BCrth-elektronik/860020474012/5727066) | 8 x 13 mm      | kr 1,67 |
| 100 µF     | [Würth 860020473008](https://www.digikey.no/en/products/detail/w%C3%BCrth-elektronik/860020473008/5727062) | 6,3 x 12,5 mm  | $0,10   |

Prisen for 100 µF er hentet fra digikey.com i USD.

Likeretterbroen er en [Diotec B40D](https://www.digikey.no/en/products/detail/diotec-semiconductor/B40D/22192299), 80V og 1A. Den koster kr 2,55 pr stk ved kjøp av 100 stk, uten mva.

Jeg kjøpte sist en eske fra AliExpress med et sett av forskjellige verdier. Kan være verdt det.
Ellers så kjøper du f.eks. 20 stk av hver størrelse og så ser du hva som passer i praksis.

## Polaritet på elektrolyttkondensatorer

![Polaritet på elektrolyttkondensator](docs/elko_polaritet.svg)

Elektrolyttkondensatorer har polaritet og må kobles riktig vei:

1. Minus er merket med en lys stripe med minustegn på siden av kondensatoren.
2. Beinet på minussiden er kortest, så lenge beina ikke er klippet.
3. Koble pluss til + på likeretterbroen og minus til −.
4. Koblet feil vei blir kondensatoren varm, og den kan lekke eller sprekke.
