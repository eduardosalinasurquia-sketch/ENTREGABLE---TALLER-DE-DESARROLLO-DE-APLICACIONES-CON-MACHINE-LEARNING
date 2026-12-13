# EcoSort AI

Proyecto integrador del módulo **Taller de Desarrollo de Aplicaciones con Machine Learning (PIAD-528)**. EcoSort AI combina regresión lineal, clasificación de imágenes y visión artificial con inferencia local para apoyar la clasificación de residuos.

## Contenido

| Carpeta | Descripción |
|---|---|
| `Tarea01/` | Regresión neuronal para estimar el peso del papel a partir del área. |
| `Tarea02/` | Clasificador web de papel, plástico y cartón con TensorFlow.js. |
| `Tarea03/` | Procesamiento OpenCV, conversión TensorFlow Lite e inferencia local. |

## Requisitos generales

- Python 3.10 o 3.11 para notebooks y Tarea 3.
- Google Colab o un entorno local con Jupyter.
- Node.js y npm para ejecutar el servidor web de la Tarea 2.
- Navegador moderno con JavaScript habilitado.

## Tarea 1 — Regresión y estimación de peso

### Objetivo

Estimar el peso, en gramos, de una pieza de papel usando su área en cm². Los datos son simulados con la relación aproximada `peso = área × 0.008`.

### Archivos

- `Tarea01/tarea01.ipynb`: notebook ejecutado.
- `Tarea01/peso_papel.csv`: 40 datos simulados.
- `Tarea01/peso_papel.keras`: modelo Keras entrenado.

### Ejecución

Abrir el notebook en Google Colab, cargar `peso_papel.csv` y ejecutar todas las celdas. El notebook genera gráficos, métricas y predicciones para 150, 500 y 900 cm².

### Resultados de referencia

| Área | Peso estimado |
|---:|---:|
| 150 cm² | 1.1638 g |
| 500 cm² | 3.9808 g |
| 900 cm² | 7.2002 g |

## Tarea 2 — Clasificación web de residuos

### Objetivo

Clasificar imágenes en las clases `papel`, `plastico` y `carton` mediante un modelo exportado a TensorFlow.js e inferencia en el navegador.

### Dataset y modelo

- 15 imágenes de entrenamiento por clase.
- 5 imágenes reservadas para prueba por clase.
- Modelo web en `Tarea02/web/modelo/` (`model.json`, `metadata.json` y `weights.bin`).
- Modelo Keras exportado en `Tarea02/peso_papel.h5`.

### Ejecución local

Desde la raíz del proyecto:

```bash
npx --yes http-server Tarea02/web -p 8000
```

Abrir `http://127.0.0.1:8000`. No usar `file://`, porque el navegador puede bloquear la carga del modelo.

### Flujo de uso

1. Seleccionar una imagen.
2. Elegir la clase esperada.
3. Pulsar `Clasificar imagen`.
4. Revisar la clase y confianza.
5. Pulsar `Guardar resultado CSV`.

La interfaz muestra `Resultado incierto` cuando la confianza es menor de 70 %. Los 15 resultados registrados están en `Tarea02/test_results.csv`.

### Resultado de pruebas

- 12 aciertos de 15.
- 2 resultados inciertos.
- 1 error.
- Exactitud registrada: **80 %**.

## Tarea 3 — Visión artificial e inferencia local

### Objetivo

Procesar una imagen de papel con OpenCV, convertir el modelo Keras a TensorFlow Lite y comparar las predicciones de Keras y TFLite. El área se ingresa manualmente; no se detecta automáticamente desde la imagen.

### Archivos

- `Tarea03/tarea03.py`: script reproducible.
- `Tarea03/peso_papel.tflite`: modelo convertido.
- `Tarea03/papel_redimensionado.jpg`: imagen procesada.
- `Tarea03/papel_grises.jpg`: imagen en escala de grises.
- `Tarea03/papel_resultado.jpg`: imagen con el peso estimado.
- `Tarea03/comparacion_inferencias.csv`: tabla Keras/TFLite.

