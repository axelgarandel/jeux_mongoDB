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
    creer_equipe()
#   recuperer le username
    name = input("pseudo : ")
#   tant que equipe_en_vie()
#       lancer wave ()


# creer equipe ()
def creer_equipe():
    print()
#   équipe = []
    equipe = []
#   tant que taille équipe < 3
    while len(equipe) < 3:
#       afficher slection perso ()
        persos = afficher_selection_persos()
#       demander choix valide (1, len (perso))
        demander_choix_valide(1,len(persos))
#       ajouter a la liste de l'équipe / enlever perso[choix -1]
#       afficher équipe ()

# afficher selection perso ()
def afficher_selection_persos():
#   recuperer perso dans db ()
    persos = list(db["characters"].find({}, {"_id": 0}))
#   pour nombre de perso
    for i, p in enumerate(persos, start=1):
#       afficher nom du perso + stats
        print(f"{i}. Nom : {p.get('name')} | PV : {p.get('health')} | ATK : {p.get('attack')} | DEF : {p.get('defense')}")
    return persos

# afficher équipe ()
#   print(liste de l'équipe) juste le nom


# lancer wave ()
#   nb_wave = 0
#   tant que équipe en vie ()
#       nb_wave += 1
#       selection monstre()
#       tant que équipe en vie () et monstre en vie ()
#           turn ()
#       if not perso en vie()
#           print("game over")
#           press enter to continue("restart a game")

# selection monstre ()
#   recuperer monstre dans db
#   monstre_select = random entre 0 et 9

# turn ()
#   affichage etat du tour ()
#   press enter to continue ("Press enter to attack")
#   attack tour ()
#   affichage etat du tour ()
#   press enter to continue ("Press enter to conitnue")

# affichage etat du tour()
#   afficher monstre ()
#   afficher équipe ()

# afficher monstre (monstre_select)
#   afficher monstre selectionner

# attack tour ()
#   attack du perso ()
#   attack du monstre ()

# attack du perso () 
#   affichage selection d'attack()
#   demander choix valide (1,3)
#   recup degat du perso selectionné
#   pv du monstre - attack du perso

# affichage selection d'attack ()
#   affichage équipe ()

# attack du monstre (monstre_select)
#   recup degats du monstre dans db
#   perso en vie ()
#   selection random perso en vie[]
#   pv du perso - attack du monstre


# monstre en vie ()
#   if entité en vie()
#       return true
# return false

# perso en vie ()
#   perso en vie[]
#   pour perso dans équipe
#       ajouter perso dans perso en vie []

# équipe en vie ()
#   pour membre dans équipe
#       if entité en vie ()
#           return True
#   return false


# entité en vie ()
#   if pv entité supérieur a 0
#       return true
#   else
#       return false


# press enter to continue (texte)
#   input(texte)


# classement ()
#   afficher classement


# quitter ()
#   quit()




# main()
main()