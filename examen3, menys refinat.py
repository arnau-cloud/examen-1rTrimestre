#creem la variable contrasenya, la tupla contingut per poder comprovar després i la varible error
contrasenya = str(); contingut = ("a", "b", "c", "d"); error = int()

while True:
    #assignem valor 0 a error 
    # i demanem una contrasenya al usuari
    error = 0
    contrasenya = input("Introdueixi una contrasenya de 8 caràcters que contingui només a,b,c o d: ")

    #fem un for que comprova si a,b,c o d estan a dins la contrasenya
    # i si te més de 8 caràcters
    for i in contrasenya:
        if not(i in contingut) or len(contrasenya) < 8:
            #si es el cas preguntem:

            #si te menys de 8 caràcters i no conté només a,b,c o d
            if not(i in contingut) and len(contrasenya) < 8:
                error = 1

            #si no conté a,b,c o d
            #per que no es reescrigui el error, comprovem si ja ha estat canviat
            elif not(i in contingut) and error == 0:
                error = 2

            #si te menys de 8 caràcters
            elif len(contrasenya) < 8 and error == 0:
                error = 3

    #depenent de la mena de error, imprimirà un text o un altre
    if error == 1:
        print("Incorrecte la contrassenya ha de contenir 8 caràcters i únicament a,b,c i d")
    elif error == 2:
        print("Incorrecte, la contrasenya no conté únicament a,b,c i d (minúscules)")
    elif error == 3:
        print("Incorrecte, la contrasenya ha de contenir mes de 8 caràcters")

    #si es correcte, surt del bucle
    else:
        break

#Imprimeix que és correcte i la contrasenya en si
print(f"Correcte, la seva contrasenya és: {contrasenya}")