satz = input("gib mir ein Wort: ")
buchstaben = list(satz)
liste = []

for buchstabe in satz:
    ordnungszahl = ord(buchstabe)
    liste.append(ordnungszahl)
        
    

print(liste)
