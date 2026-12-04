"""Programme interactif d'implementation d'un graphe non oriente."""

from collections import deque
import os
import sys


class Graphe:
    """Graphe non oriente represente par une liste d'adjacence."""

    def __init__(self):
        self.adjacence = {}

    def ajouter_sommet(self, sommet):
        """Ajoute un sommet; retourne False s'il existe deja."""
        if sommet in self.adjacence:
            return False
        self.adjacence[sommet] = set()
        return True

    def ajouter_arete(self, sommet1, sommet2):
        """Ajoute une arete non orientee, en refusant boucles et doublons."""
        if sommet1 not in self.adjacence or sommet2 not in self.adjacence:
            raise ValueError("Les deux sommets doivent exister.")
        if sommet1 == sommet2:
            raise ValueError("Une arete ne peut pas relier un sommet a lui-meme.")
        if sommet2 in self.adjacence[sommet1]:
            return False

        self.adjacence[sommet1].add(sommet2)
        self.adjacence[sommet2].add(sommet1)
        return True

    def afficher(self):
        """Affiche chaque sommet suivi de ses voisins."""
        if not self.adjacence:
            print("Le graphe ne contient aucun sommet.")
            return
        for sommet, voisins in self.adjacence.items():
            print(f"{sommet} : {', '.join(sorted(voisins))}")

    def ordre(self):
        """Retourne le nombre de sommets."""
        return len(self.adjacence)

    def taille(self):
        """Retourne le nombre d'aretes, comptees une seule fois."""
        return sum(len(voisins) for voisins in self.adjacence.values()) // 2

    def degre(self, sommet):
        """Retourne le nombre de voisins d'un sommet existant."""
        self._verifier_sommet(sommet)
        return len(self.adjacence[sommet])

    def voisins(self, sommet):
        """Retourne les voisins tries d'un sommet existant."""
        self._verifier_sommet(sommet)
        return sorted(self.adjacence[sommet])

    def chercher_chemin(self, depart, arrivee):
        """Retourne un plus court chemin par BFS, ou None s'il n'existe pas."""
        self._verifier_sommet(depart)
        self._verifier_sommet(arrivee)

        file = deque([depart])
        precedent = {depart: None}

        while file:
            courant = file.popleft()
            if courant == arrivee:
                chemin = []
                while courant is not None:
                    chemin.append(courant)
                    courant = precedent[courant]
                return list(reversed(chemin))

            for voisin in sorted(self.adjacence[courant]):
                if voisin not in precedent:
                    precedent[voisin] = courant
                    file.append(voisin)
        return None

    def est_connexe(self):
        """Retourne True si tous les sommets sont accessibles entre eux."""
        if not self.adjacence:
            return False

        depart = next(iter(self.adjacence))
        visites = {depart}
        file = deque([depart])
        while file:
            courant = file.popleft()
            for voisin in self.adjacence[courant]:
                if voisin not in visites:
                    visites.add(voisin)
                    file.append(voisin)
        return len(visites) == self.ordre()

    def _verifier_sommet(self, sommet):
        if sommet not in self.adjacence:
            raise ValueError(f"Le sommet « {sommet} » n'existe pas.")


def demander_sommet(graphe, message):
    """Demande un sommet existant; une entree vide annule l'operation."""
    while True:
        sommet = input(message).strip()
        if not sommet:
            print("Saisie annulee.")
            return None
        if sommet in graphe.adjacence:
            return sommet
        print(f"Le sommet « {sommet} » n'existe pas. Reessayez (ou Entree pour annuler).")


def colorer(texte, couleur):
    """Ajoute une couleur ANSI lorsque la sortie est un terminal."""
    couleurs = {
        "titre": "\033[96m",
        "succes": "\033[92m",
        "erreur": "\033[91m",
        "info": "\033[93m",
    }
    if not sys.stdout.isatty():
        return texte
    return f"{couleurs[couleur]}{texte}\033[0m"


def afficher_message(texte, type_message="info"):
    """Affiche un message avec un indicateur et une couleur."""
    indicateurs = {
        "succes": "[OK]",
        "erreur": "[ERREUR]",
        "info": "[INFO]",
    }
    print(colorer(f"{indicateurs[type_message]} {texte}", type_message))


def nettoyer_ecran():
    """Nettoie l'ecran dans un terminal interactif."""
    if sys.stdout.isatty():
        os.system("cls" if os.name == "nt" else "clear")


def mettre_en_pause():
    input("\nAppuyez sur Entree pour revenir au menu...")


