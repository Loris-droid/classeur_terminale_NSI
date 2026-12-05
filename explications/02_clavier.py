"""VERSION 2 — clavier
Lancer avec : python3 02_clavier.py
Garde HANOI_Huon_Loris.py dans le même dossier.
"""

import pyxel
from HANOI_Huon_Loris import creation_tours, tours_vers_matrice, deplacer, est_vide


class JeuHanoi:
    def __init__(self):
        pyxel.init(360, 260, title="Tours de Hanoi", fps=30)
        pyxel.mouse(True) 
        self.n = 5
        self.tours = creation_tours(self.n)
        self.centres = (60, 180, 300)
        self.base = 185
        self.selection = None # pas de selction de tours au début
        self.message = "Choisis une tour avec 1, 2 ou 3" #stockage d'un message a faire afficher par draw
        pyxel.run(self.update, self.draw)

    def update(self):
        if pyxel.btnp(pyxel.KEY_1): # si la touche 1 est appuyée
            self.choisir_tour(0) #on appelle choisir_tour avec l'indice 0 pour la tour 1
        if pyxel.btnp(pyxel.KEY_2): # si la touche 2 est appuyée
            self.choisir_tour(1)#on appelle choisir_tour avec l'indice 1 pour la tour 2
        if pyxel.btnp(pyxel.KEY_3):# si la touche 3 est appuyée
            self.choisir_tour(2)#on appelle choisir_tour avec l'indice 2 pour la tour 3

    def choisir_tour(self, indice): # défini une methode avec self et indice comme parametres
        if self.selection is None:# si aucune tour n'est selectionnée
            if est_vide(self.tours[indice]):#si la pile choisie est vide 
                self.message = "La tour est vide"#affichage d'un message comme quoi on ne peux pas prendre de disque
            else:
                self.selection = indice # memorisation de la tour de départ 
                self.message = "Choisis la tour d'arrivee" # affichage d'un message pour choisir le tour d'arrivée
        elif self.selection == indice: # si la meme tour est selectionée
            self.selection = None# on annule la selection
            self.message = "Selection annulee" # on préviens que la selection est annnulée
        else:
            origine = self.selection # on mémorise la tour de depart
            self.selection = None # on annule la selection
            if deplacer(self.tours, origine, indice): # on appele la fonction du module 
                self.message = "Deplacement effectue" # si true on effectue le déplacement
            else:
                self.message = "Deplacement interdit"# si false on affiche un message pour prévenir que le déplacement n'est pas possible 

    def draw(self):
        pyxel.cls(0)
        pyxel.text(10, 10, "LES TOURS DE HANOI", 7)
        matrice = tours_vers_matrice(self.tours, self.n)

        for i in range(3):
            centre = self.centres[i]
            # Une tour est une tige verticale et un socle horizontal.
            pyxel.rect(centre - 2, 60, 4, self.base - 60, 7)
            pyxel.rect(centre - 50, self.base, 100, 4, 7)
            pyxel.text(centre - 3, 195, str(i + 1), 7)

            for j in range(self.n):
                disque = matrice[i][j]
                if disque != 0:
                    largeur = 15 + disque * 13
                    x = centre - largeur // 2
                    y = self.base - (j + 1) * 18
                    couleur = 7 + disque
                    pyxel.rect(x, y, largeur, 15, couleur)
                    pyxel.text(centre - 2, y + 4, str(disque), 0)
        pyxel.text(10, 215, self.message, 7) # affichege du message suivant les touche dans choisir_tour
        pyxel.text(10, 230, "Touches 1, 2, 3 : depart puis arrivee", 6)# affichege des touches disponibles 

if __name__ == "__main__":
    JeuHanoi()
