import time

class ginjirotchi:
    bouffe ={"salade": 3 ,
             "pomme": 2,
             "matcha": 1,
             "grec":20,
             }
    def __init__(self, nom):
        self.nom = nom
        self.faim = 30 
        self.joie=45
        self.propreté=25
        self.scizophrenie=5
        self.poid=10
        self.besoin=20
    
    

    def nourir(self):
        nourriture=input("quelle nourriture le faire manger : salade,pomme,matcha ou grec:  ")
        if nourriture in self.bouffe:

            if self.faim + self.bouffe[nourriture] >50:
                self.poid+=5
                self.faim=50
                print("le poid a augmenter de 5")
            else:
                self.faim+=self.bouffe[nourriture]
                print(f"le niveau de faim est maintenant de {self.faim} /50")
        else:
            print(f"{nourriture}n'est pas dans la liste ")


    def joue(self):
        jeu=input("quelle jeu veut tu jouer:  jongle, baignade, sortie, foot:  ")
        jeu_dispo=["jongle","baignade","sortie","foot"]
        if jeu in jeu_dispo:
            self.joie+=10
            self.poid-=1
            self.propreté-=5
        else:
            print("le jeux n'est pas dans la liste")

    def toillette(self):
        self.besoin-=10
        print(f"{self.nom} est aller au toillette et son niveau d'aller au toillette est tomber a {self.besoin}")

    
            

    def temps(self):
            dernier_ajout_schizo = time.monotonic()
            dernier_ajout_faim = time.monotonic()
            dernier_ajout_propreté = time.monotonic()
            dernier_ajout_besoin = time.monotonic()
            dernier_ajout_joie = time.monotonic()


            while True:
                maintenant = time.monotonic()

                if maintenant - dernier_ajout_schizo >= 600:
                    self.scizophrenie += 5
                    dernier_ajout_schizo = maintenant
                    
                    if self.scizophrenie >= 50:
                        print("Le Tamagotchi est devenu trop fou et ne veut plus de vous.")
                        break

                if maintenant - dernier_ajout_faim >= 60:
                    self.faim -= 3
                    dernier_ajout_faim = maintenant
                    
                    if self.faim <= 0:
                        print("Le Tamagotchi est mort de faim.")
                        break

                if maintenant - dernier_ajout_propreté >= 60:
                                    self.propreté -= 3
                                    dernier_ajout_propreté = maintenant
                                    
                                    if self.propreté <= 0:
                                        print("Le Tamagotchi est mort car il etait trop sal.")
                                        break
                
                if maintenant - dernier_ajout_besoin >= 60:
                                    self.besoin += 3
                                    dernier_ajout_besoin = maintenant
                                    
                                    if self.besoin >= 50:
                                        print("Le Tamagotchi a vraiment besoin d'aller au toilet.")
                
                if maintenant - dernier_ajout_joie >= 60:
                                    self.joie -= 3
                                    dernier_ajout_joie = maintenant
                                    
                                    if self.joie <= 0:
                                        print("Le Tamagotchi s'ennuie enormement.")
                
        #            time.sleep(0.1)  # Soulage le processeur   

    def stat(self):
          print(f"le niveau de faim est de {self.faim}/50\n")
          print(f"le niveau de propreté est de {self.propreté}/50\n")
          print(f"le niveau de besoin est de {self.besoin}/50\n")
          print(f"le niveau de joie est de {self.joie}/50\n")
          print(f"le niveau de scizophrenie est de {self.scizophrenie}/50\n")
          print(f"le poid de {self.nom}est de {self.poid}/50\n")
            




