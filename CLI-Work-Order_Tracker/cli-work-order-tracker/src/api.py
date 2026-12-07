from src.player import Player 
import json
import os
class Api:
    def __init__(self, filepath="work_load.json"):
        prompt_type = "str"
        self.filepath = filepath
        self.load = self.read_work_load()
        self.player = Player()
        self.gpp = self.player.get_player_prompt

    def enter_work_load(self, prompt_type="str"):
        return self.gpp(prompt_type)

    def add_work_id(self, new):
        if new:
            id = 1
            id = self.load.append({"id": id})
            print(f"id {id}")
            self.save_work_load()

    def add_work_load_heading(self, new):
        if new:
            heading = self.enter_work_load("str")
            test = self.load.append({"heading": heading})
            print(f"test {test}")
            self.save_work_load()

    def update_heading(self):
        if not self.load:
            print("No load found")
            return

        for idx, heading in enumerate(self.load):
            print(f"{idx} | {heading['heading']} headings!")

        choice = 2
        index = choice - 1

        if 0 <= index < len(self.load):
            new_heading = self.gpp("str")
            self.load[0]["heading"] = new_heading  # Modifies that specific dict
            self.save_work_load()                      # Overwrites work_load.json
        else:
            print("Invalid number.")

    def delete_heading(self):
        if not self.load:
            print("Error no load found!")
            return
        for idx, heading in enumerate(self.load):
            print(f"Here list {idx} of headings {heading} you want delete, select:")

            choice = 2
            # del self.load[choice]['heading']
            self.load[choice].pop('heading', None)
            self.save_work_load()
    
    def add_work_load(self, prompt_type="str"):
        new_load = self.enter_work_load(prompt_type)
        if new_load is not None:
            self.load.append(new_load)
            self.save_work_load()

    def save_work_load(self):
        with open(self.filepath, "w", encoding='utf-8') as file:
            json.dump(self.load, file, indent=4)

    def read_work_load(self):
        try:
            with open(self.filepath, "r", encoding='utf-8') as file:
                read =  json.load(file)
            return read if isinstance(read, list) else []
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def print_work_load(self):
        print(self.read_work_load())
        