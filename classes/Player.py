class Player:
    name: str

    def __init__(self, name):
        self.name = name
        self.characters: list = []

    def add_character(self, character_class, hp, attack_power, defence):
        new_character = character_class(self.name, hp, attack_power, defence)
        self.characters.append(new_character)

        print(f"{self.name} нанимает {new_character.unit_type}, "
              f"теперь у него {len(self.characters)} юнитов")

    def army(self):
        for i in self.characters:
            print(f"{i.unit_type}, Hp:{i.hp}, A{i.attack_power}, D{i.defence}")

    def remove_dead(self):
        self.characters = [char for char in self.characters if char.is_alive]
