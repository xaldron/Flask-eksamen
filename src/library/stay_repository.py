class StayRepository:
    def __init__(self, database):
        self.database = database


    def get_stays(self):
        with self.database.connect() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                   '''
        SELECT stays.stay_id,
               stays.check_in,
               stays.check_out,
               pets.name AS pet_name,
               owners.name AS owner_name,
               rooms.room_number
        FROM stays
        JOIN pets ON stays.pet_id = pets.pet_id
        JOIN owners ON pets.owner_id = owners.owner_id
        JOIN rooms ON stays.room_id = rooms.room_id
        ORDER BY check_in ASC, check_out ASC;
       '''
                )
                return [x for x in cursor.fetchall()]


    def delete_stay(self, stay_id):
        with self.database.connect() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    '''
                DELETE FROM stays
                    WHERE stay_id = %s ''',
                    (stay_id,),
                )
            connection.commit()