# Matriz
recursos = [
    ["Juan", 8, 9, 8, 10, 9],
    ["Ana", 7, 8, 7, 8, 7],
    ["Carlos", 9, 9, 9, 9, 9],
    ["Luisa", 6, 7, 6, 7, 6]
]

# Función para calcular el total y clasificación
def calcular_jornada(horas):
    total = sum(horas)
    
    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"
    
    return total, clasificacion

# Recorrer la matriz y mostrar resultados
for recurso in recursos:
    nombre = recurso[0]
    horas = recurso[1:]
    
    total, clasificacion = calcular_jornada(horas)
    
    print(f"{nombre} - Total: {total} - {clasificacion}")
    print("------------------------")