def calculer_moyenne(notes: list[float]) -> float:
    """Calcule la moyenne d'une liste de notes.

    Args:
        notes (list[float]): Liste contenant les notes des étudiants.

    Returns:
        float: La moyenne calculée.

    Raises:
        ValueError: Si la liste de notes est vide.
    """
    if len(notes) == 0:
        raise ValueError("La liste de notes ne peut pas être vide.")
    return sum(notes) / len(notes)