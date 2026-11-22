from typing import Any

import mysql.connector

class Database:
    def __init__(self, config: dict):
        self.config = config

    def connect(self):
        return mysql.connector.connect(**self.config)
