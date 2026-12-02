from mimitchi import Mimitchi
from kuchipatchi import Kuchipatchi



def espece_choix():
    """ Permet de choisir les especes """
    print("1. Ginjirotchi")
    print("2. Kuchipatchi")
    print("3. Mimitchi")


def choix_des_especes(minimum, maximum):
    """ Permet le choix des especes """
    while True:
        saisie = input("Choix de votre espèce : ")
        if saisie.isdigit():
            nombre = int(saisie)
            if minimum <= nombre <= maximum:
                if nombre == 3:
                    print("Votre espèce : Mimitchi")
                elif nombre == 2:
                    print("Votre espèce : Kuchipatchi")
                else:
                    print("Votre espèce : Ginjirotchi")
                return nombre
        print("Erreur : veuillez entrer un choix valide.")
        



def afficher_menu_principal():
    """ Permet l'affichage du menu principal """
    print("1. Nourrir")
    print("2. Jouer")
    print("3. Dormir")
    print("4. Soigner")
    print("5. Voir l'état")
    print("0. Quitter")




def demander_choix(minimum, maximum):
    """ Permet de de demander le choix des actions """
    while True:
        texte = input("Entrer l'action a realiser : ")
        if texte.isdigit():
            nombre = int(texte)
            if minimum <= nombre <= maximum:
                return nombre
        print("Erreur : veuillez entrer un choix valide.")


def menu_jouer(creature):
    """ Permet de joindre la fonction jouer de Mimitchi """
    creature.jouer()
    choix = demander_choix(1, 3)
    if choix == 0:
        return afficher_menu_principal()
    else:
        a = int(input("Donner un entier :  "))
        b = int(input("Donner un entier :  "))
        if choix == 1:
            creature.addition(a, b)
        elif choix == 2:
            creature.soustraction(a, b)
        else:
            creature.multiplication(a, b)




def main():
    """Lance le jeu : accueil, création de la créature, puis menu."""
    print("Bienvenue dans TamagotchiLife")
    print("-----------------------------")

    
    
    espece_choix()

    espece = choix_des_especes(1, 3)

    nom_creature = input("Donne un nom à ta créature : ")
    if espece == 1:
        creature = Ginjirotchi(nom_creature)
    elif espece == 2:
        creature = Kuchipatchi(nom_creature, "vert")
    else:
        creature = Mimitchi(nom_creature)

    choix = -1
    while choix != 0:
        afficher_menu_principal()
        choix = demander_choix(0, 5)
        if choix == 1:
            creature.nourrir()
        elif choix == 2:
            menu_jouer(creature)
        elif choix == 3:
            print("Dormir : pas encore disponible")
        elif choix == 4:
            print("Soigner : pas encore disponible")
        elif choix == 5:
            creature.etat()
        else:
            print("Au revoir")


if __name__ == "__main__":
    main()        
            




        
    