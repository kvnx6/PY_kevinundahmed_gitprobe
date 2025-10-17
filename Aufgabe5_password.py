myFile = open("Password.txt")
inhalt = myFile.read()

password = list(inhalt)
kurzschlussel = []
langschlussel = []

def ascicode():
    for buchstaben in password:
        asci = ord(buchstaben)
        rest = asci % 5
        kurzschlussel.append(rest)
        lang = asci - rest
        langschlussel.append(lang)
    return langschlussel, kurzschlussel

print(ascicode())


#b)
#jedes mal ersten index und erstsen index von listen addieren und dann diese ord zahl zu chr machen


entcoden = []

for kurz, laeng in zip(kurzschlussel, langschlussel):
    entcoden.append(chr(kurz + laeng))

print(" ".join(entcoden))

#zip erlaubt mehrere listen als  argumente zu benutzen