### Dependencias y ejecución

```bash
pip install opencv-python numpy tensorflow
python Tarea03/tarea03.py
```

También puede ejecutarse en Google Colab. El script usa `Tarea01/peso_papel.keras` y una imagen de prueba de `Tarea02`.

### Comparación

| Área | Keras | TFLite | Diferencia |
|---:|---:|---:|---:|
| 150 cm² | 1.163754 g | 1.163754 g | 0.00000000 g |
| 500 cm² | 3.980766 g | 3.980766 g | 0.00000000 g |
| 900 cm² | 7.200207 g | 7.200207 g | 0.00000000 g |

## Arquitectura propuesta para dispositivos de borde

```text
Cámara o imagen + área manual
          ↓
Procesamiento local con OpenCV
          ↓
Modelo TensorFlow Lite
          ↓
Peso estimado en gramos
```

**Edge Computing** procesa los datos cerca de la fuente. **Fog Computing** agrega una capa local intermedia para coordinar dispositivos y servicios. Un Arduino Nano 33 BLE Sense puede capturar sensores o imágenes sencillas; una Raspberry Pi puede ejecutar OpenCV y TensorFlow Lite con mayor capacidad. No se declara un despliegue físico porque no se utilizó hardware real.

## Declaración de uso de IA

Se utilizó ChatGPT/Codex como asistente de programación y documentación durante el desarrollo. La asistencia incluyó orientación sobre la estructura del proyecto, generación y corrección de código, diseño de la interfaz, integración del modelo, organización del README y diagnóstico de errores. El estudiante revisó, ejecutó y validó los resultados, las predicciones y los archivos entregables. Los datos de peso son simulados y las imágenes corresponden al dataset utilizado en el proyecto.

## Tarea 4 - Vision artificial e IA en dispositivos de bajo consumo

### Objetivo

Consolidar EcoSort AI como una aplicacion ejecutable localmente: procesar una imagen de papel con OpenCV, convertir y optimizar el modelo con TensorFlow Lite, recibir un area manual entre 100 y 1000 cm2 y mostrar el peso estimado sobre la imagen.

### Ejecucion

Desde la raiz del proyecto:

```bash
pip install opencv-python numpy tensorflow
python Tarea04/tarea04.py
```

El script reutiliza `Tarea01/peso_papel.keras` y la imagen de prueba de `Tarea02`. Genera las imagenes procesadas, `resultado.jpg`, el modelo optimizado `peso_papel.tflite`, la tabla de comparacion y la evidencia de una entrada invalida.

### Archivos principales

- `Tarea04/tarea04.py`: codigo ejecutable de la tarea.
- `Tarea04/peso_papel.tflite`: modelo convertido con `tf.lite.Optimize.DEFAULT`.
- `Tarea04/imagenes/`: imagen original, redimensionada, escala de grises y resultado.
- `Tarea04/comparacion_resultados.csv`: resultados Keras frente a TFLite.
- `Tarea04/resumen_ejecucion.txt`: versiones, tamanos, tensores y resultados.
- `Tarea04/evidencia_entrada_invalida.txt`: validacion del rango permitido.

### Resultados verificados

| Area | Keras | TFLite | Diferencia |
|---:|---:|---:|---:|
| 200 cm2 | 1.566184 g | 1.566184 g | 0.00000000 g |
| 500 cm2 | 3.980766 g | 3.980766 g | 0.00000000 g |
| 900 cm2 | 7.200207 g | 7.200207 g | 0.00000000 g |

El modelo Keras ocupa 17,009 bytes y el modelo TFLite optimizado 1,140 bytes, una reduccion del 93.30 %. La entrada invalida de 99 cm2 se rechaza correctamente. La imagen no mide el area automaticamente; esta se introduce de forma manual.

## Evidencias de pruebas por tarea

### Tarea 1

