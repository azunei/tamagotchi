from random import randint 

class Kuchipatchi :
    COULEURS = ["vert","rose","jaune"]
    NOURRITURES = {
        "burger": 4,
        "salade": 2,
        "steak": 3,
        "bonbon": 1,
        "riz cantonnais": 7,
        "pomme": 2,
        "lait": 3,
        "gateau": 5
    }
    def __init__(self, nom, couleur):
        self.nom = nom
        self.espece = "Kuchipatchi"
        self.faim = 5 
        self.energie = 5
        self.bonheur = 5
        if couleur in self.COULEURS:
            self.couleur = couleur
        else :
            self.couleur = "vert"
        self.vie = 10

    def nourrir (self):
        print("Nourritures :", ", ".join(self.NOURRITURES))
        while True:
            choix = input(f"Que veut-tu donner a {self.nom} : ").strip().lower()
            if choix in self.NOURRITURES:
                break
            print("Cet aliment n'existe pas, réessaie !")
        gain = self.NOURRITURES[choix]
        self.faim = min(10, self.faim + gain)
        taille = 10
        pleins = self.faim
        barre = "🟩" * pleins + "⬛" * (taille - pleins)
        print(f"{self.nom} mange : {choix} (+{gain}).")
        print(f"Faim : [{barre}]")

if __name__ == "__main__":
    kuchi = Kuchipatchi("Kuchi", "rose")
    print("Faim au départ :", kuchi.faim)
    kuchi.nourrir()
