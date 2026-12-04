rutas = [('Madrid', 40.4169, -3.7034),
         ('Madrid', 40.4169, -3.7034),
         ('Barcelona', 41.38879, 2.15899),
         ('Sevilla', 37.38283, -5.97317),
         ('Toledo', 39.8581, 4.0226)]
print(f"Hay {len(rutas)} rutas")

print("")
nmadrid = 0
for ciudad in rutas:
    if ciudad[0] == 'Madrid':
        nmadrid += 1
print(f"Madrid aparece {nmadrid} veces")

print("")
for ciudad, latitud, longitud in rutas:
    print(f"{ciudad} -> ({latitud},{longitud})")

print("")
nombreciudad = input("Escribe la ciudad: ")
encontrada = False
for ciudad, latitud, longitud in rutas:
    if ciudad == nombreciudad:
        print(f"{ciudad} -> ({latitud}, {longitud})")
        encontrada = True
        break

if not encontrada:
    print(f"No se encontró la ciudad {nombreciudad}")

while True:
    encontrada = False

    for indice, (ciudad, latitud, longitud) in enumerate(rutas):
        if ciudad == nombreciudad:
            print(f"Índice: {indice}")
            print(f"Datos: {latitud}, {longitud}")
            encontrada = True
            break

    if encontrada:
        break

    print("La ciudad no está en la tupla. Inténtalo de nuevo.")




