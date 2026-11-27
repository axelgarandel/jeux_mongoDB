class Player():
    def __init__(self, name):
        self.name = name
        self.score = 0
        self.team = []
        self.inventory = []

    def CreateTeam(self):
        from database import db
        from classes.character import Character
        from classes import vue
        from classes.menu import choisir

        available = [Character(d["name"], d["hp"], d["hp"], d["attack"], d["defense"])
                     for d in db["characters"].find({}, {"_id": 0})]
        self.team = []
        while len(self.team) < 3 and available:
            choix = choisir(vue.VueSelectionEquipe(self.team, available), len(available))
            self.team.append(available.pop(choix))

    def PickCharacter(self, objet):
        from classes import vue
        from classes.menu import choisir
        alive = [member for member in self.team if member.IsAlive()]
        index = choisir(vue.VueSelectionCibleObjet(objet, alive), len(alive))
        return alive[index]

    def IsTeamAlive(self):
        return any(character.IsAlive() for character in self.team)

    def CheckInventory(self):
        return self.inventory

    def UseItem(self, item):
        target = self.PickCharacter(item)
        if item.item_type == "consommable":
            item.Use(target)
        else:
            if not target.IsSlotAvailable(item.item_type):
                old = target.GetEquipment(item.item_type)
                target.UnequipItem(old)
                self.inventory.append(old)
            target.EquipItem(item)
        self.inventory.remove(item)
