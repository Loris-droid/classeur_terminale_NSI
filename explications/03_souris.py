"""VERSION 3 — souris
Lancer avec : python3 03_souris.py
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
        self.selection = None
        self.message = "Choisis une tour avec 1, 2 ou 3"
        pyxel.run(self.update, self.draw)

    def update(self):
        # Une touche indique d'abord le départ puis l'arrivée.
        if pyxel.btnp(pyxel.KEY_1):
            self.choisir_tour(0)
        if pyxel.btnp(pyxel.KEY_2):
            self.choisir_tour(1)
        if pyxel.btnp(pyxel.KEY_3):
            self.choisir_tour(2)
        # Un clic dans la zone des tours fait la même chose que les touches.
        if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT):# detection d'un clic sur le bouton gauche de la souris
            x, y = pyxel.mouse_x, pyxel.mouse_y#recuperation coordonnées x et y du clic 
            if 0 <= x < 360 and 40 <= y < 200:# verification que le clic se situe dans la zone des tours 
                indice = x // 120 # divise la fenetre en  parties qui donne 0, 1, 2
                self.choisir_tour(indice)# appele de la methode choisir_tour avec l'indice de la tour choisie

    def choisir_tour(self, indice):
        if self.selection is None:
            if est_vide(self.tours[indice]):
                self.message = "La tour est vide"
            else:
                self.selection = indice
                self.message = "Choisis la tour d'arrivee"
        elif self.selection == indice:
            self.selection = None
            self.message = "Selection annulee"
        else:
            origine = self.selection
            self.selection = None
            if deplacer(self.tours, origine, indice):
                self.message = "Deplacement effectue"
            else:
                self.message = "Deplacement interdit"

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
        pyxel.text(10, 215, self.message, 7)
        pyxel.text(10, 230, "Clic ou touches 1, 2, 3", 6)

if __name__ == "__main__":
    JeuHanoi()
