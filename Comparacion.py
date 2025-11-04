# 4/11/2025
# Compara las dos metodologias (con medicion de tiempo y de memoria). Obtén Big O, Theta y Omega

import time

# ----------------- BOTTOM UP ----------------- supuestamente mejor para nums grandes

def fibonacci_bottom_up(n):
    #Caso base
    if n <=1:                  
        return n 

    #Crear tabla y llenar con casos base
    fib_table = [0] * (n + 1)
    fib_table[1] = 1

    #Llenar la tabla de abajo hacia arriba
    for i in range(2, n + 1):
        fib_table[i] = fib_table[i - 1] + fib_table[i - 2]
    return fib_table[n]
    
t0 = time.perf_counter()
res = fibonacci_bottom_up(10)
t1 = time.perf_counter()

print(f"Por bottom up: {fibonacci_bottom_up(10)}     Tiempo: {(t1 - t0)*1000:.3f} ms")


# ----------------- TOP DOWN ----------------- supuestamente mejor para nums pequeños
def fibonacci_top_down(n, memo={}):
    #Caso base
    if n <= 1:
        return n 
    
    #Si ya se ha calculado, devolver el valor almacenado
    if n in memo:
        return memo [n]
    
    #calcular y almacenar el resultado
    memo[n] = fibonacci_top_down(n-1, memo) + fibonacci_top_down(n-2, memo)
    return memo [n]

t0td = time.perf_counter()
res = fibonacci_top_down(10)
t1td = time.perf_counter()

print(f"Por top down: {fibonacci_top_down(10)}      Tiempo: {(t1td - t0td)*1000:.3f} ms") 

