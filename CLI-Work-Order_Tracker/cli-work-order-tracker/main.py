from src.api import Api

class Main:

    def __init__(self):
        api = Api()
        load = []
        type_ = []

        api.add_work_load("str")
        api.save_work_load()
        api.read_work_load()
        api.print_work_load()


run = Main()