**Introduksjon**
Hei. Mitt navn er Jøran Tvedt og jeg studerer Backend-utvikling ved Goxstad Akadamiet. Dette prosjektet er min eksamensbesvarelse for høstsemesteret 2026 og er skrevet i Python ved bruk av Flask og MySQL. 
Under følger instrukser for oppsett av appen, KI-dokumentasjon, test-dokumentasjon m.m. Bruk innholdsfortegnelsen under for å navigere deg rundt.

Lenke til videopresentasjon og refleksjon finner du her:
(to be added here)


<!-- TOC -->
<!-- TOC -->

**Opprette databasen som brukes i appen**
Komplett script for databasen med eksempeldata ligger i database.sql i database-mappen. Koble til din MySQL-kilde/container i ditt databaseverktøy, og kjør så hele scriptet. Databasen opprettes med eksempeldata. 

**Konfigurasjon og oppstart av appen**
### Opprett et virtuelt miljø

Åpne en terminal i prosjektmappen og kjør:

```powershell
python -m venv .venv
```

Aktiver miljøet i Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Eventuelt opprett miljøet fra din foretrukte IDE. Følg eventuell det verktøyets instruksjoner for å gjøre det. 

### Installer pakker fra `requirements.txt`

Sørg for at det virtuelle miljøet er aktivert, naviger til mappen med
`requirements.txt`, og kjør:

```bash
pip install -r requirements.txt
```

### Sett opp konfigurasjonsinnstillinger
Opprett filen '.env' inni 'src' mappen (**og husk å legge til .env i gitignore slik at du ikke commiter/pusher sensitiv data dersom du planlegger å lagre med git!**) kjøre eventuelt:
```bash
cp .env-example .env
```
Kopier innholdet i .env example og lim det inn i den nye .env filen. Fyll ut brukernavn og passord på databasen/containeren du kobler deg til. De resterende verdiene er standardverdier som i de fleste tilfelle fungerer "ut av boksen", men endre eventuelt disse verdiene dersom du har behov for det. 

Appen skal nå være klar for å kunne kjøres. Sørg for at du i \Flask-eksamen\src i terminalen, eventuelt naviger deg dit og kjør: 
```powershell
python app.py
```

I terminalen får du opp to lenker/ip-adresser som serveren kjører på (en lokal og en som kan kjøres fra container om ønskelig). Klikk på en av disse, eventuelt kopier og lim inn i nettleseren din for å åpne og ta i bruk appen. 

**KI-dokumentasjon:** 
Jeg har brukt Google Gemini i arbeidet med selve oppgaven og Pycharm Junie som hjelp for å ferdigstille denne README-filen. Instruksen til Gemini var klar: Gi meg pekepinner når jeg ber om hjelp, men aldri ferdig kode uten at jeg ettertrykkelig ber om det. 

Jeg brukte også KI til å lage en trinnvis plan for skriving av applikasjonen (uten å gi noe ferdig kode) som et hjelpeverktøy til å strukturere egen arbeidsflyt. 

Underveis i prossesen brukte jeg KI en del til feilsøking der hvor jeg ikke selv fant ut av feil og dets løsninger via relevant dokumentasjon, debugverktøy e.l. Av alle ting KI kan hjelpe med synes jeg dette er det aller mest nyttige. Der hvor man før
kanskje måtte spørre, og vente på svar, på nettfora som stackoverflow o.l. Kan man nå finne ut av ting svært raskt. Der hvor KI har hjulpet meg med dette har jeg alltid bedt om utvidet forklaring for å forstå feilkilden bedre og i mange tilfeller lært noe nytt. 

