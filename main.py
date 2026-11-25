import os
import random
from pymongo import MongoClient
from database import db

def main():

    while True:
        afficher_menu()
        choix = demander_choix_valide(1,3)
        lancer_choix(choix)


def reset_consol():
    os.system("clear")


def afficher_menu():
    reset_consol()

    print("1. lancer une partie")
    print("2. classement")
    print("3. quitter")


def demander_choix_valide(min,max):
    while True:
        choix = input("choice : ")
        
        if verif_choix(choix,min,max) == True:
            return (int(choix))
        else:
            print("tu t'es tromper")


def verif_choix(choix,min,max):
    
    if not choix.isdigit():
        return False
    choix = int(choix)
    
    if min <= choix <= max:
        return True
    else:
        return False


def lancer_choix(choix):
    reset_consol()
    
    if choix == 1:
        lancer_partie()
    if choix == 2:
        classement()
    if choix == 3:
        quitter()


def lancer_partie():
    equipe = creer_equipe()
    name = input("pseudo : ")
    reset_consol()
    while equipe_en_vie(equipe):
        lancer_wave(equipe, name)


def creer_equipe():
    equipe = []
    persos = recuperer_perso()
    
    while len(equipe) < 3:
        afficher_selection_persos(persos)
        choix = demander_choix_valide(1,len(persos))
        equipe.append(persos[choix - 1])
        persos.pop(choix-1)
        afficher_equipe(equipe)
    reset_consol()
    return equipe


def recuperer_perso():
    persos = list(db["characters"].find({}, {"_id": 0}))
    return persos


def afficher_selection_persos(persos):
    for i, p in enumerate(persos, start=1):
        print(f"{i}. Nom : {p.get('name')} | PV : {p.get('health')} | ATK : {p.get('attack')} | DEF : {p.get('defense')}")
    return persos


def afficher_equipe(equipe):
    reset_consol()
    print("Équipe :", ", ".join(p["name"] for p in equipe))


def lancer_wave(equipe, name):
    nb_wave = 0
    
    while equipe_en_vie(equipe):
        nb_wave += 1
        monstre = selection_monstre()
        while equipe_en_vie(equipe) and monstre_en_vie(monstre):
            turn(monstre, equipe, nb_wave, name)
        if not equipe_en_vie(equipe):
            print("game over")
            press_enter_to_continue("restart a game")


def selection_monstre():
    monstres = list(db["monstres"].find({}, {"_id": 0}))
    return random.choice(monstres)


def turn(monstre, equipe, nb_wave, name):
    affichage_etat_du_tour(monstre, equipe, nb_wave, name)
    press_enter_to_continue("press enter to attack")
    reset_consol()

    attack_tour(equipe, monstre)



def affichage_etat_du_tour(monstre, equipe, nb_wave, name):
    reset_consol()
    print(f'pseudo : {name}')
    print()
    print(f'wave : {nb_wave}')
    print()

    afficher_monstre(monstre)
    afficher_stats_equipe(equipe)


def afficher_stats_equipe(equipe):
    print()
    print("Equipe : ")
    print()
    for membre in equipe:
        print(f"{membre['name']} | PV : {membre['health']} | ATK : {membre['attack']} | DEF : {membre['defense']}")
    print()

def afficher_monstre(monstre):
    print(f"Monstre : {monstre['name']} | PV : {monstre['health']} | ATK : {monstre['attack']} | DEF : {monstre['defense']}")


def attack_tour(equipe, monstre):
    attack_perso(equipe, monstre)
    attack_monstre(monstre, equipe)


def attack_perso(equipe, monstre):
    reset_consol()
    afficher_monstre(monstre)
    print()
    affichage_selection_attack(equipe)
    choix = demander_choix_valide(1,3)
    perso = equipe[choix - 1]

    degats = perso['attack']
    monstre['health'] = monstre['health']-degats
    reset_consol()


def affichage_selection_attack(equipe):
    vivants = perso_en_vie(equipe)
    for i, membre in enumerate(vivants, start=1):
        print(f"{i}. {membre['name']} | PV : {membre['health']} | ATK : {membre['attack']} | DEF : {membre['defense']}")
    return vivants


def attack_monstre(monstre, equipe):
    perso_vivant = perso_en_vie(equipe)
    target  = select_target(perso_vivant)

    degats = monstre['attack']
    target['health'] = target['health']-degats


def select_target(equipe):
    return random.choice(equipe)


def monstre_en_vie(monstre):
    if entiter_en_vie(monstre):
        return True
    return False


def perso_en_vie(equipe):
    perso_vivant = []
    for membre in equipe:
        if entiter_en_vie(membre):
            perso_vivant.append(membre)
    return perso_vivant


def equipe_en_vie(equipe):
    for membre in equipe:
        if entiter_en_vie(membre):
            return True
    return False


def entiter_en_vie(entiter):
    if entiter['health'] > 0:
        return True
    else:
        return False


def press_enter_to_continue(texte):
    input(texte)


def classement():
    print('classement')


def quitter():
    quit()


main()