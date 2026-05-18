##  Logique et Pseudo-code du Programme jeu pondu 

Pour valider l'architecture modulaire du script (composé uniquement de fonctions), voici l'algorithme général qui régit le jeu :

```text
FONCTION normaliser(texte):
    Convertir le texte en minuscules
    Remplacer les caractères accentués (é, è, à...) par leurs équivalents simples (e, e, a...)
    RETOURNER le texte nettoyé

FONCTION charger_mots():
    SI un fichier personnalisé est fourni ET qu'il existe:
        Ouvrir ce fichier
    SINON:
        Ouvrir le fichier par défaut "mots_pendu.txt"
    
    Pour chaque ligne du fichier:
        Nettoyer la ligne avec la fonction normaliser()
        Ajouter le mot à la liste si la ligne n'est pas vide
    RETOURNER la liste de mots

FONCTION choisir_mot(liste_mots):
    RETOURNER un mot sélectionné au hasard dans liste_mots

FONCTION donner_indice(mot_secret, lettres_trouvees):
    Créer une liste des lettres de l'alphabet absentes du mot secret et non testées
    SI cette liste n'est pas vide:
        Choisir une lettre au hasard dans cette liste et l'afficher

FONCTION jouer_pendu():
    mots <- charger_mots()
    mot_secret <- choisir_mot(mots)
    lettres_trouvees <- liste vide
    chances <- 6

    TANT QUE chances > 0:
        Afficher le mot secret (lettres devinées visibles, les autres remplacées par "_")
        Afficher le nombre de chances restantes
        
        SI chances == 1:
            Appeler donner_indice(mot_secret, lettres_trouvees)
            
        Demander une lettre à l'utilisateur
        lettre_normalisee <- normaliser(lettre_saisie)
        
        SI la lettre n'est pas valide ou déjà testée:
            Recommencer la boucle sans pénalité
            
        Ajouter lettre_normalisee à lettres_trouvees
        
        SI lettre_normalisee est dans mot_secret:
            Afficher "Lettre trouvée !"
        SINON:
            Afficher "Mauvaise lettre !"
            chances <- chances - 1
            
        SI toutes les lettres du mot_secret sont dans lettres_trouvees:
            Afficher " GAGNÉ !"
            RETOURNER (Fin de la partie)

    Afficher " PERDU !" (Fin de la partie car chances = 0)

PROGRAMME PRINCIPAL:
    TANT QUE VRAI:
        Appeler jouer_pendu()
        Demander à l'utilisateur s'il veut "recommencer" ou "quitter"
        SI le choix n'est pas "oui":
            Quitter la boucle et fermer le programme