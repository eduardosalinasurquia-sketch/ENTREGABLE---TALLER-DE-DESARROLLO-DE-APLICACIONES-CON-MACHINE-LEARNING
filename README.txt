EcoSort AI - PIAD-528

Estructura
----------
Tarea01: regresion lineal para estimar peso de papel.
Tarea02: clasificacion web de papel, plastico y carton.
Tarea03: OpenCV, conversion a TensorFlow Lite e inferencia local.

Ejecucion de Tarea01
--------------------
Abrir Tarea01/tarea01.ipynb en Google Colab y ejecutar todas las celdas.

Ejecucion de Tarea02
--------------------
Desde la raiz del proyecto ejecutar:
    npx --yes http-server Tarea02/web -p 8000
Abrir http://127.0.0.1:8000
Seleccionar una imagen, elegir la clase esperada, clasificar y guardar el CSV.
El registro completo de 15 pruebas esta en Tarea02/test_results.csv.

Ejecucion de Tarea03
--------------------
Instalar: opencv-python, numpy y tensorflow.
Desde la raiz ejecutar:
    python Tarea03/tarea03.py
El script genera el modelo TFLite, imagenes procesadas y comparacion_inferencias.csv.

Resultados principales
----------------------
Tarea02: 12 aciertos de 15; exactitud = 80 %.
Tarea03: Keras y TFLite producen las mismas predicciones en 150, 500 y 900 cm2.

Nota: los datos de peso de papel son simulados y el area se ingresa manualmente; no se detecta automaticamente.
