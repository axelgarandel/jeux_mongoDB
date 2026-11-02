from dataclasses import dataclass

#faire des class pour les personnages et monstres

#class pour les Perso
@dataclass
class Perso :
    name: str
    health: int
    attack: int
    defense: int

#class pour les Monstre
@dataclass
class Monstre:
    name: str
    health: int
    attack: int
    defense: int