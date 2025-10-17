satz = input("Gib einen Satz ein!")
spartaliste = []
 
 
zahl = len(satz)
viertel = zahl // 4
 
teil1 = satz[:viertel]
teil2 = satz[viertel:2*viertel]
teil3 = satz[2*viertel:3*viertel]
teil4 = satz[3*viertel:]
 
 
liste1 = list(teil1)
liste2 = list(teil2)
liste3 = list(teil3)
liste4 = list(teil4)
 
for a, b, c, d in zip(liste1, liste2, liste3, liste4):
    spartaliste.extend([a, b, c, d])
 
print("Spartaliste:", " ".join(spartaliste))



