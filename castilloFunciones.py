def construir_torre(ancho, alto, alto_total):
    rectangulo = {"ancho": ancho, "altura": alto}
    triangulo = {"base": ancho, "altura": ancho // 2}

    filas = []

    altura_torre = triangulo["altura"] + rectangulo["altura"]
    for i in range(alto_total - altura_torre):
        filas.append(" " * ancho)

    for i in range(triangulo["altura"]):
        espacios = " " * (triangulo["altura"] - 1 - i) # imprime por arriba -> - 1 - i, en la primera linea va a imprimir ancho = 4, espacios = 3
        huecos = " " * (2 * i)
        filas.append(espacios + "/" + huecos + "\\" + espacios) # "\\"" solo imprime una "\""

    for i in range(rectangulo["altura"]):
        filas.append("|" + " " * (rectangulo["ancho"] - 2) + "|")

    return filas


alto_total = 12 // 2 + 8

torre_izquierda = construir_torre(8, 5, alto_total)
torre_centro = construir_torre(12, 8, alto_total)
torre_derecha = construir_torre(8, 5, alto_total)

for i in range(alto_total):
    print(torre_izquierda[i] + torre_centro[i] + torre_derecha[i])