class Player:

    def __init__(self):
        self.init = []
        self.prompt = "none"

    def get_player_prompt(self, type):
        while True:
            match type:
                case "int":
                    self.prompt = int(input(f"Enter numerical only: "))
                case "str":
                    self.prompt = input("Enter letters only: ")
                case _:
                    print("Error: Invalid prompt type!")
            return self.prompt


    