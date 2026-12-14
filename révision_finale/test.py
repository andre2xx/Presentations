import pytest
from le_script import calculer_prix_billet  # ou la fonction définie dans le fichier


def test_calculer_prix_billet():
    # 1. Enfant (50% de rabais -> 15 * 0.5 = 7.50)
    assert calculer_prix_billet(10) == 7.50

    # 2. Cas limite enfant (12 ans -> 7.50)
    assert calculer_prix_billet(12) == 7.50

    # 3. Adulte (Plein tarif -> 15.00)
    assert calculer_prix_billet(25) == 15.00

    # 4. Aîné (30% de rabais -> 15 * 0.7 = 10.50)
    assert calculer_prix_billet(70) == 10.50

    # 5. Test d'erreur pour âge négatif
    with pytest.raises(ValueError):
        calculer_prix_billet(-2)