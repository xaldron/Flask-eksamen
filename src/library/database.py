import mysql.connector

# Class to connect to the database in use with this app
class Database:
    '''Takes in dictionary with config key/value variables'''
    def __init__(self, config: dict):
        self.config = config


    # Connect to the database with the config variables and used as connection parameter in stay_repository
    def connect(self):
        '''Method to actually connect to the database. To be used with the StayRepository class methods from stay_repository'''
        return mysql.connector.connect(**self.config)
