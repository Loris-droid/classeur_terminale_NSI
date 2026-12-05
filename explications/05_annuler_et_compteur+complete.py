"""VERSION 5 — annuler et compteur
Lancer avec : python3 05_annuler_et_compteur.py
Garde HANOI_Huon_Loris.py dans le même dossier.
"""

import pyxel
from HANOI_Huon_Loris import creation_tours, tours_vers_matrice, deplacer, est_vide, preparer_solution, nb_etapes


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
        self.plan = None
        self.automatique = False
        self.attente = 0
        self.historique = [] #création d'un historique des coups joués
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
        if pyxel.btnp(pyxel.KEY_SPACE):
            self.automatique = not self.automatique
            self.message = "Auto en cours" if self.automatique else "Pause"
        if pyxel.btnp(pyxel.KEY_N):
            self.automatique = False
            self.prochain_coup()

        if self.automatique:
            self.attente += 1
            if self.attente >= 15:
                self.attente = 0
                self.prochain_coup()
        if pyxel.btnp(pyxel.KEY_U): # détection appui sur la touche U
            self.annuler()# appel fonction annuler 
        if pyxel.btnp(pyxel.KEY_R):# détection appui sur la touche R
            self.recommencer()# appel fonction recommencer

    def choisir_tour(self, indice):
        if self.automatique:
            self.message = "Mets la resolution en pause"
            return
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
                self.plan = None 
                self.historique.append((origine, indice))# si le coup est réussi on ajoute le couple a la fin de l'historique
            else:
                self.message = "Deplacement interdit"

    def prochain_coup(self):
        if self.plan is None:
            self.plan = preparer_solution(self.tours, self.n)
        if not self.plan:
            self.automatique = False
            self.message = "Tous les disques sont sur la tour C"
            return
        origine, cible = self.plan.pop(0)
        if deplacer(self.tours, origine, cible):
            self.historique.append((origine, cible))# si le coup est réussi on ajoute le couple a la fin de l'historique
            self.selection = None
            self.message = "Coup automatique effectue"

    def annuler(self):
        self.automatique = False # on arrete le mode auto
        self.selection = None# on efface la selection
        self.plan = None# on efface le plan de résolution
        if self.historique:# si l'historique n'est pas vide
            origine, cible = self.historique.pop()#on retire le dernier coup de l'historique et on récupere ses valeurs
            deplacer(self.tours, cible, origine)#on effectue le déplacement mais inversé (cible vers origine)
            self.message = "Dernier coup annule"# on préviens l'utilisateur
        else:
            self.message = "Aucun coup a annuler"# on préviens l'utilisateur que il n'y a pas de coups a annuler

    def recommencer(self):
        self.tours = creation_tours(self.n) # recrée 3 piles
        self.selection = None# on efface la selection
        self.historique = []# on efface l'historique des coups joués
        self.plan = None# on efface le plan de résolution
        self.automatique = False# on arrete le mode auto
        self.attente = 0# on remet le compteur a 0
        self.message = "Nouvelle partie"# on préviens l'utilisateur que une nouvelle partie est lancée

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
        pyxel.text(10, 205, self.message, 7)
        pyxel.text(10, 216, "Coups : " + str(len(self.historique)), 7)# affichage du nombre de coups joues dans l'historique 
        pyxel.text(125, 216, "Minimum au depart : " + str(nb_etapes(self.n)), 7)#affiche le minimum de coups pour résoudre le jeu 
        pyxel.text(10, 228, "Clic ou 1, 2, 3 : jouer", 6)
        pyxel.text(10, 240, "ESPACE : auto  N : pas  U : annuler  R : rejouer", 6)

if __name__ == "__main__":
    JeuHanoi()