- Datos usados para entrenar y probar la regresion: [`Tarea01/peso_papel.csv`](Tarea01/peso_papel.csv).
- Notebook con graficos, metricas y predicciones: [`Tarea01/tarea01.ipynb`](Tarea01/tarea01.ipynb).
- Modelo generado: [`Tarea01/peso_papel.keras`](Tarea01/peso_papel.keras).

### Tarea 2

- Resultados de las pruebas del clasificador: [`Tarea02/test_results.csv`](Tarea02/test_results.csv), [`Tarea02/test_results (1).csv`](Tarea02/test_results%20(1).csv) y [`Tarea02/test_results (2).csv`](Tarea02/test_results%20(2).csv).
- Imagenes de entrenamiento: [`Tarea02/dataset/entrenamiento/`](Tarea02/dataset/entrenamiento/).
- Imagenes de prueba por clase: [`Tarea02/dataset/prueba/`](Tarea02/dataset/prueba/), con carpetas `papel`, `plastico` y `carton`.
- La aplicacion web y el modelo exportado se encuentran en [`Tarea02/web/`](Tarea02/web/).

### Tarea 3

- Tabla de comparacion Keras/TFLite: [`Tarea03/comparacion_inferencias.csv`](Tarea03/comparacion_inferencias.csv).
- Imagen redimensionada: [`Tarea03/papel_redimensionado.jpg`](Tarea03/papel_redimensionado.jpg).
- Imagen en escala de grises: [`Tarea03/papel_grises.jpg`](Tarea03/papel_grises.jpg).
- Imagen con la prediccion superpuesta: [`Tarea03/papel_resultado.jpg`](Tarea03/papel_resultado.jpg).

### Tarea 4

- Tabla de pruebas con las areas 200, 500 y 900 cm2: [`Tarea04/comparacion_resultados.csv`](Tarea04/comparacion_resultados.csv).
- Resumen de versiones, tamanos, tensores y resultados: [`Tarea04/resumen_ejecucion.txt`](Tarea04/resumen_ejecucion.txt).
- Evidencia de validacion de entrada invalida: [`Tarea04/evidencia_entrada_invalida.txt`](Tarea04/evidencia_entrada_invalida.txt).
- Imagenes de la prueba: [`Tarea04/imagenes/`](Tarea04/imagenes/), incluyendo original, redimensionada, escala de grises y resultado final.

Los archivos CSV cumplen la funcion de hojas de calculo de resultados de las pruebas y pueden abrirse directamente con Excel o Google Sheets.

### Vista previa de las pruebas

#### Tarea 2 - Imagenes de prueba del clasificador

| Papel | Plastico | Carton |
|---|---|---|
| ![Prueba papel](Tarea02/dataset/prueba/papel/images.jfif) | ![Prueba plastico](Tarea02/dataset/prueba/plastico/images.jfif) | ![Prueba carton](Tarea02/dataset/prueba/carton/images.jfif) |

#### Tarea 3 - Procesamiento e inferencia

| Imagen redimensionada | Escala de grises | Resultado |
|---|---|---|
| ![Redimensionada](Tarea03/papel_redimensionado.jpg) | ![Grises](Tarea03/papel_grises.jpg) | ![Resultado Tarea 3](Tarea03/papel_resultado.jpg) |

#### Tarea 4 - Evidencias finales

| Imagen original | Imagen redimensionada | Resultado con prediccion |
|---|---|---|
| ![Original Tarea 4](Tarea04/imagenes/imagen_original.jpg) | ![Redimensionada Tarea 4](Tarea04/imagenes/imagen_redimensionada.jpg) | ![Resultado Tarea 4](Tarea04/imagenes/resultado.jpg) |

## Limitaciones

- El área del papel se ingresa manualmente.
- El modelo de clasificación depende de la variedad y calidad de las imágenes de entrenamiento.
- La exactitud obtenida corresponde a las 15 imágenes de prueba registradas.
- El despliegue TinyML en Arduino o Raspberry Pi queda como propuesta técnica, sin ejecución física.