def afficher_menu():
    titre = "GRAPHE NON ORIENTE"
    print(colorer("=" * 42, "titre"))
    print(colorer(f"{titre:^42}", "titre"))
    print(colorer("=" * 42, "titre"))
    print("  1. Ajouter un sommet")
    print("  2. Ajouter une arete")
    print("  3. Afficher le graphe")
    print("  4. Afficher l'ordre du graphe")
    print("  5. Afficher la taille du graphe")
    print("  6. Calculer le degre d'un sommet")
    print("  7. Afficher les sommets adjacents")
    print("  8. Rechercher un chemin")
    print("  9. Verifier la connexite")
    print("  0. Quitter")
    print(colorer("-" * 42, "titre"))


def main():
    graphe = Graphe()
    nettoyer_ecran()
    print(colorer("=" * 42, "titre"))
    print(colorer("Bienvenue dans le programme de graphes !", "titre"))
    print(colorer("=" * 42, "titre"))
    mettre_en_pause()

    while True:
        nettoyer_ecran()
        afficher_menu()
        choix = input("\nVotre choix : ").strip()

        if choix == "1":
            sommet = input("Nom du nouveau sommet : ").strip()
            if not sommet:
                afficher_message("Le nom du sommet ne peut pas etre vide.", "erreur")
            elif graphe.ajouter_sommet(sommet):
                afficher_message(f"Sommet « {sommet} » ajoute.", "succes")
            else:
                afficher_message(f"Le sommet « {sommet} » existe deja.", "erreur")

        elif choix == "2":
            sommet1 = demander_sommet(graphe, "Premier sommet (Entree pour annuler) : ")
            if sommet1 is not None:
                sommet2 = demander_sommet(
                    graphe, "Deuxieme sommet (Entree pour annuler) : "
                )
                if sommet2 is not None:
                    try:
                        if graphe.ajouter_arete(sommet1, sommet2):
                            afficher_message(
                                f"Arete {sommet1} -- {sommet2} ajoutee.", "succes"
                            )
                        else:
                            afficher_message("Cette arete existe deja.", "erreur")
                    except ValueError as erreur:
                        afficher_message(str(erreur), "erreur")

        elif choix == "3":
            graphe.afficher()
            afficher_message("Affichage du graphe termine.", "info")
        elif choix == "4":
            afficher_message(f"Ordre du graphe : {graphe.ordre()}", "info")
        elif choix == "5":
            afficher_message(f"Taille du graphe : {graphe.taille()}", "info")
        elif choix == "6":
            sommet = demander_sommet(graphe, "Sommet (Entree pour annuler) : ")
            if sommet is not None:
                afficher_message(
                    f"Degre de {sommet} : {graphe.degre(sommet)}", "info"
                )
        elif choix == "7":
            sommet = demander_sommet(graphe, "Sommet (Entree pour annuler) : ")
            if sommet is not None:
                voisins = graphe.voisins(sommet)
                if voisins:
                    afficher_message(
                        f"Sommets adjacents a {sommet} : {', '.join(voisins)}", "info"
                    )
                else:
                    afficher_message(f"Le sommet {sommet} n'a aucun voisin.", "info")
        elif choix == "8":
            depart = demander_sommet(graphe, "Sommet de depart (Entree pour annuler) : ")
            if depart is not None:
                arrivee = demander_sommet(
                    graphe, "Sommet d'arrivee (Entree pour annuler) : "
                )
                if arrivee is not None:
                    chemin = graphe.chercher_chemin(depart, arrivee)
                    if chemin is None:
                        afficher_message(
                            f"Aucun chemin entre {depart} et {arrivee}.", "info"
                        )
                    else:
                        afficher_message(
                            "Chemin le plus court : " + " -> ".join(chemin), "succes"
                        )
        elif choix == "9":
            if graphe.est_connexe():
                afficher_message("Le graphe est connexe.", "succes")
            else:
                afficher_message("Le graphe n'est pas connexe.", "info")
        elif choix == "0":
            nettoyer_ecran()
            print(colorer("=" * 42, "titre"))
            afficher_message("Merci d'avoir utilise ce programme. Au revoir !", "succes")
            print(colorer("=" * 42, "titre"))
            break
        else:
            afficher_message("Choix invalide : entrez un nombre de 0 a 9.", "erreur")

        mettre_en_pause()


if __name__ == "__main__":
    try:
        main()
    except EOFError:
        print("\nFin de la saisie. Au revoir !")