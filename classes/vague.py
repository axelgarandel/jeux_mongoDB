import random

from classes import vue
from classes.enemy import Enemy
from classes.menu import choisir


class Vague:
    def __init__(self, player, db, vague_actuel=1):
        self.player = player
        self.db = db
        self.vague_actuel = vague_actuel
        self.monsters = []

    def PickEnemies(self, vague):
        ranges = list(self.db["vagues"].find({}, {"_id": 0}))
        if not ranges:
            raise RuntimeError("Aucune vague en base : lance db_init.py")
        cycle = max(r["end_number"] for r in ranges)
        number = (vague.vague_actuel - 1) % cycle + 1
        current = next(r for r in ranges if r["start_number"] <= number <= r["end_number"])
        vague.monsters = [self.CreateEnemy(data) for data in current["monsters"]]

    def GetDifficulty(self):
        ranges = list(self.db["vagues"].find({}, {"_id": 0}))
        cycle = max(r["end_number"] for r in ranges)
        last_lap = max(d["lap"] for d in self.db["difficulty"].find({}, {"_id": 0}))
        return min((self.vague_actuel - 1) // cycle + 1, last_lap)

    def CreateEnemy(self, data):
        from classes.game import load_item
        difficulty = self.db["difficulty"].find_one({"lap": self.GetDifficulty()})
        hp = round(data["hp"] * difficulty["health_multiplier"])
        dropables = [load_item(self.db, name, difficulty["item_multiplier"]) for name in data["dropable"]]
        return Enemy(data["name"], hp, hp,
                     round(data["attack"] * difficulty["attack_multiplier"]),
                     round(data["defense"] * difficulty["defense_multiplier"]),
                     dropables)

    def PlayVague(self):
        if not self.monsters:
            self.PickEnemies(self)
        while self.monsters and self.player.IsTeamAlive():
            for perso in self.player.team:
                if perso.IsAlive() and self.monsters:
                    self._PlayerTurn(perso)
            for monster in self.monsters:
                if self.player.IsTeamAlive():
                    self._EnemyTurn(monster)
        return self.player.IsTeamAlive()

    def _PlayerTurn(self, perso):
        while True:
            action = choisir(vue.VueTourJoueur(self.player.team, perso, self.monsters),
                             len(vue.OPTIONS_TOUR))
            if action == 1:
                self._OpenInventory()
                continue
            if action == 2:
                return
            cible = choisir(vue.VueChoixCible(self.player.team, perso, self.monsters),
                            len(self.monsters))
            target = self.monsters[cible]
            perso.PlayTurn(target)
            event = f"{perso.name} attaque {target.name}."
            if not target.IsAlive():
                loot = target.DropLoot()
                self.player.inventory.extend(loot)
                self.monsters.remove(target)
                event += f" {target.name} est vaincu."
                if loot:
                    event += " Butin : " + ", ".join(item.name for item in loot)
            choisir(vue.VueInfoTour(self.player.team, event, self.monsters))
            return

    def _EnemyTurn(self, monster):
        target = random.choice([c for c in self.player.team if c.IsAlive()])
        hp_before = target.hp
        monster.PlayTurn(target)
        event = f"{monster.name} attaque {target.name} : -{hp_before - target.hp} PV."
        if not target.IsAlive():
            event += f" {target.name} est mort."
        choisir(vue.VueInfoTour(self.player.team, event, self.monsters))

    def _OpenInventory(self):
        inventory = self.player.CheckInventory()
        choice = choisir(vue.VueInventaire(inventory, self.player.team), len(inventory))
        if inventory:
            self.player.UseItem(inventory[choice])
