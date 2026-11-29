Proyecto M3: Simulación de la Máquina de Galton

1. Descripción del proyecto
   
Este proyecto consiste en desarrollar una simulación de la Máquina de Galton utilizando Python. El programa realiza 3,000 simulaciones de canicas que atraviesan 12 niveles, donde cada una puede desplazarse aleatoriamente hacia la izquierda o hacia la derecha hasta llegar a uno de los 13 contenedores disponibles. Los resultados se almacenan y se representan mediante un histograma.

3. Funcionamiento de la Máquina de Galton
   
La Máquina de Galton funciona mediante una serie de obstáculos que desvían las canicas hacia la izquierda o hacia la derecha durante su recorrido. En esta simulación, los movimientos se generan aleatoriamente mediante el módulo random. Cada movimiento hacia la derecha aumenta el número del contenedor, mientras que un movimiento hacia la izquierda lo mantiene igual. Al finalizar los 12 niveles, se determina el contenedor donde termina cada canica.

5. Funciones y módulos utilizados
   
El programa está organizado mediante funciones que permiten dividir el código en diferentes tareas y mantener un mejor orden. La función simular_canica() se encarga de representar el recorrido de una canica a través de los 12 niveles, generando aleatoriamente sus movimientos hacia la izquierda o hacia la derecha. La función realizar_simulaciones() repite este proceso 3,000 veces y guarda los resultados en una lista. Por su parte, mostrar_resultados() cuenta y presenta cuántas canicas llegaron a cada uno de los 13 contenedores, mientras que graficar_resultados() utiliza esos datos para crear el histograma. Finalmente, main() coordina la ejecución de todas las funciones, muestra los mensajes al usuario y permite repetir la simulación.

También se utilizan dos módulos importados. El módulo random permite generar los movimientos aleatorios de las canicas mediante random.choice(), seleccionando entre dos posibilidades: izquierda o derecha. Por otro lado, matplotlib.pyplot proporciona las herramientas necesarias para crear el histograma, agregar el título, identificar los ejes y mostrar gráficamente cómo se distribuyeron las canicas. De esta manera, los módulos complementan las funciones creadas y facilitan el desarrollo del programa.

7. Resultados y representación gráfica
   
Al finalizar las simulaciones, el programa muestra la cantidad de canicas que llegaron a cada contenedor y genera un histograma con el título "Resultados de la simulación de la Máquina de Galton", el eje X identificado como "Distribución de canicas" y el eje Y como "Cantidad de canicas". Esto permite observar cómo se distribuyeron las canicas durante el experimento.

9. Reflexión:
    
Durante el desarrollo de este proyecto comprendí mejor la importancia de utilizar funciones y módulos en Python. Las funciones me permitieron organizar el código y dividirlo en tareas específicas, lo que facilitó su comprensión y ejecución. Además, aprendí que es posible reutilizar una función varias veces sin necesidad de escribir nuevamente las mismas instrucciones.

Por otro lado, el uso de módulos como random y matplotlib.pyplot me permitió trabajar con movimientos aleatorios y representar los resultados mediante gráficas, sin tener que desarrollar todas esas herramientas desde cero.

Esta actividad también me ayudó a reforzar mis conocimientos sobre ciclos, condicionales y listas, así como a comprender cómo se pueden utilizar para simular situaciones y analizar sus resultados. Considero que estos recursos son elementales para desarrollar programas más organizados, eficientes y fáciles de mantener.

7. Ejecución del programa
   
Para ejecutar el programa es necesario tener instalado Python y la biblioteca Matplotlib. Primero, se instala la biblioteca desde la terminal utilizando el siguiente comando:

pip install matplotlib

Una vez instalada, se ejecuta el archivo principal con el siguiente comando:

python David_Mendez_proyectoM3.py

Al iniciar, el programa realizará las 3,000 simulaciones, mostrará los resultados de los contenedores y generará el histograma correspondiente. Al finalizar, permitirá repetir la simulación o salir del programa.
