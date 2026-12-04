"""Interface Pyxel des tours de Hanoï, à lancer avec python hanoi_pyxel.py."""

import pyxel
from HANOI_Huon_Loris import (
    creer_pile, empiler, est_vide, sommet, creation_tours, deplacer,
    tours_vers_matrice, nb_etapes, preparer_solution,
)


class JeuHanoi:
    LARGEUR = 480
    HAUTEUR = 320
    CENTRES = (76, 176, 276)
    BASE = 230
    COULEURS = (0, 10, 9, 8, 14, 12, 11, 3, 2)

    def __init__(self, n=5, tours=None):
        if not isinstance(n, int) or not 1 <= n <= 8:
            raise ValueError('Choisir entre 1 et 8 disques')
        self.n = n
        self.vitesse = 1
        self.boutons = [
            (16, 269, 90, 18, 'AUTO [ESPACE]', 'auto'),
            (112, 269, 66, 18, 'PAS [N]', 'pas'),
            (184, 269, 70, 18, 'ANNULER [U]', 'annuler'),
            (260, 269, 76, 18, 'REJOUER [R]', 'rejouer'),
            (358, 90, 22, 18, '-', 'moins'),
            (434, 90, 22, 18, '+', 'plus'),
            (358, 128, 98, 18, 'VITESSE : NORMALE', 'vitesse'),
        ]
        self.recommencer()
        if tours is not None:
            self.tours = tours
        pyxel.init(self.LARGEUR, self.HAUTEUR, title='Les tours de Hanoi - Loris Huon', fps=30)
        pyxel.mouse(True)
        # Palette lisible sur fond bleu nuit.
        pyxel.colors[0] = 0x0B1020
        pyxel.colors[1] = 0x162139
        pyxel.colors[5] = 0x56708D
        pyxel.colors[6] = 0xAFBED0
        pyxel.colors[7] = 0xF1F6FF
        pyxel.colors[12] = 0x47D5EC
        pyxel.run(self.update, self.draw)

    def recommencer(self):
        self.tours = creation_tours(self.n)
        self.selection = None
        self.historique = []
        self.plan = None
        self.automatique = False
        self.animation = None
        self.attente = 0
        self.message = 'Choisis une tour de depart, puis une tour d arrivee.'
        self.erreur = False

    def matrice(self):
        return tours_vers_matrice(self.tours, self.n)

    def gagne(self):
        return self.matrice()[2] == list(range(self.n, 0, -1))

    def informer(self, message, erreur=False):
        self.message = message
        self.erreur = erreur

    def jouer(self, origine, cible, solution=False):
        if self.animation is not None:
            return False
        avant = self.matrice()
        if not deplacer(self.tours, origine, cible):
            self.informer('Impossible : un grand disque ne peut pas couvrir un petit.', True)
            return False
        h_origine = sum(k != 0 for k in avant[origine])
        h_cible = sum(k != 0 for k in avant[cible])
        disque = avant[origine][h_origine - 1]
        self.historique.append((origine, cible))
        self.selection = None
        if not solution:
            self.plan = None
        self.animation = {
            'origine': origine, 'cible': cible, 'disque': disque,
            'y_depart': self.BASE - 14 * h_origine,
            'y_arrivee': self.BASE - 14 * (h_cible + 1),
            'image': 0, 'duree': (42, 27, 15)[self.vitesse],
        }
        noms = 'ABC'
        self.informer('Disque ' + str(disque) + ' : ' + noms[origine] + ' -> ' + noms[cible])
        return True

    def choisir_tour(self, indice):
        if self.animation is not None:
            return
        if self.automatique:
            self.informer('Mets la resolution en pause pour jouer toi-meme.')
            return
        if self.selection is None:
            if est_vide(self.tours[indice]):
                self.informer('Cette tour est vide. Choisis une autre tour.', True)
            else:
                self.selection = indice
                self.informer('Tour ' + 'ABC'[indice] + ' choisie. Clique sur la destination.')
        elif self.selection == indice:
            self.selection = None
            self.informer('Selection annulee.')
        else:
            self.jouer(self.selection, indice)

    def prochain(self):
        if self.animation is not None:
            return
        if self.plan is None:
            self.plan = preparer_solution(self.tours, self.n)
        if self.plan:
            origine, cible = self.plan.pop(0)
            self.jouer(origine, cible, solution=True)
        else:
            self.automatique = False
            self.informer('Bravo ! Tous les disques sont sur la tour C.')

    def annuler(self):
        if self.animation is not None:
            return
        self.automatique = False
        self.selection = None
        self.plan = None
        if self.historique:
            origine, cible = self.historique.pop()
            deplacer(self.tours, cible, origine)
            self.informer('Dernier coup annule.')
        else:
            self.informer('Aucun coup a annuler.')

    def action(self, nom):
        if nom == 'auto':
            self.selection = None
            self.automatique = not self.automatique
            if self.gagne() and self.animation is None:
                self.automatique = False
                self.informer('Partie terminee. Clique sur REJOUER pour recommencer.')
            elif self.automatique:
                self.informer('Resolution automatique en cours...')
            else:
                self.informer('Pause. Tu peux reprendre ou jouer toi-meme.')
        elif nom == 'pas':
            self.automatique = False
            self.selection = None
            self.prochain()
        elif nom == 'annuler':
            self.annuler()
        elif nom == 'rejouer':
            self.recommencer()
        elif nom in ('moins', 'plus'):
            self.n = max(1, min(8, self.n + (1 if nom == 'plus' else -1)))
            self.recommencer()
        elif nom == 'vitesse':
            self.vitesse = (self.vitesse + 1) % 3

    def update(self):
        raccourcis = (
            (pyxel.KEY_SPACE, 'auto'), (pyxel.KEY_N, 'pas'),
            (pyxel.KEY_U, 'annuler'), (pyxel.KEY_R, 'rejouer'),
        )
        for touche, nom in raccourcis:
            if pyxel.btnp(touche):
                self.action(nom)
        for i, touche in enumerate((pyxel.KEY_1, pyxel.KEY_2, pyxel.KEY_3)):
            if pyxel.btnp(touche):
                self.choisir_tour(i)
        if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT):
            x, y = pyxel.mouse_x, pyxel.mouse_y
            for bx, by, largeur, hauteur, texte, nom in self.boutons:
                if bx <= x < bx + largeur and by <= y < by + hauteur:
                    self.action(nom)
                    break
            else:
                if 26 <= x < 326 and 84 <= y < 257:
                    self.choisir_tour(int((x - 26) // 100))
        if self.animation is not None:
            self.animation['image'] += 1
            if self.animation['image'] >= self.animation['duree']:
                self.animation = None
                self.attente = 6
                if self.gagne():
                    self.automatique = False
                    self.informer('Bravo ! Puzzle resolu en ' + str(len(self.historique)) + ' coups.')
        elif self.attente > 0:
            self.attente -= 1
        elif self.automatique:
            self.prochain()

    def texte_centre(self, x, y, texte, couleur=7):
        pyxel.text(x - len(texte) * 2, y, texte, couleur)

    def disque(self, x, y, taille, surligne=False):
        largeur = 16 + taille * 9
        gauche = x - largeur // 2
        couleur = self.COULEURS[taille]
        pyxel.rect(gauche, y, largeur, 12, couleur)
        pyxel.line(gauche + 2, y + 1, gauche + largeur - 3, y + 1, 7)
        pyxel.line(gauche, y + 11, gauche + largeur - 1, y + 11, 0)
        if surligne:
            pyxel.rectb(gauche - 2, y - 2, largeur + 4, 15, 7)
        self.texte_centre(x, y + 3, str(taille), 0)

    def dessiner_animation(self):
        a = self.animation
        t = a['image'] / a['duree']
        x0, x1 = self.CENTRES[a['origine']], self.CENTRES[a['cible']]
        haut = 94
        if t < 1 / 3:
            x = x0
            y = a['y_depart'] + (haut - a['y_depart']) * (t * 3)
        elif t < 2 / 3:
            x = x0 + (x1 - x0) * (t * 3 - 1)
            y = haut
        else:
            x = x1
            y = haut + (a['y_arrivee'] - haut) * (t * 3 - 2)
        self.disque(int(x), int(y), a['disque'])

    def draw(self):
        pyxel.cls(0)
        pyxel.rect(0, 0, 480, 3, 12)
        pyxel.text(16, 15, 'LES TOURS DE HANOI', 7)
        pyxel.text(16, 28, 'LORIS HUON  /  NSI  /  PYXEL', 6)
        pyxel.rect(16, 44, 320, 24, 1)
        pyxel.text(25, 53, 'COUPS : ' + str(len(self.historique)), 7)
        pyxel.text(145, 53, 'MINIMUM AU DEPART : ' + str(nb_etapes(self.n)), 12)
        pyxel.rect(16, 77, 320, 181, 1)
        matrice = self.matrice()
        for i, centre in enumerate(self.CENTRES):
            selection = self.selection == i
            if selection:
                pyxel.rectb(centre - 48, 82, 96, 172, 12)
            pyxel.rect(centre - 2, 110, 4, 120, 5)
            pyxel.rect(centre - 44, 230, 88, 5, 5)
            pyxel.rect(centre - 44, 230, 88, 1, 6)
            for j, taille in enumerate(matrice[i]):
                if taille == 0:
                    continue
                if self.animation is not None and i == self.animation['cible']:
                    if taille == self.animation['disque']:
                        continue
                dessus = j == self.n - 1 or matrice[i][j + 1] == 0
                self.disque(centre, self.BASE - 14 * (j + 1), taille, selection and dessus)
            self.texte_centre(centre, 244, str(i + 1) + ' - ' + 'ABC'[i], 12 if i == 2 else 7)
        if self.animation is not None:
            self.dessiner_animation()
        pyxel.rect(348, 44, 116, 214, 1)
        pyxel.text(358, 54, 'OBJECTIF : TOUR C', 12)
        pyxel.text(358, 77, 'DISQUES', 6)
        self.texte_centre(407, 96, str(self.n))
        pyxel.text(358, 117, 'ANIMATION', 6)
        pyxel.text(358, 160, 'CONTENU DES PILES', 6)
        for i in range(3):
            valeurs = [str(k) for k in matrice[i] if k != 0]
            contenu = ' '.join(valeurs) if valeurs else 'vide'
            pyxel.text(358, 175 + i * 14, 'ABC'[i] + ' : ' + contenu, 7)
        pyxel.text(358, 223, 'PETIT SUR GRAND', 12)
        pyxel.text(358, 236, '1 DISQUE PAR COUP', 6)
        for x, y, largeur, hauteur, texte, nom in self.boutons:
            actif = nom == 'auto' and self.automatique
            if nom == 'auto' and self.automatique:
                texte = 'PAUSE [ESPACE]'
            elif nom == 'vitesse':
                texte = 'VITESSE : ' + ('LENTE', 'NORMALE', 'RAPIDE')[self.vitesse]
            survol = x <= pyxel.mouse_x < x + largeur and y <= pyxel.mouse_y < y + hauteur
            pyxel.rect(x, y, largeur, hauteur, 12 if actif else (5 if survol else 1))
            pyxel.rectb(x, y, largeur, hauteur, 12 if actif or survol else 5)
            self.texte_centre(x + largeur // 2, y + 6, texte, 0 if actif else 7)
        pyxel.text(16, 296, self.message, 8 if self.erreur else 7)
        pyxel.text(16, 309, 'CLIC OU TOUCHES 1/2/3 : DEPART PUIS ARRIVEE  |  ECHAP : QUITTER', 6)
        if self.gagne() and self.animation is None:
            pyxel.rect(86, 85, 180, 19, 12)
            self.texte_centre(176, 92, 'BRAVO ! PUZZLE RESOLU', 0)


def affichage_pyxel(matrice, n):
    '''Ouvre le jeu depuis la matrice construite dans la partie C.'''
    if not isinstance(n, int) or not 1 <= n <= 8:
        raise ValueError('Choisir entre 1 et 8 disques')
    if len(matrice) != 3 or any(len(colonne) != n for colonne in matrice):
        raise ValueError('La matrice doit contenir trois tableaux de n valeurs')
    valeurs = [k for colonne in matrice for k in colonne if k != 0]
    if sorted(valeurs) != list(range(1, n + 1)):
        raise ValueError('Chaque disque de 1 à n doit apparaître une seule fois')
    tours = []
    for colonne in matrice:
        pile = creer_pile()
        precedent = n + 1
        zero_vu = False
        for k in colonne:
            if k == 0:
                zero_vu = True
            elif zero_vu or k >= precedent:
                raise ValueError('Les disques doivent être décroissants, puis les zéros')
            else:
                empiler(pile, k)
                precedent = k
        tours.append(pile)
    return JeuHanoi(n, tours)


if __name__ == '__main__':
    JeuHanoi()
