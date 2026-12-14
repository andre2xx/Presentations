import hashlib


def hacher_message(message: str) -> str:
    """Reçoit une chaîne de caractères et retourne son empreinte SHA256 en hexadécimal."""
    # 1. Encodage du texte en octets
    bytes_message = message.encode('utf-8')

    # 2. Création de l'objet de hachage SHA256
    hash_objet = hashlib.sha256(bytes_message)

    # 3. Extraction de l'empreinte hexadécimale (64 caractères)
    empreinte = hash_objet.hexdigest()

    return empreinte


# --- Exemple d'utilisation ---
texte_original = "Message secret pour les extra-terrestres"
texte_hache = hacher_message(texte_original)

print("Texte d'origine :", texte_original)
print("Hash SHA256     :", texte_hache)
# Output: a64c... (chaîne de 64 caractères)
