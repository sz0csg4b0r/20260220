dobasok = [3, 1, 1, 2, 1, 5, 5, 4, 4, 4, 1 ,2 ,3 ,6 ,4 ,6 ,1 ,4]

aktualis_mezo = 0
lepes_db = 0
letralepes_db = 0

print('2. feladat')
for dobas in dobasok:
    lepes_db += 1
    aktualis_mezo += dobas
    if aktualis_mezo % 10 == 0:
        aktualis_mezo -= 3
        letralepes_db += 1  #3. feladat
        #aktualis_mezo = aktualis_mezo -3
        print(aktualis_mezo, end=" ")
    else:
        print(aktualis_mezo, end=" ")
print(" ")

print('3. feladat')
print(f'A játék során {letralepes_db} alkalommal lépett létrára.')

print('4. feladat')
print('A játékot befejezte' if aktualis_mezo>=45 else 'A játékot abbahagyta')

# if aktualis_mezo >= 45:
#     print('A játékot befejezte')
# else: 
#     print('A játékot abbahagyta')
