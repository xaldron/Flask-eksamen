KI-dokumentasjon:

Brukt KI til å lage en trinnvis plan for skriving av applikasjonen (uten å gi noe ferdig kode)

Feil/delvis feil: 
- KI mente jeg ikke burde ha lenke(<a>) inni button for da ville den registrere det som en submit i skjema. Jeg påpekte at button ligger utenfor skjemaet, og den ga meg rett i det. Påpekte deretter brukervennlighet som annen grunn til å ikke legge lenke inni button som er et bedre poeng. Indirekte forbedring ved å legge det til bootstrap class i stedet. 

Forbedringer:
- CHECK constraint på daily_rate for å unngå negativ prissetting. 
- CHECK constraint på check_out og check_in for å unngå at innsjekk er senere enn utsjekk.
- FLASH-message i CRUD-metodene. KI lærte meg at Flask har en innebygd metode for å vise en melding ved redirect, da jeg ikke fikk det til på måten jeg forsøkte først (legge inn message="relevant tilbakemnelding til brukeren her" som parameter i redirect())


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
|   |   |   |   |   |
|   |   |   |   |   |
|   |   |   |   |   |
