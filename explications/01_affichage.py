"""VERSION 1 — affichage
Lancer avec : python3 01_affichage.py
Garde HANOI_Huon_Loris.py dans le même dossier.
"""

import pyxel # import pyxel
from HANOI_Huon_Loris import creation_tours, tours_vers_matrice # import fonction du module HANOI_Huon_Loris


class JeuHanoi: # création classe JeuHanoi
    def __init__(self): #constructeur de la classe 
        pyxel.init(360, 260, title="Tours de Hanoi", fps=30) #fenetre de 360 p de largeur et 260 p de hauteur titre Tours de Hanoi et 30 fps 
        pyxel.mouse(True)#stylise le pointeur de la souris
        self.n = 5# stocke 5 comme nombre de disques
        self.tours = creation_tours(self.n)# création de 3 piles 
        self.centres = (60, 180, 300)#position horizontale des 3 tours
        self.base = 185#position verticale du socle des tours 
        pyxel.run(self.update, self.draw)#lancement de la boucle principale avec appel a update (gestion des actions) et draw (affichage)

    def update(self):#definition methode de mise a jour 
        # pas d'action dans la v1
        pass

    def draw(self):#definition methode d'affichage 
        pyxel.cls(0)#efface l'image affichée par du noir
        pyxel.text(10, 10, "LES TOURS DE HANOI", 7)# affiche un texte en x=10 et y=10 avec le texte LES TOURS DE HANOI en blanc
        matrice = tours_vers_matrice(self.tours, self.n)# création d'une matrice pour gérer l'affichage des tours

        for i in range(3):# parcours des 3 tours
            centre = self.centres[i]#recupere la position horizontale de la tour i 
            pyxel.rect(centre - 2, 60, 4, self.base - 60, 7)#dessin de la tige verticale de la tour i(x, y, largeur, hauteur ,couleur)
            pyxel.rect(centre - 50, self.base, 100, 4, 7)#dessin du socle de la tour i
            pyxel.text(centre - 3, 195, str(i + 1), 7)#affichage du numéro de la tour i

            for j in range(self.n):#parcours des disques de la tour i 
                disque = matrice[i][j]#lecture de la valeur a la tour i et a la position j 
                if disque != 0:#si le disque n'est pas vide
                    largeur = 15 + disque * 13#calcul de la largeur du disque
                    x = centre - largeur // 2#calcul de la position x du disque
                    y = self.base - (j + 1) * 18#calcul de la position y du disque
                    couleur = 7 + disque#calcul de la couleur du disque
                    pyxel.rect(x, y, largeur, 15, couleur)#dessin du disque avec un rectangle de 15 pixel de haut 
                    pyxel.text(centre - 2, y + 4, str(disque), 0)#affichage du numéro du disque
        pyxel.text(10, 220, "Version 1 : affichage des tours", 7)#affichage de la légende de la version 

if __name__ == "__main__":#lancement du jeu
    JeuHanoi()#création d'un objet JeuHanoi et lancement de la boucle principale
