import random
def demander_nombre(nb_min: int, nb_max: int)-> int:
    nb_int = 0
    while nb_int == 0:
        nb_str = input(f"Quel est le nombre magique (entre {nb_min} et {nb_max}) ? ")
        try:
            nb_int = int(nb_str)
        except ValueError:
            print("ERREUR :  Vous devez saisir une entier pour le nombre magique. Réessayez")
        else:
            if nb_int<nb_min or nb_int>nb_max:
                print(f"ERREUR: Le nombre doit être entre {nb_min} et {nb_max}. ")
                nb_int = 0

    return nb_int


NOMBRE_MIN = 1
NOMBRE_MAX = 10
NOMBRE_MAGIQUE = random.randint(NOMBRE_MIN, NOMBRE_MAX)
NOMBRE_DE_VIES = 5
nombre = 0
vies  = NOMBRE_DE_VIES

while not nombre == NOMBRE_MAGIQUE and vies > 0:
    print(f"Il vous reste {vies} vies")
    nombre = demander_nombre(NOMBRE_MIN, NOMBRE_MAX)

    if nombre < NOMBRE_MAGIQUE :
        print("Le nombre est plus petit")
        vies -=1
    elif nombre > NOMBRE_MAGIQUE:
        print("Le nombre est plus grand")
        vies -= 1
    else :
        print("Bravo, vous avez gangé !!!")

    if vies == 0 :
        print(f"GAME OVER le nombre magique était {NOMBRE_MAGIQUE}")
