DROP DATABASE IF EXISTS dyrepensjonat;

CREATE DATABASE IF NOT EXISTS dyrepensjonat;

USE dyrepensjonat;

CREATE TABLE IF NOT EXISTS owners (
    owner_id INT AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    phone VARCHAR(20) not null,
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

    PRIMARY KEY (room_id)
);

CREATE TABLE IF NOT EXISTS stays (
    stay_id INT AUTO_INCREMENT,
    pet_id INT NOT NULL,
    room_id INT NOT NULL,
    check_in DATE NOT NULL,
    check_out DATE NOT NULL,

    PRIMARY KEY (stay_id),
    FOREIGN KEY (pet_id) REFERENCES pets(pet_id),
    FOREIGN KEY (room_id) REFERENCES rooms(room_id)
);

