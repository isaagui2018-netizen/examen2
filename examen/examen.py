import random

def es_camaleon(numero):
    """
    Determina si un número es camaleón según las condiciones:
    1. La suma de sus dígitos es par
    2. El número invertido es divisible por 3
    """
    # Convertir el número a string para manipular dígitos
    str_numero = str(numero)
    
    # Condición 1: Suma de dígitos es par
    suma_digitos = sum(int(digito) for digito in str_numero)
    condicion1 = (suma_digitos % 2 == 0)
    
    # Condición 2: Número invertido es divisible por 3
    numero_invertido = int(str_numero[::-1])  # Invertir el string y convertir a int
    condicion2 = (numero_invertido % 3 == 0)
    
    # Es camaleón si AMBAS condiciones se cumplen
    return condicion1 and condicion2

def main():
    # Solicitar cantidad de números a validar
    try:
        cantidad = int(input("Cantidad de números a validar: "))
        if cantidad <= 0:
            print("La cantidad debe ser un número positivo.")
            return
    except ValueError:
        print("Por favor, ingrese un número válido.")
        return
    
    # Generar números aleatorios de 3 a 5 cifras
    numeros_generados = []
    for _ in range(cantidad):
        # Generar número entre 100 y 99999 (3 a 5 cifras)
        numero = random.randint(100, 99999)
        numeros_generados.append(numero)
    
    # Mostrar números generados
    print("Números generados:", ", ".join(map(str, numeros_generados)))
    
    # Evaluar y mostrar resultados
    print("Resultados:")
    for numero in numeros_generados:
        resultado = "Si" if es_camaleon(numero) else "No"
        print(f"{numero} → {resultado}")

# Ejecutar el programa
if __name__ == "__main__":
    main()