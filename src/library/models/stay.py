from datetime import date

class Stay:
    def __init__(self, stay_id, pet_id, room_id, check_in, check_out):
        self.stay_id = int(stay_id)
        self.pet_id = int(pet_id)
        self.room_id = int(room_id)
        self.check_in = check_in
        self.check_out = check_out

    @staticmethod
    def validate_dates(check_in_str, check_out_str):
        check_in = date.fromisoformat(check_in_str)
        check_out = date.fromisoformat(check_out_str)
        if check_out <= check_in:
            raise ValueError("Utsjekk må vere etter innsjekk.")

        return check_in, check_out
    #TODO legge til flere valideringer her i samme metode for stay og pet id + navn?
