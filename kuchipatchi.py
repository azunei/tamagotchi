from random import randint 
import time 

class Kuchipatchi :
    INTERVALLE_ENERGIE = 20
    COUT_JEU = 1 
    CHANCE_TRICHE = 20
    COULEURS = ["vert","rose","jaune"] 
    NOURRITURES = {
        "burger": 4,
        "salade": 2,
        "steak": 3,
        "bonbon": 1,
        "riz cantonnais": 7,
        "pomme": 2,
        "lait": 3,
        "gateau": 5,
        "tama-donuts": 4}
    JEUX = ["chifoumi"]


    def __init__(self, nom, couleur):
        """initialisations des variables"""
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
        self.last_maj_stam = time.time()


    def triche (self):
        return randint(1, 100) <= self.CHANCE_TRICHE

    def hesite (self):
        print(f"{self.nom} réfléchie ...")
        time.sleep(2)
        print(f"{self.nom} a triché 😏")

 
    def chifoumi (self):
        choix_possibles = ["pierre","papier", "ciseaux"]
        bat = {"pierre": "ciseaux",
               "ciseaux": "papier",
               "papier":"pierre"}#Pour savoir quoi gagne contre quoi
        gagne_contre = {"pierre":"papier",
                        "papier":"ciseaux",
                        "ciseaux":"pierre"}#La même chose qu'avant mais dans l'autres sens, pour quand kuchi triche
        while True :
            choix_shm = input(f"Choisie entre : pierre, papier, ou ciseaux : ").strip().lower()
            if choix_shm in choix_possibles :
                break
            print("Ce jeux n'héxiste pas, réessaie !")
        k = choix_possibles[randint(0,2)]
        if self.triche():
            self.hesite()
            k = gagne_contre[choix_shm]
        print(f"{self.nom} joue : {k}")
        if k == choix_shm :
            print("Egalité !")
        elif bat[choix_shm] == k : 
            print("Tu as gagné ! ")
        else :
            print(f"Tu as perdu, {self.nom} a gagné !")
        self.energie = max(0, self.energie - self.COUT_JEU)
        
        
    def stam (self):
        """fonction qui baisse son énergie en continue dans le temps """
        ecoule = time.time() - self.last_maj_stam
        perdus = int(ecoule // self.INTERVALLE_ENERGIE)
        if perdus > 0 :
            self.energie = max(0, self.energie - perdus)
            self.last_maj_stam += perdus * self.INTERVALLE_ENERGIE

    def assez_energie (self,cout=None):
        """fonction qui vérifie l'energie de kuchipatchi"""
        if cout is None :
            cout = self.COUT_JEU
        self.stam()
        if self.energie < cout : 
            print(f"{self.nom} est trop fatiguée")
            return False
        return True
    
    def nourrir (self):
        """ fonction qui permet de donner de la nourriture a kuchipatchi et qui augment sa faim"""
        print("Nourritures :", ", ".join(self.NOURRITURES))
        while True:
            choix = input(f"Que veut-tu donner a {self.nom} : ").strip().lower()#strip, enleve les espaces et lower met tous en minuscules
            if choix in self.NOURRITURES:
                break
            print("Cet aliment n'existe pas, réessaie !")
        gain = self.NOURRITURES[choix]
        self.faim = min(10, self.faim + gain)
        print(f"{self.nom} mange : {choix} (+{gain}).")


    def afficher_barre (self, valeur, titre=""):
        """ affiche une barre avec des carre vert et noir pour chaque tache"""
        taille = 10
        pleins = max(0, min(taille, valeur))
        pourcentage = pleins * 100 // taille 
        barre = "🟩" * pleins + "⬛" * (taille - pleins)
        print(f"{titre:<8}[{barre}] {pourcentage}%")

    def afficher_en_direct(self, stat, titre=""):
        """affiche la barre d'une stat qui s'écrase et se met à jour (Ctrl+C pour arrêter) stat = "faim", "energie", "bonheur" ou "vie" """
        try:
            while True:
                self.stam()                      # met l'énergie à jour
                valeur = getattr(self, stat)     # relit la stat à chaque tour
                taille = 10
                pleins = max(0, min(taille, valeur))
                barre = "🟩" * pleins + "⬛" * (taille - pleins)
                print(f"\r{titre:<8}[{barre}] {pleins * 10}%      ", end="", flush=True)
                time.sleep(1)
        except KeyboardInterrupt:
            print("\nArrêt de l'affichage.")

if __name__ == "__main__":
    kuchi = Kuchipatchi("Kuchi", "rose")
    kuchi.energie = 5
    kuchi.afficher_en_direct("energie", "Énergie")
kuchi.afficher_en_direct("energie", "Énergie")
kuchi.afficher_en_direct("faim", "Faim")
kuchi.afficher_en_direct("bonheur", "Bonheur")
kuchi.afficher_en_direct("vie", "Vie")