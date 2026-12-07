from src.api import Api
from src.user import User
from datetime import date, datetime 

class Main:

    def __init__(self):
        self.user = User()
        self.api = Api()

        self.user.set_work()

        self.api.save_work_load()

run = Main()