DROP DATABASE IF EXISTS dyrepensjonat;


CREATE DATABASE IF NOT EXISTS dyrepensjonat;


USE dyrepensjonat;


CREATE TABLE IF NOT EXISTS owners (
    owner_id INT AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    phone VARCHAR(20) NOT NULL,
    email VARCHAR(120) NOT NULL,

    PRIMARY KEY (owner_id),
    UNIQUE (phone),
    UNIQUE (email)
);


CREATE TABLE IF NOT EXISTS pets (
    pet_id INT AUTO_INCREMENT,
    owner_id INT NOT NULL,
    name VARCHAR(80) NOT NULL,
    species VARCHAR(40) NOT NULL,
    breed VARCHAR(80) NOT NULL,

    PRIMARY KEY (pet_id),
    FOREIGN KEY (owner_id) REFERENCES owners(owner_id)
);


CREATE TABLE IF NOT EXISTS rooms (
    room_id INT AUTO_INCREMENT,
    room_number VARCHAR(10) NOT NULL,
    room_type VARCHAR(40) NOT NULL,
    daily_rate DECIMAL(8,2) NOT NULL,

    PRIMARY KEY (room_id),
    CHECK (daily_rate >= 0),
    UNIQUE (room_number)
);


CREATE TABLE IF NOT EXISTS stays (
    stay_id INT AUTO_INCREMENT,
    pet_id INT NOT NULL,
    room_id INT NOT NULL,
    check_in DATE NOT NULL,
    check_out DATE NOT NULL,

    PRIMARY KEY (stay_id),
    FOREIGN KEY (pet_id) REFERENCES pets(pet_id),
    FOREIGN KEY (room_id) REFERENCES rooms(room_id),
    CHECK (check_out > check_in)
);


INSERT INTO owners (name, phone, email)
VALUES ('Herman Rudolfsen', '77578425', 'rud.her@example.com'),
       ('Frida Nikolaisen', '73548698', 'fridanik@example.com'),
       ('Grete Vågslid', '76985425', '1337grete@example.com'),
       ('Asbjørn Martinsen', '76989652', 'asbjorn.martinsen@example.com'),
       ('Kalle Kuhn', '74496352', 'kuhn123@example.com'),
       ('Annbjørg Hjelmeland', '76855525', 'annbjorghjel@example.com'),
       ('Lovise Tårnberg', '77364525', 'lotaa_96@example.com'),
       ('Therese Katrine Friberg', '78872532', 'tk_friberg@example.com');


INSERT INTO pets (owner_id, name, species, breed)
VALUES (1, 'Vilde', 'Katt', 'Blanding'),
       (2, 'Fido', 'Hund', 'Blanding'),
       (3, 'Bianca', 'Hund', 'Labrador'),
       (4, 'Bella', 'Katt', 'Norsk skogkatt'),
       (5, 'Polly', 'Fugl', 'Papegøye'),
       (6, 'Max', 'Hund', 'Schæfer'),
       (7, 'Wendy', 'Hund', 'Blanding'),
       (7, 'Safira', 'Katt', 'Siameser'),
       (8, 'leo', 'Hund', 'Golden Retriever');


INSERT INTO rooms (room_number, room_type, daily_rate)
VALUES ('S1','Standard',399.00),
       ('S2','Standard',399.00),
       ('S3','Standard',399.00),
       ('S4', 'Standard', 399.00),
       ('S5', 'Standard', 399.00),
       ('D1', 'Deluxe', 799.00),
       ('D2', 'Deluxe', 799.00),
       ('D3', 'Deluxe', 799.00),
       ('P1', 'Premium', 1399.00);


INSERT INTO stays (pet_id, room_id, check_in, check_out)
VALUES (7, 1, '2026-07-04','2026-07-18'),
       (8, 2, '2026-07-04','2026-07-18'),
       (5, 9, '2026-08-15', '2026-08-20'),
       (1, 6, '2026-07-25', '2026-08-02'),
       (3, 3, '2026-10-09', '2026-10-11');



