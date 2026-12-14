# Écriture dans un fichier
with open("donnees.txt", "w", encoding="utf-8") as f:
    f.write("Ligne 1\nLigne 2")

# Lecture d'un fichier
with open("donnees.txt", "r", encoding="utf-8") as f:
    contenu = f.read()  # Lit tout le fichier
* **Fichiers CSV (`import csv`)** :
  ```python
  import csv

  # Lecture
  with open("donnees.csv", "r", encoding="utf-8") as f:
      lecteur = csv.reader(f)
      for ligne in lecteur:
          print(ligne)  # Retourne une liste pour chaque ligne