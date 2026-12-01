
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
        texte = input("Entrer l'action à réaliser : ")
        if texte.isdigit():
            nombre = int(texte)
            if minimum <= nombre <= maximum:
                return nombre
        print("Erreur : veuillez entrer un choix valide.")




def main():
    """Lance le jeu : accueil, création de la créature, puis menu."""
    print("Bienvenue dans TamagotchiLife")
    print("-----------------------------")
    
    espece_choix()

    espece = choix_des_especes(1, 3)

    nom_creature = input("Donne un nom à ta créature : ")

    afficher_menu_principal()
    choix = demander_choix(0, 5)
    print(choix)


if __name__ == "__main__":
    main()        
            




        
    