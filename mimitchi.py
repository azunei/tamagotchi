import random

class Mimitchi:
    def __init__(self,nom):
        self.nom=nom
        self.espece="Mimitchi"
        self.faim=50
        self.energie=100
        self.bonheur=50
        self.sante=100
    
    def nourrir(self):
        print("--------------------Nourrir--------------------")
        if self.faim > 0:
            self.faim=max(0, self.faim -20) #si la faim devient négatif max(0, self.faim) le remet a 0
            print(f"{self.nom} a mangé!")
        else:
            self.sante=max(0,self.sante - 10)
            print(f"{self.nom} a trop mangé !") #si il mange trop il perd de la santé
        print("----------------------------------------")
    
    def etat(self):
        print("--------------------Etat--------------------")
        print(f" Faim : {self.faim}")
        print(f" Energie : {self.energie}")
        print(f" Bonheur : {self.bonheur}")
        print(f" Sante : {self.sante}")
        print("----------------------------------------")
        
    def addition(self,a,b):
        print("--------------------Addition--------------------")
        faute=[n for n in range(-5,6) if n!=0]
        x=random.choice(faute) #marge de la faute si mimitchi se trompe
        reussite=random.randint(1,100) #decide si ca gagne
        if -100 < a+b < 100:
            seuil,gain=80, 10 #seuil = % chance, gain = gain de bonheur
        elif -10000<a+b <10000: #plus le calcul est dur moins y'a de chance plus ca paie
            seuil,gain=50,20
        else:
            seuil,gain=30,40
        if reussite <= seuil:
            print(f"{a} + {b} = {a+b}pyon!")
            print(f"{self.nom} a trouvé la réponse !")
            self.bonheur=min(100,self.bonheur + gain)
        else:
            print(f"{a} + {b} = {a+b+x}pyon!")
            print(f"{self.nom} s'est trompé!")
            self.bonheur=max(0,self.bonheur - gain)
        print("----------------------------------------")
            
    def soustraction(self,a,b):
        print("--------------------Soustraction--------------------")
        faute=[n for n in range(-5,6) if n!=0]
        x=random.choice(faute) #marge de la faute si mimitchi se trompe
        reussite=random.randint(1,100) #decide si ca gagne
        if -100 < a-b < 100:
            seuil,gain=70, 15 #seuil = % chance, gain = gain de bonheur
        elif -10000<a-b <10000: #plus le calcul est dur moins y'a de chance plus ca paie
            seuil,gain=40,30
        else:
            seuil,gain=20,50
        if reussite <= seuil:
            print(f"{a} - {b} = {a-b}pyon!")
            print(f"{self.nom} a trouvé la réponse !")
            self.bonheur=min(100,self.bonheur + gain)
        else:
            print(f"{a} - {b} = {a-b+x}pyon!")
            print(f"{self.nom} s'est trompé!")
            self.bonheur=max(0,self.bonheur - gain)
        print("----------------------------------------")
    
    def multiplication(self,a,b):
        print("--------------------Multiplication--------------------")
        faute=[n for n in range(-5,6) if n!=0]
        x=random.choice(faute) #marge de la faute si mimitchi se trompe
        reussite=random.randint(1,100) #decide si ca gagne
        if -100 < a*b < 100:
            seuil,gain=70, 15 #seuil = % chance, gain = gain de bonheur
        elif -10000<a*b <10000: #plus le calcul est dur moins y'a de chance plus ca paie
            seuil,gain=30,40
        else:
            seuil,gain=20,70
        if reussite <= seuil:
            print(f"{a} x {b} = {a*b}pyon!")
            print(f"{self.nom} a trouvé la réponse !")
            self.bonheur=min(100,self.bonheur + gain)
        else:
            print(f"{a} x {b} = {a*b+a*x}pyon!")
            print(f"{self.nom} s'est trompé!")
            self.bonheur=max(0,self.bonheur - gain)
        print("----------------------------------------")
    
    def jouer(self):
        print("--------------------Jouer--------------------")
        print("1 - Addition")
        print("2 - Soustraction")
        print("3 - Multiplication")
        print("----------------------------------------")