*Feil/delvis feil KI har oppgitt i noen av forslagene, og som jeg i noen av tilfellene har endret eller vurdert annerledes*: 
- KI mente jeg ikke burde ha lenke(<a>) inni <button> i stay_form.html for da ville den registrere det som en submit i skjema. Jeg påpekte at button ligger utenfor skjemaet, og den ga meg rett i det og at det ikke ville registrere det som submit. KI pekte deretter på brukervennlighet som et annet argument for å ikke legge lenke inni button som jeg så på som et bedre poeng. Indirekte forbedring ved å legge det til bootstrap class i stedet. 
- I HTML syntaks i stay-form fikk jeg hjelp av KI til utviklingen av nedtrekksmeny for å velge dyr. Siden videreutviklet jeg denne delen av koden til også å vise hvilket type dyr (species) det er og navn på eier for å gjøre det enkelt for bruker å skille disse i tilfeller hvor flere dyr deler samme navn. 
- KI ville at jeg skulle sjekke for (if not stay_id: return None) i get_stay metoden i stay_repository, i tilfelle brukeren ikke passerte inn en verdi. Jeg pekte på at dette fremsto unaturlig når jeg ikke har hatt behov for å gjøre det, for eksempel i delete_stay. KI korrigerte seg, og var enig i at det ikke var nødvendig da andre deler av koden håndterer den biten (f.eks routen i flask som trenger en heltallsverdi for å gå videre og som sender feilmelding viss ikke.).
- KI ville også at jeg skulle ha stay_id=None i Stay klassen som jeg mener ikke er nødvendig siden stay_id opprettes automatisk i databasen, og vi ikke skal gjøre manuelle endringer på det i denne appen. Databasespørringen endres ikke selv om vi ikke tar med stay_id som en verdi i Stay klassen. 

*Eksempler på forbedringer jeg har gjort som følge av forslag fra KI:*:
- CHECK constraint på daily_rate i databasen for å unngå negativ prissetting. 
- CHECK constraint på check_out og check_in i databasen for å unngå at innsjekk er senere enn utsjekk.
- FLASH-message i CRUD-metodene. KI lærte meg at Flask har en innebygd metode for å vise en melding ved redirect, da jeg ikke fikk det til på måten jeg forsøkte først (legge inn message="relevant tilbakemnelding til brukeren her" som parameter i redirect())
- La Stay.__init__ selv kalle den statiske validate_dates metoden
- if statement i room_check metoden for at ikke koden skal blokkere dato-endringer for det samme oppholdet. 

*HTML*:
- KI har også gitt mye god hjelp til HTML-syntaks og kodeblokker, for eksempel i stay_form for hvordan legge til select-statement for å kunne velge blant de ulike dyrene som skal legges til nytt opphold. HTML har ikke vert undervist i særlig utstrekning dette studiet, så her har KI vært til stor nytte. 

Til syvende og sist har KI hatt betydelig innvirkning på den ferdige koden. Men, ikke uten at jeg alltid har gjort solide forsøk på å løse og/eller finne ut av ting selv. Jeg har nesten skrivd all koden selv, selv om KI i enkelte kodeblokker har gitt mer veiledning og forbedringsforslag enn andre. 

**Løsningsbeskrivelse:**

Oppgave 1:
Forklaring av diagrammet: 
Oppretting av tabellene har fulgt vedlagt ER-diagram, men med noen få tillegg. 'phone' og 'email' har fått unique-constraint 
slik at ikke flere eiere kan ha samme telefonnummer eller e-postadresse. Som nevnt i KI-dokumentasjon la jeg også inn en CHECK-constraint under rooms for å 
passe på at daily_rate ikke kan ha negative verdier og check_out/check_in i stays for å passe på at innsjekk ikke kan skje etter utsjekk.. Jeg la også til en UNIQUE-constraint på room_number for at ikke flere rom skal kunne ha samme nummer. 
Jeg vurderte å legge inn DEFAULT verdi på room_type under rooms og å fjerne 'NOT NULL' fra breed under pets, men lot være da disse tabellene
kun har data som jeg legger inn manuelt fra databasescriptet uansett. Dersom jeg i oppgaven skulle kunne gjøre CRUD-operasjoner på 
pets og rooms fra flask-applikasjonen ville jeg kanskje vurdert dette annerledes. 

Ellers har jeg fulgt diagrammet og hvilke nøkler som refererer til hvilke tabeller i database-scriptet, slik at det alltid oppretter tabeller
som blir referert til i en annen tabell først.

Oppgave 2: 

