"""Tours de Hanoï : démonstration automatique avec Pyxel.

Les piles et la conversion en matrice proviennent du notebook HANOI_Pratique_C.
Modifie NB_DISQUES et IMAGES_ENTRE_COUPS pour changer la démonstration.
"""

import pyxel

NB_DISQUES =6
IMAGES_ENTRE_COUPS = 20  # 20 images à 30 images/seconde : environ 0,67 seconde

def creer_pile():
    '''Renvoie une pile vide'''
    return []


def est_vide(pile):
    '''Renvoie un booléen, True si la pile est vide et False sinon'''
    return pile == []


def empiler(pile, element):
    '''Empile element au sommet de pile'''
    pile.append(element)


def depiler(pile):
    '''Renvoie et enlève la valeur du sommet de pile'''
    assert not est_vide(pile), "Pile vide"
    return pile.pop()


def sommet(pile):
    
    ''' Renvoie la valeur au sommet de la pile mais sans la supprimer de la pile '''
    if est_vide(pile):
        raise IndexError('pile vide')
    else :
        valeur = depiler(pile)
        empiler(pile,valeur)
        return valeur


def mettre_disques(pile, n):
    '''met des disques de taille n à 1 sur la pile'''
    for i in range(n,0,-1):
        empiler(pile,i)


def creation_tours(n):
    ''' renvoie une liste de 3 piles,
    la première correspond à la pile des n disques,
    les autres étant vides.'''
    p1 = creer_pile()
    p2 = creer_pile()
    p3 = creer_pile()
    mettre_disques(p1, n)
    return [p1,p2,p3]


def deplacer(tours, origine, cible):
    '''
    déplace la valeur au sommet de la pile d’indice origine vers le sommet de la pile d’indice cible.
    Si le déplacement n’est pas possible, parce qu’il ne respecte pas les règles du jeu, les piles ne sont pas modifiées.
    '''
    origine = tours[origine]
    cible = tours[cible]
    if not est_vide(origine) and (est_vide(cible) or sommet(origine) < sommet(cible)) :
        empiler(cible,depiler(origine))


def pile_vers_tableau(pile, n):
    tableau = [0] * n
    etape = creer_pile()

    i = 0

    while not est_vide(pile):
        valeur = depiler(pile)
        empiler(etape, valeur)

    while not est_vide(etape):
        valeur = depiler(etape)
        tableau[i] = valeur
        empiler(pile, valeur)
        i += 1

    return tableau


def tours_vers_matrice(tours, n):
    '''
    Renvoie le tableau à deux dimensions correspondant aux tours.
    '''
    matrice = []

    for pile in tours:
        matrice.append(pile_vers_tableau(pile, n))

    return matrice


def solution(n, origine, cible, intermediaire):
    """Produit les déplacements récursivement, un par un, sans déplacer de disque."""
    if n > 0:
        yield from solution(n - 1, origine, intermediaire, cible)
        yield origine, cible
        yield from solution(n - 1, intermediaire, cible, origine)


class JeuHanoi:
    def __init__(self):
        pyxel.init(360, 250, title="Tours de Hanoi - resolution automatique", fps=30)
        self.n = NB_DISQUES
        if not 1 <= self.n <= 6:
            raise ValueError("Choisir entre 1 et 6 disques")
        self.tours = creation_tours(self.n)
        self.mouvements = solution(self.n, 0, 2, 1)
        self.compteur_images = 0
        self.compteur_coups = 0
        self.termine = False
        self.centres = (60, 180, 300)
        self.base = 185
        pyxel.run(self.update, self.draw)

    def update(self):
        if self.termine:
            return

        self.compteur_images += 1
        if self.compteur_images >= IMAGES_ENTRE_COUPS:
            self.compteur_images = 0
            try:
                origine, cible = next(self.mouvements)
            except StopIteration:
                self.termine = True
                return
            deplacer(self.tours, origine, cible)
            self.compteur_coups += 1
            if self.compteur_coups == 2 ** self.n - 1:
                self.termine = True

    def draw(self):
        pyxel.cls(0)
        pyxel.text(10, 10, "TOURS DE HANOI - RESOLUTION AUTOMATIQUE", 7)
        pyxel.text(10, 22, "Coups : " + str(self.compteur_coups), 7)
        matrice = tours_vers_matrice(self.tours, self.n)

        for i in range(3):
            centre = self.centres[i]
            pyxel.rect(centre - 2, 55, 4, self.base - 55, 7)
            pyxel.rect(centre - 50, self.base, 100, 4, 7)
            pyxel.text(centre - 2, 195, "ABC"[i], 7)

            for j in range(self.n):
                disque = matrice[i][j]
                if disque != 0:
                    largeur = 15 + disque * 13
                    x = centre - largeur // 2
                    y = self.base - (j + 1) * 18
                    couleur = 7 + disque
                    pyxel.rect(x, y, largeur, 15, couleur)
                    pyxel.text(centre - 2, y + 4, str(disque), 0)

        if self.termine:
            pyxel.text(10, 220, "TERMINE !", 11)
        else:
            pyxel.text(10, 220, "RESOLUTION EN COURS...", 7)


if __name__ == "__main__":
    JeuHanoi()
