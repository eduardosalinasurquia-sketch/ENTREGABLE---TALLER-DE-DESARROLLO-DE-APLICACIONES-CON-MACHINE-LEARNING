# Tarea 03 — Visión artificial e inferencia local

## Ejecución

Instalar dependencias en Python:

```bash
pip install opencv-python numpy tensorflow
```

Desde la raíz del proyecto:

```bash
python Tarea03/tarea03.py
```

El script usa la imagen de papel ubicada en `Tarea02/dataset/prueba/papel/images.jfif`, la redimensiona, genera una versión en escala de grises, convierte `Tarea01/peso_papel.keras` a TensorFlow Lite y realiza tres inferencias con áreas ingresadas manualmente: 150, 500 y 900 cm².

## Archivos generados

- `peso_papel.tflite`: modelo convertido para inferencia local.
- `papel_redimensionado.jpg`: imagen procesada con OpenCV.
- `papel_grises.jpg`: imagen en escala de grises.
- `papel_resultado.jpg`: imagen con el peso estimado superpuesto.
- `comparacion_inferencias.csv`: comparación Keras/TFLite.

El área se ingresa manualmente; la imagen no se usa para detectar automáticamente el área.

## Arquitectura propuesta

```text
Cámara o imagen + área manual
          ↓
Procesamiento local con OpenCV
          ↓
Modelo TensorFlow Lite
          ↓
Peso estimado en gramos
```

TinyML permite ejecutar modelos pequeños en dispositivos con recursos limitados. Edge Computing procesa los datos cerca de la fuente; Fog Computing agrega una capa local intermedia. Un Arduino Nano 33 BLE Sense podría capturar sensores o imágenes simples y una Raspberry Pi podría ejecutar OpenCV y TFLite con mayor capacidad.
