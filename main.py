import random
import os

def normaliser(texte):
    """Enlève les accents et met en minuscules."""
    accents = {'é': 'e', 'è': 'e', 'ê': 'e', 'à': 'a', 'â': 'a', 'ù': 'u', 'û': 'u', 'î': 'i', 'ô': 'o'}
    texte = texte.lower().strip()
    for acc, sans in accents.items():
        texte = texte.replace(acc, sans)
    return texte


def charger_mots():
    """Charge le fichier"""
    fichier = "mots_pendu.txt"

# On vérifie si le fichier existe pour éviter un plantage

    if os.path.exists(fichier):
        with open(fichier, "r", encoding="utf-8") as f:
            # On lit chaque ligne, on la normalise et on ignore les lignes vides
            liste_de_mots = [normaliser(ligne) for ligne in f if ligne.strip()]
        return liste_de_mots
    else:
        print(f"⚠️ Fichier '{fichier}' introuvable dans le dossier. Utilisation d'une liste de secours.")
        return ["python", "Classe", "aerospatiale", "universite"]


def choisir_mot(liste_mots):
    """Sélectionne un mot au hasard."""
    return random.choice(liste_mots)


def jouer_pendu():
    """Fonction principale contenant la boucle de jeu."""
    mots = charger_mots()
    mot_secret = choisir_mot(mots)
    lettres_trouvees = []
    chances = 6

    print("--- DÉBUT DU JEU DU PENDU ---")

    while chances > 0:
        # 1. Afficher l'état actuel du mot
        affichage = ""
        for lettre in mot_secret:
            if lettre in lettres_trouvees:
                affichage += lettre + " "
            else:
                affichage += "_ "
        print(f"Mot : {affichage}")
        print(f"Chances restantes : {chances}")

        # BONUS : Indice à la dernière chance
        if chances == 1:
            indices_possibles = [let for let in "abcdefghijklmnopqrstuvwxyz" if
                                 let not in mot_secret and let not in lettres_trouvees]
            if indices_possibles:
                print(f"💡 Indice : La lettre '{random.choice(indices_possibles).upper()}' n'est pas dans le mot.")

        # 2. Demander une lettre
        essai = normaliser(input("Entrez une lettre : "))
        if len(essai) != 1 :
            print("Entrez une seule lettre valide.")
            continue

        if essai in lettres_trouvees:
            print("Vous avez déjà essayé cette lettre.")
            continue

        lettres_trouvees.append(essai)

        # 3. Vérifier si la lettre est dans le mot
        if essai in mot_secret:
            print("Oui ! La lettre est dans le mot.")
        else:
            print(" Non, la lettre n'est pas dans le mot.")
            chances -= 1

        # 4. Vérifier si gagné
        gagne = True
        for let in mot_secret:
            if let not in lettres_trouvees:
                gagne = False

        if gagne:
            print(f" GAGNÉ ! Le mot était bien : {mot_secret.upper()}")
            return

    # Si on sort de la boucle (chances == 0)
    print(f" PERDU... Le mot était : {mot_secret.upper()}")


# Boucle pour recommencer ou quitter
if __name__ == "__main__":
    while True:
        jouer_pendu()
        rejouer = input(" Voulez-vous rejouer ? (oui/non) : ").lower().strip()
        if rejouer != 'oui':
            print("Merci d'avoir joué ! À bientôt.")
            break