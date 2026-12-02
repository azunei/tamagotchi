from random import randint 

class Kuchipatchi :
    COULEURS = ["vert","rose","jaune"]
    NOURRITURES = {
        "burger": 25,
        "salade": 15,
        "steak": 20,
        "bonbon": 5,
        "riz cantonnais": 35,
        "pomme": 10,
        "lait": 10,
        "gateau": 30
    }
    def __init__(self, nom, couleur):
        self.nom = nom
        self.espece = "Kuchipatchi"
        self.faim = 50 
        self.energie = 50
        self.bonheur = 50
        if couleur in self.COULEURS:
            self.couleur = couleur
        else :
            self.couleur = "vert"
        self.vie = 100

    def faim (self, aliment):
        if aliment not in self.NOURRITURES:
            print("Cette aliment n'existe pas")
            return  
