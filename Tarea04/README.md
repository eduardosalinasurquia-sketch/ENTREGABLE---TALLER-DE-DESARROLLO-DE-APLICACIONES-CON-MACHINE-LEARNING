# Tarea 04 - EcoSort AI

## Ejecución

Desde la raíz del proyecto:

```bash
pip install opencv-python numpy tensorflow
python Tarea04/tarea04.py
```

El programa reutiliza `Tarea01/peso_papel.keras` y una imagen de papel de
`Tarea02`. Genera las versiones original, redimensionada a 640 x 480 y en
escala de grises; convierte el modelo con `tf.lite.Optimize.DEFAULT`; ejecuta
Keras y TFLite con las áreas 200, 500 y 900 cm²; y valida el caso inválido de
99 cm². El área se introduce manualmente: la imagen no mide dimensiones.

## Evidencias generadas

- `peso_papel.tflite`: modelo convertido y optimizado.
- `imagen_original.jpg`, `imagen_redimensionada.jpg`, `imagen_grises.jpg`.
- `resultado.jpg`: predicción TFLite superpuesta.
- `comparacion_resultados.csv`: comparación Keras/TFLite.
- `resumen_ejecucion.txt`: tamaños, versiones, tensores y resultados.
- `evidencia_entrada_invalida.txt`: validación del rango permitido.

El origen de los datos y del modelo se declara en las tareas anteriores; la
estimación representa papel de gramaje supuesto de 80 g/m² y no reemplaza una
balanza certificada.
