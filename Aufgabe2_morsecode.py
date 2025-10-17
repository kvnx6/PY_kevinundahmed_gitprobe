satz = input("Gib mir ein satz in: ")
morsecode = {
    'a': '.-',    'b': '-...',  'c': '-.-.',  'd': '-..',
    'e': '.',     'f': '..-.',  'g': '--.',   'h': '....',
    'i': '..',    'j': '.---',  'k': '-.-',   'l': '.-..',
    'm': '--',    'n': '-.',    'o': '---',   'p': '.--.',
    'q': '--.-',  'r': '.-.',   's': '...',   't': '-',
    'u': '..-',   'v': '...-',  'w': '.--',   'x': '-..-',
    'y': '-.--',  'z': '--..', ' ':'|'
}
abschlusssatz = []

for buchstabe in satz:
    wert = morsecode[buchstabe]
    abschlusssatz.append(wert)
print("".join(abschlusssatz))
        
    
        
    
