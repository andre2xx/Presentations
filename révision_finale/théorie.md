 Les méthodes pour les Listes (list)
 
    liste.append(element) : Ajoute element à la toute fin de la liste.
    fruits = ["pomme", "banane"]
    fruits.append("orange")  # ["pomme", "banane", "orange"]

    
    liste.remove(element) : Cherche et supprime la première occurrence de la valeur 
    fruits.remove("banane")  # Enlève "banane"

    
    liste.pop(index) : Supprime et retourne l'élément à l'indice indiqué. Si on ne met pas d'indice liste.pop(), il retire le dernier élément.
    dernier = fruits.pop()    # Enlève et stocke "orange"
    premier = fruits.pop(0)   # Enlève et stocke le tout premier élément





    
2. Les méthodes pour les Dictionnaires (dict)


    Pour lire et modifier :
    
    dico.get(cle, valeur_par_defaut) : Récupère la valeur associée à la clé sans faire planter le programme si la clé n'existe pas.
        etudiant = {"nom": "Alice", "note": 85}
        age = etudiant.get("age", 0)  # Retourne 0 au lieu de faire une erreur KeyError
    
    
    Pour supprimer :
        dico.pop(cle) : Supprime la clé et retourne sa valeur.
            note = etudiant.pop("note")  # Supprime "note" et retourne 85
        del dico[cle] : Supprime la paire clé/valeur.
        dico.clear() : Vide le dictionnaire ({}).
    Pour parcourir :
        dico.keys() : Renvoie la liste de toutes les clés.
        dico.values() : Renvoie la liste de toutes les valeurs.
        dico.items() : Renvoie les paires (clé, valeur) pour les boucles for.
            

        for cle, valeur in etudiant.items():
            print(cle, ":", valeur)



3. Les méthodes pour les Chaînes de caractères (str)

Très utiles pour nettoyer les saisies utilisateur (input()) ou manipuler du texte :

    texte.strip() : Enlève les espaces inutiles et les sauts de ligne au début et à la fin.
    texte.lower() / texte.upper() : Maintient en minuscules ou majuscules.
    texte.split(separateur) : Découpe une chaîne en liste de mots.