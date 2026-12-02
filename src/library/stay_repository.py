# Class that takes in database connection object to easily connect to the database in the methods belonging to this class.
class StayRepository:
    '''Takes inn database class object to use as connection in this class methods. '''
    def __init__(self, database):
        self.database = database


# get methods:


    # Query to get all stays from stays table with join on pet, room and owner id's.
    def get_stays(self):
        '''Display stay id, check in, check out, pet name, owner name and room number, ordered by check in/out dates in ascending order.'''
        with self.database.connect() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    '''
                    SELECT stays.stay_id,
                           stays.check_in,
                           stays.check_out,
                           pets.name,
                           owners.name,
                           rooms.room_number
                    FROM stays
                    JOIN pets ON stays.pet_id = pets.pet_id
                    JOIN owners ON pets.owner_id = owners.owner_id
                    JOIN rooms ON stays.room_id = rooms.room_id
                    ORDER BY check_in ASC, check_out ASC;
                    '''
                )
                return cursor.fetchall()


    # Query to get all room id's and number from rooms table
    def get_rooms(self):
        '''Display room id's and corresponding room number from rooms table.'''
        with self.database.connect() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    '''
                    SELECT room_id, rooms.room_number
                    FROM rooms
                    '''
                )
                return cursor.fetchall()


    # Query to get all pet id's, name and owner name with JOIN on pet and owner ID.
    def get_pets(self):
        with self.database.connect() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    '''
                    SELECT pets.pet_id, pets.name, pets.species, owners.name
                    FROM pets
                    JOIN owners ON pets.owner_id = owners.owner_id
                    '''
                )
                return cursor.fetchall()


    # Query to get all columns from a single stay
    def get_stay(self, stay_id):
        with self.database.connect() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    '''
                    SELECT *
                    FROM stays
                    WHERE stay_id = %s
                    ''',
                    (stay_id,)
                )
                return cursor.fetchone()


# CRUD methods:


    # Takes in stay class object to insert its values into the stay database table
    def add_stay(self, stay):
        with self.database.connect() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    '''
                    INSERT INTO stays (pet_id, room_id, check_in, check_out)
                    VALUES (%s, %s, %s, %s)
                    '''
                ,(stay.pet_id, stay.room_id, stay.check_in, stay.check_out))
            connection.commit()


    # Takes in a stay_id and a Stay object which values are updated according to new params
    def update_stay(self, stay_id, stay):
        with self.database.connect() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    '''
                    UPDATE stays
                    SET pet_id = %s, room_id = %s, check_in = %s, check_out = %s
                    WHERE stay_id = %s 
                    ''',
                    (stay.pet_id, stay.room_id, stay.check_in, stay.check_out, stay_id),
                )
            connection.commit()


    # Takes in stay_id as parameter and deletes that stay from stays table
    def delete_stay(self, stay_id):
        with self.database.connect() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    '''
                    DELETE FROM stays
                    WHERE stay_id = %s 
                    ''',
                    (stay_id,),
                )
            connection.commit()


# Validation method(s):


    # def room_check(self, stay_id: int):
    #     with self.database.connect() as connection:
    #         with connection.cursor() as cursor: