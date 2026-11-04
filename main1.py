import os
import random
from pymongo import MongoClient
from database import db


# main ()
def main():
#   while true  
    while True:
#       afficher menu()
        afficher_menu()
#       demander choix valide(1,3)
        choix = demander_choix_valide(1,3)
#       lancer le choix()
        lancer_choix(choix)

# resetconsol()
def reset_consol():
    os.system("clear")
#   os.system("clear")

# afficher menu()
def afficher_menu():
#   reset consol()
    reset_consol()
#   header
#   1. lancer une parti
    print("1. lancer une partie")
#   2. classement
    print("2. classement")
#   3. quitter
    print("3. quitter")

# demander choix valide (min,max)
def demander_choix_valide(min,max):
#   boucle infini
    while True:
#       choix = demande de chiffre
        choix = input("choise : ")
#       if verif choix(choix,min,max) == true
        if verif_choix(choix,min,max) == True:
#           return (int(choix))
            return (int(choix))
#       else
        else:
#           message d'erreur
            print("tu t'es tromper")

# verif choix(choix,min,max)
def verif_choix(choix,min,max):
#    if not choix.isdigit()
    if not choix.isdigit():
#       return false
        return False
#   choix = int(choix)
    choix = int(choix)
#   if min <= choix <= max
    if min <= choix <= max:
#       return true
        return True
#   else 
    else:
#       return false
        return False


# lancer le choix (choix)
def lancer_choix(choix):
#   reset consol()
    reset_consol()
#   si choix = 1
    if choix == 1:
#       lancer partie ()
        lancer_partie()
#   si choix = 2
    if choix == 2:
#       classement ()
        print("classement")
#   si choix = 3
    if choix == 3:
#       quitter ()
        print("quitter")


# lancer partie ()
def lancer_partie():
#   creer equipe ()
    equipe = creer_equipe()
#   recuperer le username
    name = input("pseudo : ")
#   tant que equipe_en_vie()
    while equipe_en_vie(equipe):
#       lancer wave ()
        lancer_wave(equipe)


# creer equipe ()
def creer_equipe():
    print()
#   équipe = []
    equipe = []
    persos = recuperer_perso()
#   tant que taille équipe < 3
    while len(equipe) < 3:
#       afficher slection perso ()
        afficher_selection_persos(persos)
#       demander choix valide (1, len (perso))
        choix = demander_choix_valide(1,len(persos))
#       ajouter a la liste de l'équipe / enlever perso[choix -1]
        equipe.append(persos[choix - 1])
        persos.pop(choix-1)
#       afficher équipe ()
        afficher_equipe(equipe)
    return equipe

def recuperer_perso():
#   recuperer perso dans db ()
    persos = list(db["characters"].find({}, {"_id": 0}))
    return persos

# afficher selection perso ()
def afficher_selection_persos(persos):
#   pour nombre de perso
    for i, p in enumerate(persos, start=1):
#       afficher nom du perso + stats
        print(f"{i}. Nom : {p.get('name')} | PV : {p.get('health')} | ATK : {p.get('attack')} | DEF : {p.get('defense')}")
    return persos

# afficher équipe ()
def afficher_equipe(equipe):
    reset_consol()
#   print(liste de l'équipe) juste le nom
    print("Équipe :", ", ".join(p["name"] for p in equipe))


# lancer wave ()
def lancer_wave(equipe):
#   nb_wave = 0
    nb_wave = 0
#   tant que équipe en vie ()
    while equipe_en_vie(equipe):
#       nb_wave += 1
        nb_wave += 1
        print(nb_wave)
#       selection monstre()
        monstre = selection_monstre()
#       tant que équipe en vie () et monstre en vie ()
        while equipe_en_vie(equipe) and monstre_en_vie(monstre):
#           turn ()
            turn(monstre, equipe, nb_wave)
#       if not perso en vie()
        if not equipe_en_vie():
#           print("game over")
            print("game over")
#           press enter to continue("restart a game")
            press_enter_to_continue("restart a game")

# selection monstre ()
def selection_monstre():
#   recuperer monstre dans db
    monstres = list(db["monstres"].find({}, {"_id": 0}))
#   monstre_select = random
    return random.choice(monstres)

# turn ()
def turn(monstre, equipe, nb_wave):
    print(f"wave : {nb_wave}")
#   affichage etat du tour ()
    affichage_etat_du_tour(monstre, equipe)
#   press enter to continue ("Press enter to attack")
    press_enter_to_continue("press enter to attack")
#   attack tour ()
    attack_tour(equipe, monstre)
#   affichage etat du tour ()
    affichage_etat_du_tour(monstre, equipe)
#   press enter to continue ("Press enter to conitnue")
    press_enter_to_continue("press enter to next wave")

# affichage etat du tour()
def affichage_etat_du_tour(monstre, equipe):
#   afficher monstre ()
    afficher_monstre(monstre)
#   afficher équipe ()
    afficher_stats_equipe(equipe)

def afficher_stats_equipe(equipe):
    reset_consol()
    print("Equipe : ")
    for membre in equipe:
        print(f"  {membre['name']} | PV : {membre['health']} | ATK : {membre['attack']} | DEF : {membre['defense']}")

# afficher monstre (monstre_select)
def afficher_monstre(monstre):
    reset_consol()
#   afficher monstre selectionner
    print(f"Monstre : {monstre['name']} | PV : {monstre['health']} | ATK : {monstre['attack']} | DEF : {monstre['defense']}")

# attack tour ()
def attack_tour(equipe, monstre):
#   attack du perso ()
    attack_perso(equipe)
#   attack du monstre ()
    attack_monstre(monstre, equipe)

# attack du perso () 
def attack_perso(equipe):
#   affichage selection attack()
    affichage_selection_attack()
#   demander choix valide (1,3)
#   recup degat du perso selectionné
#   pv du monstre - attack du perso

def affichage_selection_attack(equipe):
    for membre, i in equipe:
        print(f"{i}.  {membre['name']} | PV : {membre['health']} | ATK : {membre['attack']} | DEF : {membre['defense']}")


# affichage selection d'attack ()
#   affichage équipe ()
#   demande choix valide ()

# attack du monstre (monstre_select)
def attack_monstre(monstre, equipe):
#   recup degats du monstre 
    degats = monstre['attack']
#   perso en vie ()
    perso_en_vie(equipe)
    
#   selection random perso en vie[]
#   pv du perso - attack du monstre


# monstre en vie ()
def monstre_en_vie(monstre):
#   if entité en vie()
    if entiter_en_vie(monstre):
#       return true
        return True
# return false
    return False

# perso en vie ()
def perso_en_vie(equipe):
#   perso en vie[]
    perso_vivant = []
#   pour perso dans équipe
    for membre in equipe:
#       ajouter perso dans perso en vie []
        if entiter_en_vie(membre):
            perso_vivant.append(membre)
    return perso_vivant



# équipe en vie ()
def equipe_en_vie(equipe):
#   pour membre dans équipe
    for membre in equipe:
#       if entité en vie ()
        if entiter_en_vie(membre):
#           return True
            return True
#   return false
    return False


# entité en vie ()
def entiter_en_vie(antiter):
#   if pv entité supérieur a 0
    if antiter['health'] > 0:
#       return true
        return True
#   else
    else:
#       return false
        return False


# press enter to continue (texte)
def press_enter_to_continue(texte):
#   input(texte)
    input(texte)


# classement ()
#   afficher classement


# quitter ()
#   quit()




# main()
main()