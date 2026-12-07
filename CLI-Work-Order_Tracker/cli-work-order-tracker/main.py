from src.api import Api
from src.user import User
from datetime import date, datetime 

class Main:

    def __init__(self):
        self.user = User()
        self.api = Api()

        # self.user.set_work()

    def add_work(self):

        # self.api.add_work_order("morning", [{"date": date.today().isoformat(), "time": datetime.now().isoformat()}])
        self.api.delete_work_order(0)
        self.api.save_work_load()


run = Main()

run.add_work()