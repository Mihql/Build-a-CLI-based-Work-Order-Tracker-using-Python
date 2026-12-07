from src.api import Api
from datetime import date, datetime

class User:
    def __init__(self):
        print("Hi user!")
        self.api = Api()

    def set_work(self):
        print("Hi user! set work!")
        self.api.add_work_id(1,2)
        self.api.add_work_heading(1, "morning")
        self.api.add_work_date(1, [{"date": date.today().isoformat(), "time": datetime.now().isoformat()}])

        self.api.save_work_load()