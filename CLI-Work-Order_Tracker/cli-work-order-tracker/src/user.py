from src.api import Api
from datetime import date, datetime

class User:
    def __init__(self):
        print("Hi user!")
        self.api = Api()
        self.api.load.append({})

    def set_work(self):
        self.api.add_work_id(0,1)
        self.api.add_work_heading(0, "morning")
        self.api.add_work_date(0, [{"date": date.today().isoformat(), "time": datetime.now().isoformat()}])

        self.api.save_work_load()