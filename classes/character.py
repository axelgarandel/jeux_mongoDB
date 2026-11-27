from classes.entity import Entity

class Character(Entity):
    def __init__(self, name, hp, maxHp, attack, defense=0):
        self.equipement = []
        super().__init__(name, hp, maxHp, attack, defense)

    @property
    def attack(self):
        return self.base_attack + sum(item.stats.get("attack", 0) for item in self.equipement)

    @attack.setter
    def attack(self, value):
        self.base_attack = value

    @property
    def defense(self):
        return self.base_defense + sum(item.stats.get("defense", 0) for item in self.equipement)

    @defense.setter
    def defense(self, value):
        self.base_defense = value

    @property
    def maxHp(self):
        return self.base_maxHp + sum(item.stats.get("hp", 0) for item in self.equipement)

    @maxHp.setter
    def maxHp(self, value):
        self.base_maxHp = value

    def EquipItem(self, item):
        self.equipement.append(item)

    def UnequipItem(self, item):
        self.equipement.remove(item)
        self.hp = min(self.hp, self.maxHp)

    def IsSlotAvailable(self, slot_name):
        return self.GetEquipment(slot_name) is None
    def GetEquipment(self, slot_name):
        for item in self.equipement:
            if item.item_type == slot_name:
                return item
        return None
    def ProjectDamage(self, target):
        return max(self.attack - target.defense, 1)
    def PlayTurn(self, target):
        super().PlayTurn(target)

        