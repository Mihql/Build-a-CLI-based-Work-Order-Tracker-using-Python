from src.player import Player 
import json
import os
class Api:
    def __init__(self, filepath="work_load.json"):
        self.filepath = filepath
        self.load = self.read_work_load()
        self.player = Player()
        self.gpp = self.player.get_player_prompt

    def _ensure_index(self, index):
        while len(self.load) <= index:
            self.load.append({})

    def add_work_order(self, heading, timeline):
        new_order = {
                    "id": max((item.get('id', 0) for item in self.load), default=0) + 1,
                    "heading": heading,
                     "timeline": timeline}
        self.load.append(new_order)

    def enter_work_load(self, prompt_type="str"):
        return self.gpp(prompt_type)

    def delete_work_order(self, index):
        del self.load[index]
    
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
        