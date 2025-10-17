text = input("Satz bitte")
rows = int(input("welche sparta Version willst du?"))
 
zeilen = [""] * rows
 
for i, buchstabe in enumerate(text):
    zeilen[i % rows] += buchstabe
 
print(zeilen)
