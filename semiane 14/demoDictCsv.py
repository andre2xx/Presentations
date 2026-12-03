import csv


dict_notes = {
    "math": [80, 88 , 77],
    "francais": [50,55,61],
    "programmatiom": [95, 88, 87],
    "philo": [60, 70, 67]
}

with open("donnes.csv", "w", newline="") as f:
    dict_writer = csv.DictWriter(f, dict_notes.keys())
    dict_writer.writeheader() # écrire les titre des colonnes
    dict_writer.writerow(dict_notes)


list_bulletin = [
        {"math": 80, "francais": 50, "programmation": 95, "philo": 60},
        {"math": 90, "francais": 55, "programmation": 90, "philo": 61},
        {"math": 95, "francais": 60, "programmation": 80, "philo": 62}

]

with open("bulletin2.csv", "w", newline="") as f:
    dict_writer = csv.DictWriter(f, list_bulletin[0].keys())
    dict_writer.writeheader()
    dict_writer.writerows(list_bulletin)

while True:
    print("1. afficher les notes")
    print("2. emtrer les notes")
    choix = input()
    if choix == "1":
        with open("bulletin2.csv","r", newline="") as f:
            dict_reader = csv.DictReader(f)
            ls_bulletin2 = []
            for row in dict_reader:
                ls_bulletin2.append(row)
            for line in ls_bulletin2:
                print(line)
    if choix == "2":
        math = input("etrer la note en math")
        francais = input("entrer la note en francais")
        prog = input("entrer la note en prog ")
        philo = input("entrer la note en philo ")
        dict_etape = {
            "math": math,
            "francais": francais,
            "programmation": prog,
            "philo": philo,
        }
        with open("bulletin2.csv", "a", newline="") as f:
            dict_writer = csv.DictWriter(f, dict_etape.keys())
            dict_writer.writerows(dict_etape)