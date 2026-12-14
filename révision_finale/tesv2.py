def calculer_prix_billet(age: int, prix_base: float = 15.0) -> float:
    """Calcule le prix d'un billet selon la tranche d'âge."""
    if age < 0:
        raise ValueError("L'âge ne peut pas être négatif.")
    elif age <= 12:
        return prix_base * 0.5  # 50% de rabais
    elif age >= 65:
        return prix_base * 0.7  # 30% de rabais
    else:
        return prix_base        # Tarif plein

import pytest

from mon_module import calculer_prix_billet  # Importer la fonction du fichier source

# --- TEST 1 : Cas normaux (Tranches d'âge) ---
def test_calculer_prix_billet_enfant():
    # Enfant de 8 ans (15.0 * 0.5 = 7.50 $)
    assert calculer_prix_billet(8) == 7.50

def test_calculer_prix_billet_regulier():
    # Adulte de 25 ans (15.00 $)
    assert calculer_prix_billet(25) == 15.00

def test_calculer_prix_billet_aine():
    # Aîné de 70 ans (15.0 * 0.7 = 10.50 $)
    assert calculer_prix_billet(70) == 10.50

# --- TEST 2 : Cas limites (Valeurs aux frontières) ---
def test_calculer_prix_billet_cas_limites():
    # Limite supérieure enfant (12 ans) -> doit payer 7.50 $
    assert calculer_prix_billet(12) == 7.50

    # Limite inférieure adulte (13 ans) -> tarif régulier 15.00 $
    assert calculer_prix_billet(13) == 15.00

    # Limite inférieure aîné (65 ans) -> tarif aîné 10.50 $
    assert calculer_prix_billet(65) == 10.50

# --- TEST 3 : Test de gestion d'exception (Valeur invalide) ---
def test_calculer_prix_billet_age_negatif():
    # Vérifie que la fonction lève bien une exception ValueError si l'âge est < 0
    with pytest.raises(ValueError):
        calculer_prix_billet(-5)