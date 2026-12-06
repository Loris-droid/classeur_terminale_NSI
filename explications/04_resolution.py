"""VERSION 4 — resolution
Lancer avec : python3 04_resolution.py
Garde HANOI_Huon_Loris.py dans le même dossier.
"""

import pyxel
from HANOI_Huon_Loris import creation_tours, tours_vers_matrice, deplacer, est_vide, preparer_solution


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
        self.plan = None #pas de plan de résolution pour l'instant 
        self.automatique = False # mode automatique desactivé au départ
        self.attente = 0 #compteur de temps pour les coups
        pyxel.run(self.update, self.draw)

    def update(self):
        if pyxel.btnp(pyxel.KEY_1):
            self.choisir_tour(0)
        if pyxel.btnp(pyxel.KEY_2):
            self.choisir_tour(1)
        if pyxel.btnp(pyxel.KEY_3):
            self.choisir_tour(2)
        if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT):
            x, y = pyxel.mouse_x, pyxel.mouse_y
            if 0 <= x < 360 and 40 <= y < 200:
                indice = x // 120
                self.choisir_tour(indice)
        if pyxel.btnp(pyxel.KEY_SPACE): # détection de l'appui sur la touche espace 
            self.automatique = not self.automatique# inversement du booleen du mode autom
            self.message = "Auto en cours" if self.automatique else "Pause"#affichage d'un message en fonction de l'activation du mode 
        if pyxel.btnp(pyxel.KEY_N): # détection de l'appui sur la touche N
            self.automatique = False #désactivation du mode auto
            self.prochain_coup()# jouer le prochain coup 

        if self.automatique: # si le mode auto est activé
            self.attente += 1 # on incrémente de 1 le compteur
            if self.attente >= 15:  # si le compteur est supérieur ou égal à 15 (0.5s)
                self.attente = 0 # on remet le compteur a 0
                self.prochain_coup()# on joue le prochain coup

    def choisir_tour(self, indice):
        if self.automatique:# si mode auto actif on ne peut pas choisir de tour 
            self.message = "Mets la resolution en pause" # on affiche un message pour prévenir l'utilisateur 
            return # on quitte la fonction 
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
                self.plan = None  # si un coup manuel est reussi on efface le plan pour recalculer si on relance le mode auto 
            else:
                self.message = "Deplacement interdit"

    def prochain_coup(self): # création méthode prochain coup 
        if self.plan is None: # si le plan est vide
            self.plan = preparer_solution(self.tours, self.n)# on prépare un nouveau plan 
        if not self.plan: # si le plan est vide
            self.automatique = False# on arrete le mode auto
            self.message = "Tous les disques sont sur la tour C"# on préviens l'utilisateur 
            return # on quitte la fonction 
        origine, cible = self.plan.pop(0) # on retire le premier couple de la liste du plan et on le stocke dans origine et cible
        if deplacer(self.tours, origine, cible):# on applique le déplacement du disque
            self.selection = None # on efface la selection
            self.message = "Coup automatique effectue"# on préviens l'utilisateur 

    def draw(self):
        pyxel.cls(0)
        pyxel.text(10, 10, "LES TOURS DE HANOI", 7)
        matrice = tours_vers_matrice(self.tours, self.n)

        for i in range(3):
            centre = self.centres[i]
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
        pyxel.text(10, 210, self.message, 7)
        pyxel.text(10, 222, "Clic ou 1, 2, 3 : jouer", 6)
        pyxel.text(10, 234, "ESPACE : auto/pause  N : un coup", 6)

if __name__ == "__main__":
    JeuHanoi()
