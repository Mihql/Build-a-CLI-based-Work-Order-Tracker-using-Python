from src.api import Api

class Main:

    def __init__(self):
        api = Api()

        # api.add_work_load_heading(True)
        # api.save_work_load()

        api.update_heading()

run = Main()