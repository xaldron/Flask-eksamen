KI-dokumentasjon:

Brukt KI til å lage en trinnvis plan for skriving av applikasjonen (uten å gi noe ferdig kode)

Feil/delvis feil: 
- KI mente jeg ikke burde ha lenke(<a>) inni button for da ville den registrere det som en submit i skjema. Jeg påpekte at button ligger utenfor skjemaet, og den ga meg rett i det. Påpekte deretter brukervennlighet som annen grunn til å ikke legge lenke inni button som er et bedre poeng. Indirekte forbedring ved å legge det til bootstrap class i stedet. 
- I HTML syntaks i stay-form foreslo ikke KI at jeg skulle ha med navn på dyrets eier i nedtrekksmeny, selv om jeg har denne med i stay_repository metoden som legger til opphold/add_stay. (Senere også lagt til type dyr/sepcies.)
- KI ville at jeg skulle sjekke for (if not stay_id: return None) i get_stay metoden i stay_repository, i tilfelle brukeren ikke passerte inn en verdi. Jeg pekte på at dette fremsto unaturlig når jeg ikke har hatt behov for å gjøre det, for eksempel i delete_stay.KI korrigerte seg da, og var enig i at det ikke var nødvendig da andre deler av koden håndterer den biten uansett (f.eks routen i flask som treng ein heiltalsverdi for å gå videre og som sender feilmelding om ikkje.).
- KI ville også at jeg skulle ha stay_id=None i Stay klassen som jeg mener ikke er nødvendig siden stay_id opprettes automatisk i databasen, og vi ikke skal gjøre manuelle endringer på det i denne appen. Databasespørringen endres ikke selv om vi ikke tar med stay_id som en verdi i Stay klassen. 

Forbedringer:
- CHECK constraint på daily_rate for å unngå negativ prissetting. 
- CHECK constraint på check_out og check_in for å unngå at innsjekk er senere enn utsjekk.
- FLASH-message i CRUD-metodene. KI lærte meg at Flask har en innebygd metode for å vise en melding ved redirect, da jeg ikke fikk det til på måten jeg forsøkte først (legge inn message="relevant tilbakemnelding til brukeren her" som parameter i redirect())
- La Stay.__init__ selv kalle den statiske validate_dates metoden
- if statement i room_check metoden for at ikke koden skal blokkere dato-endringer for det samme oppholdet. 

Feilsøking: 
Hjelp til generell feilsøking der jeg ikke selv fant ut av feil via dokumentasjon, debug e.l.

HTML:
- Hjelp til HTML-syntaks og kodeblokker, der hvor jeg ikke kan så mye HTML. For eksempel i stay_form for hvordan legge til select-statement for å kunne velge blant de ulike dyrene som skal legges til nytt opphold

Oppgave 1:
Forklaring av diagrammet: 
Oppretting av tabellene har fulgt vedlagt ER-diagram, men med noen få tillegg. 'phone' og 'email' har fått unique-constraint 
slik at ikke flere eiere kan ha samme telefonnummer eller e-postadresse. Som nevnt i KI-dokumentasjon la jeg også inn en CHECK-constraint under rooms for å 
passe på at daily_rate ikke kan ha negative verdier og check_out/check_in i stays for å passe på at innsjekk ikke kan skje etter utsjekk.. Jeg la også til en UNIQUE-constraint på room_number for at ikke flere rom skal kunne ha samme nummer. 
Jeg vurderte å legge inn DEFAULT verdi på room_type under rooms og å fjerne 'NOT NULL' fra breed under pets, men lot være da disse tabellene
kun har data som jeg legger inn manuelt fra databasescriptet uansett. Dersom jeg i oppgaven skulle kunne gjøre CRUD-operasjoner på 
pets og rooms fra flask-applikasjonen ville jeg nok vurdert det annerledes. 

Ellers har jeg fulgt diagrammet og hvilke nøkler som refererer til hvilke tabeller i database-scriptet, slik at det alltid oppretter tabeller
som blir referert til i en annen tabell først. 





tester:

| funksjon/metode  | Type test  | Inndata  | Forventet resultat   | Faktisk resultat   |
|---|---|---|---|---|
| delete_stay  | Gyldig  | stay_id  | opphold slettes fra stays i databasen og vises ikke lenger i listen over opphold i applikasjon eller i database.   | Som forventet. Kontrollsjekket med spørring opp mot databasen.   |
|  add_stay | Ugyldig   | dato for innsjekk, senere enn utsjekk   | Enten at det fanges opp av error i app.py eller at appen kræsjer   | Appen kræsjer med mysql.connector.error uten redirect.   |
|  add_stay | Gyldig   | dato for innsjekk, senere enn utsjekk   | Enten at det fanges opp av error i app.py eller at appen kræsjer  | Fanges opp av error i app.py denne gangen etter å rettet på kode. Videresendes til /feedback med relevant tilbakemelding på hva som gikk galt til bruker.    |
|  edit_stay/add stay | Ugyldig   | reservere samme rom innenfor samme tidsrom som annet opphold  | rommet reserveres og to ulike dyr registreres på samme rom innenfor samme periode   | Som forventet. Lager metode som validerer/sjekker om rom er opptatt.   |
|  edit_stay/add stay | Ugyldig   | reservere samme rom innenfor samme tidsrom som annet opphold  | rommet reserveres ikke. Videresendes til feedback som forteller bruker hva som gikk galt.    | Som forventet. MEN, i edit-stay gjør det også at jeg ikke kan endre samme reservasjon innenfor samme periode. Jobber med løsning.     |
|  edit_stay | Gyldig   | reservere samme rom innenfor samme tidsrom med for opphold  | Oppholdet endres som det skal.     | Som forventet.      |
|  add_stay | Gyldig   | reservere et rom med tomt datofelt (høyreklikker i nettleser, undersøk og fjerner "required" value fra datofeltet). | Sendes til /feedback med feilmelding om at feltet må fylles ut.    | Som forventet.      |
