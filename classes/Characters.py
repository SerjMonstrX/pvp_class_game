class Character:
    player: str
    unit_type: str
    max_hp: float
    hp: float
    attack_power: float
    defence: float
    cost: float

    def __init__(self, player, unit_type="No_type"):
        self.player = player
        self.max_hp = 100
        self.hp = 100
        self.attack_power = 100
        self.defence = 100
        self.unit_type = unit_type
        self.is_alive = True

    def attack(self, target_char):
        damage_dealt = max(0, self.attack_power - target_char.defence)
        print(f"{self.unit_type} наносит {damage_dealt} урона по {target_char.unit_type}")
        target_char.hp -= damage_dealt
        print(
            f"У {target_char.unit_type} осталось {0 if target_char.hp <= 0 else target_char.hp} из {target_char.max_hp}")
        if target_char.hp <= 0:
            target_char.is_alive = False
            print(f"{target_char.unit_type} игрока {target_char.player} погиб")


# Подклассы для разных юнитов
class Warrior(Character):
    def __init__(self, player):
        super().__init__(player, unit_type="Воин")
        self.hp = 150
        self.max_hp = 150
        self.attack_power = 100
        self.defence = 20


class Paladin(Character):
    def __init__(self, player):
        super().__init__(player, unit_type="Паладин")
        self.hp = 150
        self.max_hp = 150
        self.attack_power = 100
        self.defence = 20


class Mage(Character):
    def __init__(self, player):
        super().__init__(player, unit_type="Маг")
        self.hp = 150
        self.max_hp = 150
        self.attack_power = 100
        self.defence = 20


class Archer(Character):
    def __init__(self, player):
        super().__init__(player, unit_type="Лучник")
        self.hp = 150
        self.max_hp = 150
        self.attack_power = 100
        self.defence = 20
