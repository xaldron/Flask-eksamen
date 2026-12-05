from datetime import date

# Class with matching attributes (except primary key which is automatically assigned) for the stays table in the database to be used in the app to add and/or edit stays.
class Stay:
    '''Takes in corresponding attributes to those in the stays table of the database. Static method is called on self (check_in and check_out) to cast to date objects and verify check_out <= check_in'''
    def __init__(self, pet_id, room_id, check_in, check_out):
        self.pet_id = int(pet_id)
        self.room_id = int(room_id)
        self.check_in, self.check_out = Stay.validate_dates(check_in, check_out)

    # Cast date strings to date objects and verify that check out can't be earlier than check in.
    @staticmethod
    def validate_dates(check_in_str, check_out_str):
        '''This static method is always called on class self attributes (check in and check out) and does not need to be called specifically. Used to cast date strings into date objects and to verify that check out is always past check in dates'''
        check_in = date.fromisoformat(check_in_str)
        check_out = date.fromisoformat(check_out_str)
        if check_out <= check_in:
            raise ValueError("Utsjekk må vere etter innsjekk.")

        return check_in, check_out
