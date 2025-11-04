# 4/11/2025

from timeit import timeit

# ------------------------------- TOP DOWN -------------------------------
def caminos_top_down(m, n, memo={}):   # m (filas) y n (columnas)
    #Caso base: si estamos en la utlima fila o columna, solo hay un camino
    if m==1 or n==1:
        return 1
    
    #Si el resultado ya esta en memo, devolverlo
    if (m, n) in memo:
        return memo[(m, n)]
    
    #Calcular y almacenar el resultado
    memo[(m, n)] = caminos_top_down(m-1, n, memo) + caminos_top_down(m, n-1, memo)
    return memo[(m, n)]

m, n = 3, 3

N = 10000
t = timeit(lambda: caminos_top_down(m, n), number=N)

print(f"Hay {caminos_top_down(m ,n)} Tiempo promedio: {(t/N)*1e6:.2f} µs por llamada")


# ------------------------------- BOTTOM UP -------------------------------

def caminos_bottom_up(m, n):
    #Crear tabla de dimensiones m x n con todas las celdas iniciales
    tabla = [[1] * n for _ in range(m)]
    #Llenar la tabla desde la posicion (1,1) hasta (m-1, n-1)
    for i in range(1, m):
        for j in range(1, n):
            tabla[i][j] = tabla[i-1][j] + tabla[i][j-1]
    return tabla[m - 1][n - 1]

m, n = 3, 3

N = 10000
t = timeit(lambda: caminos_bottom_up(m, n), number=N)

print(f"Hay {caminos_bottom_up(m ,n)} Tiempo promedio: {(t/N)*1e6:.2f} µs por llamada")
