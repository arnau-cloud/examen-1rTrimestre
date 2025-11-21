#creem mitjana i la llista de nombres nombresLlista
mitjana = int(); nombresLlista = list()

#creem nombre i li assignem un valor introduit per l'usuari
nombre = int(input("Introdueixi un nombre enter positiu: "))

#fem un bucle que funcioni mentre nombre no sigui ni 0 ni negatiu
while nombre > 0:
    #afegim el valor introduit per l'usuari a la llista
    nombresLlista.append(nombre)

    #preguntem un altre valor al usuari,
    # si es negatiu, trencarà el bucle, sinó seguirà
    nombre = int(input("Introdueixi un nombre enter positiu: "))

#posem un try per si el nombre es negatiu i no es pot fer la mitjana
try:
    #fem la mitjana aritmetica sumant tots el nombres de nombresLlista
    # i dividint-ho per cuants n'hi ha a dins
    mitjana = sum(nombresLlista) / len(nombresLlista)
except:
    print("Error, la mitjana no es pot fer (deu ser negativa)")

#imprimim la mitjana
print(f"La seva mitjana és: {mitjana}")
