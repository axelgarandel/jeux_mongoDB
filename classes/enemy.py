import random
from classes.entity import Entity

class Enemy(Entity):
    def __init__(self, name, hp, maxHp, attack, defense=0, dropables=None):
        super().__init__(name, hp, maxHp, attack, defense)
        self.dropables = dropables if dropables is not None else []

    def DropLoot(self):
        return [item for item in self.dropables if random.random() * 100 < item.dropRate]

    def PlayTurn(self, target):
        super().PlayTurn(target)
