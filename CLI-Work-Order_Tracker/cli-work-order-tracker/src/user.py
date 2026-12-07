import src.api as Api

class User:
    def __init__(self):
        self.api = Api()

    def set_work(self):
        self.api.add_work_id()