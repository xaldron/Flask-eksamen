KI-dokumentasjon:

Forbedringer:
- CHECK constraint på daily_rate for å unngå negativ prissetting. 
- CHECK constraint på check_out og check_in for å unngå at innsjekk er senere enn utsjekk.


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