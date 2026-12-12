
# Appels des class
# ----------------------------------------
from mimitchi import Mimitchi
from kuchipatchi import Kuchipatchi
from ginjirotchi import Ginjirotchi



# FONCTIONS COMMUNES A TOUTES LES ESPECES
# -------------------------------------------


def espece_choix():
    """ Permet l'affichage des especes """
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
    """ Permet de demander le choix des actions """
    while True:
        texte = input("Entrer l'action a realiser : ")
        if texte.isdigit():
            nombre = int(texte)
            if minimum <= nombre <= maximum:
                return nombre
        print("Erreur : veuillez entrer un choix valide.")


def demander_entier(message):
    """Demande un entier positif jusqu'à obtenir une saisie valide."""
    while True:
        texte = input(message)
        if texte.isdigit():
            return int(texte)
        print("Erreur : veuillez entrer un nombre entier positif.")



def action_simple(creature, nom_methode, message_absent):
    """Appelle une méthode si l'espèce la possède. """
    if hasattr(creature, nom_methode):
        resultat = getattr(creature, nom_methode)()
        return resultat is not False
    print(message_absent)
    return False


def action_jouer(creature):
    """Lance le mini-jeu correspondant à l'espèce."""
    if creature.espece == "Kuchipatchi":
        creature.chifoumi()
        return True
    if creature.espece == "Ginjirotchi":
        return creature.jouer()
    menu_jouer(creature)
    return True


# Partie visuel en ASCII 
# ---------------------------------------------------------
DESSINS = {
    # Dessins pour GINJIROTCHI
    "Ginjirotchi": {
        "content": "  /\\_/\\\n ( ^.^ )\n  > v <",
        "triste":  "  /\\_/\\\n ( T.T )\n  > ^ <",
        "mange":   "  /\\_/\\\n ( ^o^ )\n  > m <",
        "dort":    "  /\\_/\\\n ( -.- ) zZ\n  > _ <",
        "malade":  "  /\\_/\\\n ( x.x )\n  > ~ <",
    },
    # Dessins pour KUCHIPATCHI
    "Kuchipatchi": {
        "content":  "   /\\_/\\\n ( ^.^ )\n  > v <",
        "triste":   "  /\\_/\\\n ( T.T )\n  > ^ <",
        "mange":    "  /\\_/\\\n ( ^o^ )\n  > m <",
        "dort":     "  /\\_/\\\n ( -.- ) zZ\n  > _ <",
        "malade":   "  /\\_/\\\n ( x.x )\n  > ~ <",
    },
    # Dessins pour MIMITCHI
    "Mimitchi": {
        "content":  "   /\\_/\\\n ( ^.^ )\n  > v <",
        "triste":   "  /\\_/\\\n ( T.T )\n  > ^ <",
        "mange":    "  /\\_/\\\n ( ^o^ )\n  > m <",
        "dort":     "  /\\_/\\\n ( -.- ) zZ\n  > _ <",
        "malade":   "  /\\_/\\\n ( x.x )\n  > ~ <",
    }
}


def afficher_creature(creature, humeur):
    """Affiche le dessin de la créature pour l'humeur donnée."""
    print(DESSINS[creature.espece][humeur])


def humeur_selon_etat(creature):
    """Déduit l'humeur de la créature à partir de ses caractéristiques."""
    if creature.sante < 30:
        return "malade"
    if creature.bonheur < 30:
        return "triste"
    return "content"



# FONCTIONS SPECIFIQUES A MIMITCHI
# --------------------------------------------------------------

# Fonction pour MIMITCHI : sous-menu des calculs (addition, soustraction, multiplication)
def menu_jouer(creature):
    """Lance le mini-jeu correspondant à l'espèce de la créature."""
    if creature.espece == "Kuchipatchi":
        creature.chifoumi()
        return
    creature.jouer()
    choix = demander_choix(1, 3)
    a = demander_entier("Premier nombre : ")
    b = demander_entier("Deuxième nombre : ")
    if choix == 1:
        creature.addition(a, b)
    elif choix == 2:
        creature.soustraction(a, b)
    else:
        creature.multiplication(a, b)



# FONCTIONS SPECIFIQUES A KUCHIPATCHI
# -------------------------------------------------------------------




# FONCTIONS SPECIFIQUES A GINJIROTCHI
# -----------------------------------------------------------------




# PROGRAMME PRINCIPAL
# ----------------------------------------------------------------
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
        action_faite = False
        humeur = None
        if choix == 1:
            action_faite = action_simple(creature, "nourrir", "Nourrir indisponible.")
            humeur = "mange"
        elif choix == 2:
            action_faite = action_jouer(creature)
        elif choix == 3:
            action_faite = action_simple(creature, "dormir", "Dormir pas encore disponible.")
            humeur = "dort"
        elif choix == 4:
            action_faite = action_simple(creature, "soigner", "Soigner pas encore disponible.")
            humeur = "content"
        elif choix == 5:
            action_simple(creature, "etat", "État pas encore disponible.")
        else:
            print("Au revoir")

        if action_faite and hasattr(creature, "passer_tour"):
            creature.passer_tour()

        if choix != 0:
            if not action_faite or humeur is None:
                humeur = humeur_selon_etat(creature)
            afficher_creature(creature, humeur)


if __name__ == "__main__":
    main()