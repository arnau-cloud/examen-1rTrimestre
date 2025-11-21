#creem una tupla amb tots els dies de la setmana
diesSetmana = ("dilluns","dimarts","dimecres","dijous","divendres","dissabte","diumenge")
#creem la variable "dia", li afegim un valor especificat per l'usuari i ho pasem a minúscules
dia = input("Introduexi un dia de la setmana: ").lower()

#fem un bucle que comprova si el dia introduit per l'usuari es un dia que existeix
# en cas contrari tornem a demanar un dia
while True:
    if dia in diesSetmana:
        break
    else:  
        print("Incorrecte, el text no pertany a cap dia de la setmana")
    dia = input("Introduexi un dia de la setmana: ").lower()

#fem un match i mirem amb quin dia coincideix el introduit per l'usuari
# depenent de quin dia sigui, s'imprimira que està entre setmana o si es un cap de setmana
match dia:
    case "dilluns" | "dimarts" | "dimecres" | "dijous" | "divendres":
        print(f"El dia {dia} està entre setmana")
    case "dissabte" | "diumenge":
        print(f"El dia {dia} es un cap de setmana")