import os
import random

# main ()
#   db connect()
#   afficher menu()
#   demander choix valide(1,3)
#   lancer le choix()

# resetconsol()
#   os.system("clear")

# afficher menu()
#   reset consol()
#   header
#   1. lancer une parti
#   2. classement
#   3. quitter

# demander choix valide (min,max)
#   boucle infini
#       choix = demande de chiffre
#       if verif choix(choix,min,max) == true
#           return (int(choix))
#       else
#           message d'erreur

# verif choix(choix,min,max)
#    if not choix.isdigit()
#       return false
#    choix = int(choix)
#    if min <= choix <= max           
#        return true
#    else 
#        return false


# lancer le choix (choix)
#   reset consol()
#   si choix = 1
#       lancer partie ()
#   si choix = 2
#       classement ()
#   si choix = 3
#       quitter


# lancer partie ()
#   creer equipe ()
#   recuperer le username
#   lancer wave ()


# creer equipe ()
#   équipe = []
#   tant que taille équipe < 3
#       afficher slection perso ()
#       demander choix valide (1, len (perso))
#       ajouter a la liste de l'équipe / enlever perso[choix -1]
#       afficher équipe ()

# afficher selection perso ()
#   recuperer perso dans db
#   pour nombre de perso
#       afficher nom du perso + stats

# afficher équipe ()
#   print(liste de l'équipe) juste le nom


# lancer wave ()
#   selection monstre()
#   tant que équipe en vie () et monstre en vie ()
#       reset consol ()
#       afficher perso()
#       afficher monstre()
#       print ("Press enter to attack")
#       press enter to continue ()
#       attack du perso ()
#       attack du monstre ()
#       afficher perso ()
#       afficher monstre()
#       print ("Press enter to conitnue")
#       press enter to continue ()
#   if not perso en vie()
#       print("game over")
#   else
#       lancer wave ()

# selection monstre ()
#   recuperer monstre dans db
#   monstre_select = random entre 0 et 9

# afficher monstre (monstre_select)
#   afficher monstre selectionner

# attack du perso () 
#   pour membre dans équipe ()
#       recup degats du perso dans db
#       pv du monstre - attack du perso

# attack du monstre (monstre_select)
#   recup degats du monstre dans db
#   pv du perso - attack du monstre


# monstre en vie ()
#   if entité en vie()
#       return true
# return false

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


# press enter to continue ()
# ...........................


# classement ()
#   afficher classement


# quitter ()
#   quit()
