satz = input("Satz zum verschlüsseln")
buchstaben = []
wort = []
 
def cesar_5():
    buchstaben = list(satz)
    for i in buchstaben:
        asciz = ord(i) + 5
        buchstabe = chr(asciz)
        wort.append(buchstabe)
    print(''.join(wort))

cesar_5()

satz2 = input("Satz zum entschlüsseln")
buchstaben2 = []
wort2 = []
 
def cesar2_5():
    buchstaben2 = list(satz2)
    for i in buchstaben2:
        asciz2 = ord(i) - 5
        buchstabe2 = chr(asciz2)
        wort2.append(buchstabe2)
    print(''.join(wort2))

cesar2_5()



    
    
    
    
