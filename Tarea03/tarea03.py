"""EcoSort AI - Tarea 03: OpenCV, TensorFlow Lite e inferencia local.

Ejecutar desde la raíz del proyecto:
    python Tarea03/tarea03.py

El área se ingresa manualmente; no se detecta automáticamente en la imagen.
"""
from pathlib import Path
import csv
import sys

import cv2
import numpy as np
import tensorflow as tf


ROOT = Path(__file__).resolve().parent.parent
OUT = Path(__file__).resolve().parent
KERAS_PATH = ROOT / "Tarea01" / "peso_papel.keras"
PAPER_IMAGE = ROOT / "Tarea02" / "dataset" / "prueba" / "papel" / "images.jfif"
TFLITE_PATH = OUT / "peso_papel.tflite"
AREAS = [150.0, 500.0, 900.0]


def process_image():
    image = cv2.imread(str(PAPER_IMAGE))
    if image is None:
        raise FileNotFoundError(f"No se pudo cargar la imagen: {PAPER_IMAGE}")
    resized = cv2.resize(image, (640, 480), interpolation=cv2.INTER_AREA)
    gray = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)
    cv2.imwrite(str(OUT / "papel_redimensionado.jpg"), resized)
    cv2.imwrite(str(OUT / "papel_grises.jpg"), gray)
    return resized


def convert_model():
    model = tf.keras.models.load_model(KERAS_PATH, compile=False)
    converter = tf.lite.TFLiteConverter.from_keras_model(model)
    tflite_model = converter.convert()
    TFLITE_PATH.write_bytes(tflite_model)
    return model


def keras_predict(model, area):
    value = np.array([[area]], dtype=np.float32)
    return float(np.asarray(model.predict(value, verbose=0)).reshape(-1)[0])


def tflite_predict(area):
    interpreter = tf.lite.Interpreter(model_path=str(TFLITE_PATH))
    interpreter.allocate_tensors()
    input_info = interpreter.get_input_details()[0]
    output_info = interpreter.get_output_details()[0]
    value = np.array([[area]], dtype=input_info["dtype"])
    interpreter.set_tensor(input_info["index"], value)
    interpreter.invoke()
    return float(np.asarray(interpreter.get_tensor(output_info["index"])).reshape(-1)[0]), input_info


def save_annotated(image, prediction):
    output = image.copy()
    text = f"Peso estimado: {prediction:.4f} g"
    cv2.rectangle(output, (12, 12), (390, 66), (25, 25, 25), -1)
    cv2.putText(output, text, (24, 49), cv2.FONT_HERSHEY_SIMPLEX,
                0.9, (255, 255, 255), 2, cv2.LINE_AA)
    cv2.imwrite(str(OUT / "papel_resultado.jpg"), output)


def main():
    OUT.mkdir(exist_ok=True)
    image = process_image()
    model = convert_model()
    rows = []
    input_info = None
    for area in AREAS:
        keras_value = keras_predict(model, area)
        tflite_value, input_info = tflite_predict(area)
        rows.append([area, keras_value, tflite_value, abs(keras_value - tflite_value)])
    save_annotated(image, rows[0][2])

    with (OUT / "comparacion_inferencias.csv").open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file, delimiter=";")
        writer.writerow(["area_cm2", "keras_g", "tflite_g", "diferencia_g"])
        writer.writerows([[a, f"{k:.6f}", f"{t:.6f}", f"{d:.8f}"] for a, k, t, d in rows])

    print("Tarea 3 completada")
    print(f"Modelo TFLite: {TFLITE_PATH.stat().st_size} bytes")
    print(f"Modelo Keras: {KERAS_PATH.stat().st_size} bytes")
    print(f"Entrada TFLite: forma={input_info['shape'].tolist()}, tipo={input_info['dtype']}")
    for area, keras_value, tflite_value, difference in rows:
        print(f"{area:.0f} cm² -> Keras {keras_value:.6f} g | TFLite {tflite_value:.6f} g | diferencia {difference:.8f} g")


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print(f"Error: {error}", file=sys.stderr)
        raise
