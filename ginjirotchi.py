class Ginjirotchi:
    NOURRITURES = {"salade": 3, "pomme": 2, "matcha": 1, "grec": 20}
    JEUX = ["jongle", "baignade", "sortie", "foot"]

    def __init__(self, nom):
        """Crée un Ginjirotchi avec ses valeurs de départ (0 à 100)."""
        self.nom = nom
        self.espece = "Ginjirotchi"
        self.faim = 30
        self.energie = 100
        self.bonheur = 45
        self.sante = 100
        self.poids = 10
        self.schizophrenie = 5
        self.tours_sans_jouer = 0

    def nourrir(self):
        """Fait manger un aliment : la faim baisse, trop manger fait grossir."""
        if self.faim == 0:
            print(f"{self.nom} n'a pas faim !")
            return False
        print("Nourritures :", ", ".join(self.NOURRITURES))
        nourriture = input("Que donner à manger : ").strip().lower()
        if nourriture not in self.NOURRITURES:
            print(f"{nourriture} n'est pas dans la liste.")
            return False
        gain = self.NOURRITURES[nourriture]
        if gain > self.faim:
            self.poids += 5
            print("Il a trop mangé : son poids augmente de 5 !")
        self.faim = max(0, self.faim - gain)
        print(f"{self.nom} mange : {nourriture}.")
        return True

    def jouer(self):
        """Fait jouer à un jeu : bonheur +10, énergie -10, schizophrénie -2."""
        if self.energie < 10:
            print(f"{self.nom} est trop fatigué pour jouer.")
            return False
        print("Jeux :", ", ".join(self.JEUX))
        jeu = input("À quel jeu jouer : ").strip().lower()
        if jeu not in self.JEUX:
            print("Ce jeu n'est pas dans la liste.")
            return False
        self.bonheur = min(100, self.bonheur + 10)
        self.energie -= 10
        self.poids = max(1, self.poids - 1)
        self.schizophrenie = max(0, self.schizophrenie - 10)
        self.tours_sans_jouer = 0
        print(f"{self.nom} joue à {jeu} (bonheur +10).")
        return True

    def dormir(self):
        """Fait dormir : énergie +40, schizophrénie -3."""
        if self.energie >= 90:
            print(f"{self.nom} n'est pas fatigué.")
            return False
        self.energie = min(100, self.energie + 40)
        self.schizophrenie = max(0, self.schizophrenie - 3)
        print(f"{self.nom} dort (énergie +40).")
        return True

    def soigner(self):
        """Soigne : la santé remonte."""
        if self.sante >= 100:
            print(f"{self.nom} est en pleine forme.")
            return False
        self.sante = min(100, self.sante + 20)
        print(f"{self.nom} est soigné (santé +20).")
        return True

    def passer_tour(self):
        """Fait évoluer les besoins à chaque tour."""
        self.faim = min(100, self.faim + 5)
        self.energie = max(0, self.energie - 3)
        self.bonheur = max(0, self.bonheur - 3)
        self.tours_sans_jouer += 1
        if self.tours_sans_jouer >= 5:
            self.schizophrenie = min(100, self.schizophrenie + 5)
            print(f"{self.nom} s'ennuie, il devient bizarre...")
        if self.faim >= 100:
            self.sante = max(0, self.sante - 10)
            print(f"{self.nom} meurt de faim !")
        if self.schizophrenie >= 100:
            self.sante = 0
            print(f"{self.nom} est devenu trop fou et ne veut plus de vous.")

    def etat(self):
        """Affiche les quatre caractéristiques, le poids et la schizophrénie."""
        print("--------------------Etat--------------------")
        print(f" Faim : {self.faim}")
        print(f" Energie : {self.energie}")
        print(f" Bonheur : {self.bonheur}")
        print(f" Sante : {self.sante}")
        print(f" Poids : {self.poids}")
        print(f" Schizophrenie : {self.schizophrenie}")
        print("----------------------------------------")