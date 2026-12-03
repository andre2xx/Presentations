import csv

while True:

    print("1. afficher les notes ")
    print("2. Entrer des nouvelle notes")
    choix = input()

    if choix == "1":

        ls_note = []
        with open("donnes.csv", "r", newline="") as f:
            reader = csv.reader(f)
            for row in reader:
                ls_note.append(row)
        print(ls_note)


    elif choix == "2":

        ls_nouvelles = []
        for j in range(2):
            rangee = []
            for i in range(5):
                note = input("entre une nouvelle note: ")
                rangee.append(note)
            ls_nouvelles.append(rangee)
        with open("donnes.csv", "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerows(ls_nouvelles)