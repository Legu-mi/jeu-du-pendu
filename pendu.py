import random
import os

ETAPES_PENDU = [
    """
       +---+
       |   |
           |
           |
           |
           |
     =========
    """,
    """
       +---+
       |   |
       O   |
           |
           |
           |
     =========
    """,
    """
       +---+
       |   |
       O   |
       |   |
           |
           |
     =========
    """,
    """
       +---+
       |   |
       O   |
      /|   |
           |
           |
     =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
           |
           |
     =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
      /    |
           |
     =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
      / \\  |
           |
     =========
    """
]

def charger_mots():
    chemin = os.path.join(os.path.dirname(__file__), "mots.txt")
    try:
        with open(chemin, "r", encoding="utf-8") as fichier:
            mots = [ligne.strip().lower() for ligne in fichier if ligne.strip()]
            return mots
    except FileNotFoundError:
        return ["ordinateur", "python", "algorithme", "developpement", "etudiant"]

def jouer():
    mots = charger_mots()
    mot_a_deviner = random.choice(mots)
    lettres_devinees = set()
    lettres_ratees = set()
    tentatives_max = 6
    erreurs = 0

    print("=== BIENVENUE AU JEU DU PENDU ===")

    while erreurs < tentatives_max:
        print(ETAPES_PENDU[erreurs])
        
        affichage_mot = []
        for lettre in mot_a_deviner:
            if lettre in lettres_devinees:
                affichage_mot.append(lettre.upper())
            else:
                affichage_mot.append("_")
        
        print("Mot à deviner : " + " ".join(affichage_mot))
        print(f"Lettres ratées : {', '.join(sorted(lettres_ratees))}")
        print(f"Tentatives restantes : {tentatives_max - erreurs}")
        
        if "_" not in affichage_mot:
            print(f"\nFélicitations ! Vous avez trouvé le mot : {mot_a_deviner.upper()}")
            break
            
        proposition = input("Proposez une lettre : ").strip().lower()
        
        if len(proposition) != 1 or not proposition.isalpha():
            print("Veuillez entrer une seule lettre valide.")
            continue
            
        if proposition in lettres_devinees or proposition in lettres_ratees:
            print("Vous avez déjà proposé cette lettre.")
            continue
            
        if proposition in mot_a_deviner:
            lettres_devinees.add(proposition)
            print("Bien joué !")
        else:
            lettres_ratees.add(proposition)
            erreurs += 1
            print("Mauvaise lettre...")
            
    if erreurs == tentatives_max:
        print(ETAPES_PENDU[erreurs])
        print(f"Dommage ! Vous avez perdu. Le mot était : {mot_a_deviner.upper()}")

if __name__ == "__main__":
    jouer()
