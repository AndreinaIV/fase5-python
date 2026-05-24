# Creacion de data
matriz = [
    [1, 240, 12],
    [2, 45, 2],
    [3, 120, 5],
    [4, 300, 15],
    [5, 80, 1]
    ]


# Funcion para calcular la clasificacion de la fila
def calcular_clasificacion(duracion, click):
    if duracion > 180 and click > 8:
        return "Alto"
    elif duracion < 60 or click < 3 :
        return "Bajo"
    else:
        return "Medio"

# Recorrer cada fila de la matriz
for fila in matriz:
    id_cliente = fila[0]
    duracion = fila[1]
    click = fila[2]
    clasificacion = calcular_clasificacion(duracion, click)
    print(f"ID: {id}, Clasificacion: {clasificacion}")
