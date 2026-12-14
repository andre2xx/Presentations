ALGORITHME FiltrerVillesChaudes
    villes_chaudes = LISTE VIDE
    temp_max = -999

    POUR CHAQUE station DANS stations FAIRE
        nom_ville = station[0]
        temp = station[1]

        SI temp > 15 ALORS
            Ajouter nom_ville à villes_chaudes
            
            SI temp > temp_max ALORS
                temp_max = temp
            FIN SI
        FIN SI
    FIN POUR

    AFFICHER "Villes chaudes :", villes_chaudes
    AFFICHER "Température la plus élevée :", temp_max
FIN ALGORITHME