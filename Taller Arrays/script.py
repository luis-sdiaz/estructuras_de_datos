# --- 1. DECLARACIÓN E INICIALIZACIÓN ---
unidimensional = ["Tenis", "Futbol", "Gorra", "Reloj", "Billetera"]
bidimensional = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
]

unidimensional.insert(2, "Estructura de datos")

# b. Eliminar elemento de la tercera fila y tercera columna
del bidimensional[2][2]

# --- 3. BÚSQUEDA DE ELEMENTOS ---

indice_unidim = unidimensional.index("Estructura de datos")
print(f"El índice de 'Estructura de datos' es: {indice_unidim}")

# b. Buscar un valor en la segunda fila (índice 1) y devolver su índice

indice_bidim = bidimensional[1].index(50)
print(f"En la segunda fila, el valor 50 está en el índice: {indice_bidim}")

# --- RESULTADOS FINALES ---
print("\nLista unidimensional actualizada:", unidimensional)
print("Lista bidimensional actualizada:", bidimensional)