# main ()
#   db connect()
#   afficher menu()
#   demander choix valide(1,3)
#   lancer le choix()
#   lancer partie

# afficher menu()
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


# lancer le choix ()
#   si choix = 1
#       choix des perso ()
#   si choix = 2
#       classement ()
#   si choix = 3
#       quitter

# choix des perso ()
#   équipe = []
#   tant que taille équipe < 3
#   afficher slection perso ()
#   demander choix valide (1, len (perso))
#   ajouter a la liste de l'équipe / perso[choix -1]
#   afficher équipe ()

# afficher selection perso ()
#   recuperer perso dans db
#   pour nombre de perso
#   afficher nom du perso + stats

# afficher équipe ()
#   print(liste de l'équipe) juste le nom




# classement ()
#   afficher classement


# quitter ()
#   quit()
