from classes.item import Item
from classes.character import Character


class Consumable(Item):
    def Use(self, target):
        target.Heal(self.stats.get("hp", 0))
        attack = self.stats.get("attack", 0)
        defense = self.stats.get("defense", 0)
        if isinstance(target, Character):
            target.base_attack += attack
            target.base_defense += defense
        else:
            target.attack += attack
            target.defense += defense
