import random
import matplotlib.pyplot as plt

# Mostrar el mensaje de bienvenida y explicar el objetivo del programa.
def mostrar_bienvenida():
    print("Simulación de la Máquina de Galton")
    print("¡Bienvenido al programa!")
    print("Simula el recorrido de 3,000 canicas a través de 12 niveles.")

# Simular el recorrido de una canica a través de los niveles.
def simular_canica(niveles=12):
    """
    Simula el movimiento aleatorio de una canica.

    Parámetros:
        niveles (int): Número de niveles que recorrerá la canica.
                       Por defecto, utiliza 12 niveles.

    Retorna:
        int: Número del contenedor donde termina la canica.
    """
    contenedor = 0

    # En cada nivel, la canica puede desplazarse a la izquierda o derecha.
    for nivel in range(niveles):
        movimiento = random.choice(["izquierda", "derecha"])

        # Cada movimiento hacia la derecha aumenta el número del contenedor.
        if movimiento == "derecha":
            contenedor += 1

    return contenedor

# Realizar las 3,000 simulaciones y almacenar sus resultados en una lista.
def realizar_simulaciones(cantidad=3000):
    resultados = []

    for i in range(cantidad):
        resultado = simular_canica()
        resultados.append(resultado)

    return resultados

# Mostrar la cantidad de canicas que terminaron en cada contenedor.
def mostrar_resultados(datos):
    print("\nSimulación completada.")
    print("Total de canicas simuladas:", len(datos))

    # Recorrer los 13 contenedores y contar sus resultados.
    for contenedor in range(13):
        cantidad = datos.count(contenedor)
        print("Contenedor", contenedor, "- Canicas:", cantidad)

# Generar el histograma para representar gráficamente los resultados.
def graficar_resultados(datos):
    plt.hist(
        datos,
        bins=13,
        range=(-0.5, 12.5),
        edgecolor="black"
    )

    # Agregar el título y los nombres de los ejes solicitados.
    plt.title("Resultados de la simulación de la Máquina de Galton")
    plt.xlabel("Distribución de canicas")
    plt.ylabel("Cantidad de canicas")

    # Mostrar los números de los 13 contenedores en el eje X.
    plt.xticks(range(13))

    # Agregar una cuadrícula horizontal para facilitar la lectura.
    plt.grid(axis="y", alpha=0.3)

    # Ajustar la distribución de los elementos y mostrar el histograma.
    plt.tight_layout()
    plt.show()

# Controlar la ejecución del programa y permitir repetir la simulación.
def main():
    mostrar_bienvenida()

    while True:
        print("\nIniciando simulación de 3,000 canicas...")

        # Ejecutar las simulaciones y guardar todos los resultados.
        resultados = realizar_simulaciones(3000)

        # Mostrar los resultados numéricos y generar el histograma.
        mostrar_resultados(resultados)
        graficar_resultados(resultados)

        # Preguntar si el usuario desea realizar otra simulación.
        repetir = input(
            "\n¿Deseas realizar otras 3,000 simulaciones? (si/no): "
        ).lower().strip()

        # Finalizar el ciclo cuando el usuario no quiera continuar.
        if repetir != "si":
            break

    # Mostrar el mensaje de despedida al terminar el programa.
    print("\n¡Gracias por utilizar el programa!")
    print("¡Hasta la próxima!")
    
    # Esperar a que el usuario presione ENTER para salir.
    input("\nPresiona ENTER para salir...")

# Ejecutar la función principal cuando se inicie este archivo.
if __name__ == "__main__":
    main()

# Enlace al repositorio en GitHub:
# https://github.com/david087738848474/ProyectoM3-Maquina-de-Galton
