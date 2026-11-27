from classes.affichage import Affichage


def choisir(vue, nombre=1):
    choix = None
    while choix is None:
        Affichage.console.clear()
        Affichage.console.line(2)
        choix = Affichage.display_vue(vue, nombre)
    return choix