I korte trekk bygger Flask-applikasjonen og alle rutene/funksjonene på 3 klasser. En Stay-klasse i models som har tilsvarende attributter som kolloner i stays-tabellen i databasen som blir brukt til å opprette eller endre på opphold. 
Videre en database-klasse som har en konfigurasjons-dictionary som attributt og en connect-metode. Connectmetoden brukes så i StayRepository klassen som tilkobling til databasen og på den måten unngår at vi må gjenta det samme tilkoblingsmønsteret for hver metode (eller funksjoner uten StayRepository-klassen.)
I app.py kan man da opprette et object ( stay_repository = StayRepository(Database(DATABASE_CONFIG)) ) som er enkelt tilgjengelig i appens rutefunksjoner. 
 

Oppgave 3: 
Lenke til videopresentasjon og refleksjon finner du øverst i denne .md filen. 



**tester:**

| funksjon/metode  | Type test  | Inndata  | Forventet resultat   | Faktisk resultat   |
|---|---|---|---|---|
| delete_stay  | Gyldig  | stay_id  | opphold slettes fra stays i databasen og vises ikke lenger i listen over opphold i applikasjon eller i database.   | Som forventet. Kontrollsjekket med spørring opp mot databasen.   |
|  add_stay | Ugyldig   | dato for innsjekk, senere enn utsjekk   | Enten at det fanges opp av error i app.py eller at appen kræsjer   | Appen kræsjer med mysql.connector.error uten redirect.   |
|  add_stay | Gyldig   | dato for innsjekk, senere enn utsjekk   | Enten at det fanges opp av error i app.py eller at appen kræsjer  | Fanges opp av error i app.py denne gangen etter å rettet på kode. Videresendes til /feedback med relevant tilbakemelding på hva som gikk galt til bruker.    |
|  edit_stay/add stay | Ugyldig   | reservere samme rom innenfor samme tidsrom som annet opphold  | rommet reserveres og to ulike dyr registreres på samme rom innenfor samme periode   | Som forventet. Lager metode som validerer/sjekker om rom er opptatt.   |
|  edit_stay/add stay | Ugyldig   | reservere samme rom innenfor samme tidsrom som annet opphold  | rommet reserveres ikke. Videresendes til feedback som forteller bruker hva som gikk galt.    | Som forventet. MEN, i edit-stay gjør det også at jeg ikke kan endre samme reservasjon innenfor samme periode. Jobber med løsning.     |
|  edit_stay | Gyldig   | reservere samme rom innenfor samme tidsrom med for opphold  | Oppholdet endres som det skal.     | Som forventet.      |
|  add_stay | Gyldig   | reservere et rom med tomt datofelt (høyreklikker i nettleser, undersøk og fjerner "required" value fra datofeltet). | Sendes til /feedback med feilmelding om at feltet må fylles ut.    | Som forventet.      |

**Kjente feil og begrensninger**
Den ferdige appen har klare begrensninger i hva det fiktive Dyrepensjonatet faktisk kan gjøre av administrering. Den må ikke ses på som en "produksjonsklar" app. Men, mer som som en demonstrasjon av de fire CRUD-elementene. 
Appen tillater ikke å legge til nye dyr og eiere, og viser ikke pris for opphold e.l. Sånn sett er det store deler av databasen og dens tabeller/egenskaper som ikke tas i bruk i selve appen. 

I oppgaven har jeg benyttet HTML inheritance, hvor de ulike HTML-filene bygger på en base. Jeg har også, av egen nysgjerrighetsskyld forsøkt å "style" litt med bootstrap css med varierende hell. Dette er ikke ment som
et forsøk på å pynte på oppgaven, men som en del av egen læring og nysgjerrighet. Denne delen av løsning har klart forbedringspotensiale, rent presentasjonsmessig. Men, da styling ikke er et krav i oppgaven har jeg valgt å ikke prioritere dette i særlig grad. I en ferdig løsning ville jeg for eksempel ikke hatt en svart/hvit tabell i oversikten over opphold og skjemaene for å opprette/endre på opphold.

Løsningen har også begrensninger hva gjelder brukervennlighet og universell utforming, noe som normalt ville vært noe jeg hadde prioritert høyt i en ekte løsning.

Appen har også feil/begrensning i at det ikke finnes noen historikk over tidligere opphold, som ville gjort det tilnærmet umulig for en bruker å finne igjen historisk data, så snart et opphold er slettet fra systemet. 

