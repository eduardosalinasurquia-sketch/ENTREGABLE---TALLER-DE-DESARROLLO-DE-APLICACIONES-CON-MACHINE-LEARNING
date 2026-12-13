# EcoSort AI

Proyecto integrador del módulo **Taller de Desarrollo de Aplicaciones con Machine Learning (PIAD-528)**.

## Contenido

- `Tarea01/`: regresión neuronal para estimar peso de papel.
- `Tarea02/`: clasificador web de papel, plástico y cartón.
- `Tarea03/`: OpenCV, conversión TensorFlow Lite e inferencia local.
- `Tarea04/`: modelo TFLite optimizado, evidencias y propuesta TinyML.

## Tarea 1 - Regresión y estimación de peso

Se entrenó un modelo con 40 datos simulados usando `peso = área × 0.008`. Los datos están en [`Tarea01/peso_papel.csv`](Tarea01/peso_papel.csv), el notebook en [`Tarea01/tarea01.ipynb`](Tarea01/tarea01.ipynb) y el modelo en [`Tarea01/peso_papel.keras`](Tarea01/peso_papel.keras).

## Tarea 2 - Clasificación web de residuos

Se clasificaron imágenes de `papel`, `plastico` y `carton` mediante TensorFlow.js. La aplicación está en [`Tarea02/web/`](Tarea02/web/), las imágenes de entrenamiento en [`Tarea02/dataset/entrenamiento/`](Tarea02/dataset/entrenamiento/) y las imágenes de prueba en [`Tarea02/dataset/prueba/`](Tarea02/dataset/prueba/).

Resultados: [`test_results.csv`](Tarea02/test_results.csv), [`test_results (1).csv`](Tarea02/test_results%20(1).csv) y [`test_results (2).csv`](Tarea02/test_results%20(2).csv). Se registraron 12 aciertos de 15, 2 inciertos y 1 error: exactitud de 80 %.

## Tarea 3 - Visión artificial e inferencia local

Se procesó una imagen con OpenCV y se compararon Keras y TFLite. El script está en [`Tarea03/tarea03.py`](Tarea03/tarea03.py) y los resultados en [`Tarea03/comparacion_inferencias.csv`](Tarea03/comparacion_inferencias.csv).

| Área | Keras | TFLite | Diferencia |
|---:|---:|---:|---:|
| 150 cm² | 1.163754 g | 1.163754 g | 0.00000000 g |
| 500 cm² | 3.980766 g | 3.980766 g | 0.00000000 g |
| 900 cm² | 7.200207 g | 7.200207 g | 0.00000000 g |

## Tarea 4 - Visión artificial e IA en dispositivos de bajo consumo

Se procesó una imagen, se convirtió el modelo a TFLite con `tf.lite.Optimize.DEFAULT`, se ejecutó inferencia local y se validó el rango de 100 a 1000 cm².

```bash
pip install opencv-python numpy tensorflow
python Tarea04/tarea04.py
```

Archivos: [`Tarea04/tarea04.py`](Tarea04/tarea04.py), [`Tarea04/peso_papel.tflite`](Tarea04/peso_papel.tflite), [`Tarea04/comparacion_resultados.csv`](Tarea04/comparacion_resultados.csv), [`Tarea04/resumen_ejecucion.txt`](Tarea04/resumen_ejecucion.txt) y [`Tarea04/evidencia_entrada_invalida.txt`](Tarea04/evidencia_entrada_invalida.txt).

| Área | Keras | TFLite | Diferencia |
|---:|---:|---:|---:|
| 200 cm² | 1.566184 g | 1.566184 g | 0.00000000 g |
| 500 cm² | 3.980766 g | 3.980766 g | 0.00000000 g |
| 900 cm² | 7.200207 g | 7.200207 g | 0.00000000 g |

El modelo Keras ocupa 17,009 bytes y el TFLite optimizado 1,140 bytes: reducción del 93.30 %. La entrada inválida de 99 cm² se rechaza correctamente.

## Evidencias visuales

### Tarea 2 - Imágenes de prueba

| Papel | Plástico | Cartón |
|---|---|---|
| ![Prueba papel](Tarea02/dataset/prueba/papel/images.jfif) | ![Prueba plástico](Tarea02/dataset/prueba/plastico/images.jfif) | ![Prueba cartón](Tarea02/dataset/prueba/carton/images.jfif) |

### Tarea 3 - Procesamiento e inferencia

| Redimensionada | Escala de grises | Resultado |
|---|---|---|
| ![Redimensionada](Tarea03/papel_redimensionado.jpg) | ![Grises](Tarea03/papel_grises.jpg) | ![Resultado Tarea 3](Tarea03/papel_resultado.jpg) |

### Tarea 4 - Resultado final

| Original | Redimensionada | Resultado con predicción |
|---|---|---|
| ![Original Tarea 4](Tarea04/imagenes/imagen_original.jpg) | ![Redimensionada Tarea 4](Tarea04/imagenes/imagen_redimensionada.jpg) | ![Resultado Tarea 4](Tarea04/imagenes/resultado.jpg) |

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

**Edge Computing** procesa los datos cerca de la fuente. **Fog Computing** agrega una capa local intermedia. Arduino Nano 33 BLE Sense es apropiado para sensores y modelos reducidos; Raspberry Pi ofrece más memoria y capacidad para OpenCV y TFLite.

## Declaración de uso de IA

[![Codex](https://img.shields.io/badge/Codex-OpenAI-412991?style=flat-square&logo=openai&logoColor=white)](https://openai.com/codex/)

Se utilizó ChatGPT/Codex como apoyo para programación, documentación, organización del README y diagnóstico. El estudiante ejecutó y validó los resultados. Los datos de peso son simulados y las imágenes corresponden al dataset utilizado.

## Limitaciones

- El área se ingresa manualmente; la imagen no mide dimensiones automáticamente.
- El modelo representa papel de gramaje supuesto de 80 g/m² y no reemplaza una balanza certificada.
- El despliegue físico en Arduino o Raspberry Pi queda como propuesta técnica.
