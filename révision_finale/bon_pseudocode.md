1. Identifier les Entrées et les Sorties
Avant d'écrire la moindre ligne, posez-vous deux questions :
Qu'est-ce qu'on me donne en entrée ? (une liste 1D, un tableau 2D, des variables, un dictionnaire ?)
Qu'est-ce qu'on attend en sortie ? (afficher un résultat avec AFFICHER, ou renvoyer une valeur avec RETOURNER ?)



2. Initialiser les variables au début
Déclarez les variables dont vous aurez besoin avant d'entrer dans les boucles :
Une liste vide pour accumuler des éléments : ma_liste = LISTE VIDE
Un compteur ou un sous-total : total = 0
Une variable de recherche de maximum/minimum : max_val = -999 ou min_val = 9999



3. Choisir et écrire la structure de boucle
Déterminez comment parcourir vos données :
Si vous connaissez le nombre d'éléments ou si vous parcourez une liste :
POUR CHAQUE element DANS ma_liste FAIRE
Si vous devez répéter tant qu'une condition est vraie (ex: validation de saisie) :
TANT QUE condition FAIRE



4. Extraire les données et appliquer la condition (SI)
À l'intérieur de la boucle :
Si c'est une liste 2D (ex: [nom, valeur]), extrayez les composants pour rendre le code lisible :
nom = element[0]
valeur = element[1]
Appliquez les tests logiques avec SI condition ALORS ... SINON ... FIN SI.



5. Effectuer l'action requise
Dans le bloc du SI :
Ajouter à une liste : Ajouter element à nouvelle_liste
Accumuler une somme : total = total + valeur
Mettre à jour un maximum : SI valeur > max_val ALORS max_val = valeur FIN SI




6. Afficher / Retourner le résultat et fermer les blocs
En dehors de la boucle (après le traitement) :
Affichez les résultats finalisés avec AFFICHER.
Assurez-vous de bien fermer chaque bloc ouvert :
FIN SI
FIN POUR / FIN TANT QUE
FIN ALGORITME / FIN FONCTION

ALGORITHME NomDuProbleme
    // 1. Initialisation
    liste_resultat = LISTE VIDE
    somme = 0

    // 2. Parcours
    POUR CHAQUE element DANS liste_depart FAIRE
        valeur = element[1]
        
        // 3. Condition & Action
        SI valeur > 10 ALORS
            Ajouter element à liste_resultat
            somme = somme + valeur
        FIN SI
    FIN POUR

    // 4. Sortie
    AFFICHER "Résultats :", liste_resultat
    AFFICHER "Somme totale :", somme
FIN ALGORITHME