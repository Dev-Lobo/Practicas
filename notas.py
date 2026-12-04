datos = {}
datos["nombre"] = input("Escriba el nombre del alumno: ")
datos["notas"] = []

asignaturas = [
    "Lengua",
    "Matemáticas",
    "Física",
    "Química",
    "Tecnología",
    "AE",
    "Inglés",
    "Educación física",
    "Computación",
]

for asignatura in asignaturas:
    nota = float(input(f"Escriba la nota de {asignatura}: "))
    datos["notas"].append(nota)

aprobados = 0
suspensos = 0
for nota in datos["notas"]:
    if nota >= 5:
        aprobados += 1
    else:
        suspensos += 1

print("+----------------------+")
print("|   Datos del alumno   |")
print("|----------------------|")
print(f"| Nombre: {datos['nombre']}")
print(f"| Aprobados: {aprobados}")
print(f"| Suspensos: {suspensos}")
print("+----------------------+")
