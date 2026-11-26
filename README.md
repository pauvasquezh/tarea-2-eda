# Tarea 2: Programación dinámica y algoritmos greedy

Tarea 2 de **Algoritmos y Estructuras de Datos**, Doctorado en Inteligencia Artificial.
Contiene el desarrollo de dos problemas: **Dynamic Time Warping (DTW)** con programación
dinámica, para alinear señales, y **Dijkstra** con estrategia greedy, para planificar rutas.
En ambos casos se justifica la correctitud, se implementa el algoritmo y se analiza su
complejidad.

- **Informe:** [`informe.pdf`](informe.pdf)
- **Integrantes:** Paula Vásquez-Henríquez y Guillermo Zieballe
- **Profesora:** Cecilia Hernández

## Estructura

```
.
├── informe.pdf                 # Informe final (compilado)
├── informe/                    # Fuente LaTeX del informe
│   ├── main.tex                #   documento principal
│   ├── preambulo.tex           #   paquetes y macros
│   ├── portada.tex
│   ├── secciones/
│   │   ├── problema1.tex       #     Problema 1: DTW
│   │   ├── problema2.tex       #     Problema 2: Dijkstra
│   │   └── declaracion-ia.tex  #     declaración de uso de IA
│   └── figuras/                #   logos de la portada y diagramas
├── dtw.py                      # Problema 1: DTW, reconstrucción y búsqueda exhaustiva
├── dijkstra.py                 # Problema 2: Dijkstra con listas de adyacencia y heap binario
├── generar_datos_tarea2.py     # Genera los datos de entrada (entregado con el enunciado)
└── datos_tarea2/               # Datos de entrada (CSV)
    ├── dtw_manual.csv          #   instancia manual de DTW
    ├── dtw_n40.csv             #   Sintético 1 de DTW
    ├── dtw_n160.csv            #   Sintético 2 de DTW
    ├── dijkstra_manual.csv     #   instancia manual de Dijkstra
    ├── dijkstra_n60.csv        #   Sintético 1 de Dijkstra
    └── dijkstra_n240.csv       #   Sintético 2 de Dijkstra
```

## Dependencias

- **Python 3.8 o superior** (probado con Python 3.12.2).
- No hay paquetes externos que instalar. Los programas usan solo la biblioteca estándar:
  `csv` para leer los datos y, en Dijkstra, `heapq` como heap binario. Los algoritmos están
  implementados completos, sin bibliotecas que los resuelvan.
- Solo para recompilar el informe: una distribución de LaTeX con `latexmk` y `pdflatex`
  (por ejemplo, TeX Live o MacTeX).

## Ejecución

Todos los comandos se ejecutan desde la carpeta de la tarea (donde está este README),
porque los programas leen los datos desde `datos_tarea2/`.

```bash
# 1. (Opcional) Regenerar los datos de entrada. La carpeta datos_tarea2/ ya viene incluida.
python3 generar_datos_tarea2.py

# 2. Problema 1: DTW sobre las tres instancias
python3 dtw.py

# 3. Problema 2: Dijkstra sobre las tres instancias
python3 dijkstra.py
```


## Declaración de uso de inteligencia artificial

En este trabajo usamos herramientas de inteligencia artificial generativa con tres fines.
El primero fue revisar las demostraciones, para detectar pasos incompletos o errores en
los cálculos y en las justificaciones. El segundo fue crear el informe en LaTeX, es decir,
dar formato al documento, a las tablas, a las ecuaciones y a los diagramas. El tercero fue
apoyar la escritura del código de las implementaciones y verificar que sus resultados
coincidieran con los cálculos a mano.

Los planteamientos, los resultados y las conclusiones fueron realizados y revisados por los
integrantes del grupo, que asumen la responsabilidad por el contenido del informe.
