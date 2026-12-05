"""Fonctions des parties A, B et C : implémentation avec des listes.

Les disques sont manipulés uniquement avec les opérations de pile.
"""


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
    if est_vide(pile):
        raise IndexError('pile vide')
    return pile.pop()


class Pile:
    '''Deuxième implémentation conservée pour comparaison avec la partie A.'''

    def __init__(self):
        self.liste = []

    def est_vide(self):
        return self.liste == []

    def empiler(self, element):
        self.liste.append(element)

    def depiler(self):
        if self.est_vide():
            raise IndexError('pile vide')
        return self.liste.pop()

    def __repr__(self):
        return repr(self.liste)


def sommet(pile):
    '''Renvoie le sommet sans modifier la pile (version avec des listes).'''
    if est_vide(pile):
        raise IndexError('pile vide')
    valeur = depiler(pile)
    empiler(pile, valeur)
    return valeur


def sommet_2(pile):
    '''Même opération pour la classe Pile, en corrigeant l'appel à depiler().'''
    if pile.est_vide():
        raise IndexError('pile vide')
    valeur = pile.depiler()
    pile.empiler(valeur)
    return valeur


def mettre_disques(pile, n):
    '''Met des disques de taille n à 1 sur la pile.'''
    for i in range(n, 0, -1):
        empiler(pile, i)


def creation_tours(n):
    '''Renvoie trois piles, dont la première contient les n disques.'''
    if not isinstance(n, int) or n < 0:
        raise ValueError('n doit être un entier positif ou nul')
    p1 = creer_pile()
    p2 = creer_pile()
    p3 = creer_pile()
    mettre_disques(p1, n)
    return [p1, p2, p3]


def deplacer(tours, origine, cible):
    '''Déplace un disque si le mouvement est légal, et renvoie un booléen.'''
    if origine not in (0, 1, 2) or cible not in (0, 1, 2):
        raise IndexError('indice de tour invalide')
    if origine == cible or est_vide(tours[origine]):
        return False
    if est_vide(tours[cible]) or sommet(tours[origine]) < sommet(tours[cible]):
        empiler(tours[cible], depiler(tours[origine]))
        return True
    return False


def resoudre(tours, n, origine, cible, interm):
    '''Résolution récursive de la partie B, sans affichage.'''
    if n < 0:
        raise ValueError('n doit être positif ou nul')
    if n == 0:
        return
    resoudre(tours, n - 1, origine, interm, cible)
    deplacer(tours, origine, cible)
    resoudre(tours, n - 1, interm, cible, origine)


def nb_etapes(n):
    '''Renvoie récursivement le minimum de coups depuis la position initiale.'''
    if not isinstance(n, int) or n < 0:
        raise ValueError('n doit être un entier positif ou nul')
    if n == 0:
        return 0
    return 2 * nb_etapes(n - 1) + 1


def pile_vers_tableau(pile, n):
    '''Renvoie n valeurs, du bas vers le haut, sans modifier la pile.'''
    if not isinstance(n, int) or n < 0:
        raise ValueError('n doit être un entier positif ou nul')
    temporaire = creer_pile()
    while not est_vide(pile):
        empiler(temporaire, depiler(pile))
    tableau = [0] * n
    i = 0
    while not est_vide(temporaire):
        valeur = depiler(temporaire)
        empiler(pile, valeur)
        if i < n:
            tableau[i] = valeur
        i += 1
    if i > n:
        raise ValueError('le tableau est trop petit pour cette pile')
    return tableau


def tours_vers_matrice(tours, n):
    '''Convertit les trois piles sans les modifier.'''
    return [pile_vers_tableau(pile, n) for pile in tours]


def affichage_matrice(matrice, n):
    '''Affichage simple de la partie C.'''
    for j in range(n - 1, -1, -1):
        ligne = ''
        for i in range(3):
            valeur = matrice[i][j]
            ligne += ' ' + ('|' if valeur == 0 else str(valeur))
        print(ligne)


def affichage_tours(tours, n):
    affichage_matrice(tours_vers_matrice(tours, n), n)
    print('=======')


def resoudre_affichage(tours, n_disques, n, origine, cible, interm):
    '''Version de la partie C : affiche uniquement après chaque déplacement.'''
    if n == 0:
        return
    resoudre_affichage(tours, n_disques, n - 1, origine, interm, cible)
    deplacer(tours, origine, cible)
    affichage_tours(tours, n_disques)
    resoudre_affichage(tours, n_disques, n - 1, interm, cible, origine)


def affichage_complexe(matrice, n):
    '''Représente le disque k par 2k + 1 symboles =.'''
    for j in range(n - 1, -1, -1):
        ligne = []
        for i in range(3):
            k = matrice[i][j]
            dessin = '|' if k == 0 else '=' * (2 * k + 1)
            ligne.append(dessin.center(2 * n + 1))
        print(' '.join(ligne))


def preparer_solution(tours, n, cible=2):
    '''Prépare les coups vers la cible depuis toute position légale.

    Contrairement à resoudre(), cette fonction ne modifie pas les tours.
    Elle permet de poursuivre après des déplacements manuels.
    '''
    positions = [0] * (n + 1)
    matrice = tours_vers_matrice(tours, n)
    for i in range(3):
        for disque in matrice[i]:
            if disque != 0:
                positions[disque] = i
    coups = []

    def planifier(k, destination):
        if k == 0:
            return
        origine = positions[k]
        if origine == destination:
            planifier(k - 1, destination)
        else:
            intermediaire = 3 - origine - destination
            planifier(k - 1, intermediaire)
            coups.append((origine, destination))
            positions[k] = destination
            planifier(k - 1, destination)

    planifier(n, cible)
    return coups
