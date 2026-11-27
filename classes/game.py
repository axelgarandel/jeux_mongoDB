from classes import vue
from classes.affichage import Affichage
from classes.menu import choisir
from model import CharacterSaveDB, MonsterSaveDB, SaveDB, ScoreDB
from classes.character import Character
from classes.consumable import Consumable
from database import client, db
from classes.equipable import Equipable
from classes.player import Player
from classes.vague import Vague


def load_item(db, name, item_multiplier=1.0):
    data = db["items"].find_one({"name": name})
    rarity = db["rarities"].find_one({"name": data["rarity"]})
    drop_rate = min(round(rarity["drop_rate"] * 100 * item_multiplier), 100)
    item_class = Consumable if data["consumable"] else Equipable
    return item_class(data["name"], "", drop_rate, data["rarity"], data["item_type"], dict(data["effect"]))


class Game:
    def __init__(self):
        self.player = None
        self.mongoClient = client
        self.vague = None
        self.db = db

    def SaveGame(self):
        save = {
            "player_name": self.player.name,
            "score": self.player.score,
            "equipe": [{"name": c.name, "hp": c.hp, "equipement": [i.name for i in c.equipement]}
                       for c in self.player.team],
            "monsters": [{"name": m.name, "hp": m.hp} for m in self.vague.monsters],
            "inventaire": [i.name for i in self.player.inventory],
            "vague": self.vague.vague_actuel,
        }
        self.db["saves"].replace_one({"player_name": self.player.name}, save, upsert=True)

    def ListSaves(self):
        return [SaveDB(
            player_name=s["player_name"],
            score=s["score"],
            equipe=[CharacterSaveDB(c["name"], c["hp"], c["equipement"]) for c in s["equipe"]],
            monsters=[MonsterSaveDB(m["name"], m["hp"]) for m in s["monsters"]],
            inventaire=[load_item(self.db, name) for name in s["inventaire"]],
        ) for s in self.db["saves"].find({}, {"_id": 0})]

    def LoadGame(self):
        saves = self.ListSaves()
        index = choisir(vue.VueChargerSauvegarde(saves), len(saves))
        if not saves:
            return False
        name = saves[index].player_name
        save = self.db["saves"].find_one({"player_name": name})
        self.player = Player(name)
        self.player.score = save["score"]
        for saved in save["equipe"]:
            data = self.db["characters"].find_one({"name": saved["name"]})
            perso = Character(data["name"], saved["hp"], data["hp"], data["attack"], data["defense"])
            perso.equipement = [load_item(self.db, item) for item in saved["equipement"]]
            self.player.team.append(perso)
        self.player.inventory = [load_item(self.db, item) for item in save["inventaire"]]
        self.vague = Vague(self.player, self.db, save.get("vague", 1))
        for saved in save["monsters"]:
            enemy = self.vague.CreateEnemy(self.db["monsters"].find_one({"name": saved["name"]}))
            enemy.hp = saved["hp"]
            self.vague.monsters.append(enemy)
        return True

    def LaunchGame(self):
        if self.player is None:
            name = ""
            while not name:
                name = Affichage.demander_input("Pseudo : ").strip()
            self.player = Player(name)
            self.player.CreateTeam()
            if not self.player.team:
                choisir(lambda _: Affichage.show_error("Aucun personnage en base : lance db_init.py"))
                self.player = None
                return
            self.vague = Vague(self.player, self.db)
        while self.vague.PlayVague():
            self.player.score += 1
            self.vague.vague_actuel += 1
            choix = choisir(vue.VueFinVague(self.player.team, self.vague.vague_actuel - 1),
                            len(vue.OPTIONS_FIN_VAGUE))
            if choix == 1:
                self.SaveGame()
                print("Partie sauvegardée.")
                self.Exit()
        if not self.player.IsTeamAlive():
            self.db["scores"].insert_one({"player_name": self.player.name, "score": self.player.score})
            if choisir(vue.VueGameOver(), len(vue.OPTIONS_GAME_OVER)) == 1:
                self.Exit()
        self.player = None
        self.vague = None

    def ShowLeaderboard(self):
        scores = sorted(self.db["scores"].find({}, {"_id": 0}), key=lambda s: s["score"], reverse=True)
        choisir(vue.VueLeaderboard([ScoreDB(s["player_name"], s["score"]) for s in scores[:10]]))

    def Exit(self):
        Affichage.console.print(vue.VueQuitter()(0))
        self.mongoClient.close()
        raise SystemExit


if __name__ == "__main__":
    game = Game()
    while True:
        choice = choisir(vue.VueEcranTitre(), len(vue.OPTIONS_ECRAN_TITRE))
        if choice == 0:
            game.LaunchGame()
        elif choice == 1:
            if game.LoadGame():
                game.LaunchGame()
        elif choice == 2:
            game.ShowLeaderboard()
        else:
            game.Exit()
