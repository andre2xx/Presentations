def chiffrer_cesar(texte: str, decalage: int) -> str:
    """Chiffre un texte en décalant chaque lettre alphabétique."""
    resultat = ""
    for caractere in texte:
        if caractere.isalpha():
            # Détermine la base (ASCII) selon majuscule ou minuscule
            base = ord('A') if caractere.isupper() else ord('a')
            # Calcul du décalage avec modulo 26
            nouveau_code = (ord(caractere) - base + decalage) % 26 + base
            resultat += chr(nouveau_code)
        else:
            resultat += caractere  # Les espaces et ponctuations restent inchangés
    return resultat

def dechiffrer_cesar(texte_chiffre: str, decalage: int) -> str:
    """Déchiffre un texte en inversant le décalage."""
    return chiffrer_cesar(texte_chiffre, -decalage)

# --- Test ---
message = "Bonjour tout le monde"
secret = chiffrer_cesar(message, 3)
print("Chiffré   :", secret)   # Ex: "Erqmrxu wrxw oh prqgh"
print("Déchiffré :", dechiffrer_cesar(secret, 3))  # "Bonjour tout le monde"





from cryptography.fernet import Fernet

# 1. Génération d'une clé secrète (doit être gardée confidentielle)
cle = Fernet.generate_key()
f = Fernet(cle)

# 2. Chiffrement (le message doit être converti en octets avec .encode())
message_original = "Coordonnées spatiales secrètes"
message_chiffre = f.encrypt(message_original.encode('utf-8'))

print("Texte chiffré (incompréhensible) :", message_chiffre)

# 3. Déchiffrement (avec la même clé)
message_dechiffre = f.decrypt(message_chiffre).decode('utf-8')
print("Texte déchiffré                  :", message_dechiffre)