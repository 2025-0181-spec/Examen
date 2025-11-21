def leer_lista(n=10):
    lista = []
    for i in range(n):
        lista.append(int(input(f"Número {i+1}: ")))
    return lista

original = leer_lista(10)
nueva = [x for x in original if x > 15]

print("Original:", original)
print("Mayores a 15:", nueva)
