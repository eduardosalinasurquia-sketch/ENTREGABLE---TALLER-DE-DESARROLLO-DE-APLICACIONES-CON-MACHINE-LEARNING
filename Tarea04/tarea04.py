"""EcoSort AI - Tarea 04 / HT-04.

Procesa una imagen de papel, convierte el modelo Keras a TensorFlow Lite,
ejecuta inferencia local y genera las evidencias solicitadas.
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
IMAGE_PATH = ROOT / "Tarea02" / "dataset" / "prueba" / "papel" / "images.jfif"
TFLITE_PATH = OUT / "peso_papel.tflite"
AREAS = (200.0, 500.0, 900.0)


def process_image() -> np.ndarray:
    image = cv2.imread(str(IMAGE_PATH))
    if image is None:
        raise FileNotFoundError(f"No se pudo cargar la imagen: {IMAGE_PATH}")
    resized = cv2.resize(image, (640, 480), interpolation=cv2.INTER_AREA)
    gray = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)
    cv2.imwrite(str(OUT / "imagen_redimensionada.jpg"), resized)
    cv2.imwrite(str(OUT / "imagen_grises.jpg"), gray)
    cv2.imwrite(str(OUT / "imagen_original.jpg"), image)
    return resized


def convert_model() -> tf.keras.Model:
    model = tf.keras.models.load_model(KERAS_PATH, compile=False)
    converter = tf.lite.TFLiteConverter.from_keras_model(model)
    converter.optimizations = [tf.lite.Optimize.DEFAULT]
    TFLITE_PATH.write_bytes(converter.convert())
    return model


def validate_area(area: float) -> float:
    if not 100 <= area <= 1000:
        raise ValueError("El área debe estar entre 100 y 1000 cm²")
    return float(area)


def keras_predict(model: tf.keras.Model, area: float) -> float:
    value = np.array([[validate_area(area)]], dtype=np.float32)
    return float(np.asarray(model.predict(value, verbose=0)).reshape(-1)[0])


def tflite_predict(area: float):
    interpreter = tf.lite.Interpreter(model_path=str(TFLITE_PATH))
    interpreter.allocate_tensors()
    input_info = interpreter.get_input_details()[0]
    output_info = interpreter.get_output_details()[0]
    value = np.array([[validate_area(area)]], dtype=input_info["dtype"])
    interpreter.set_tensor(input_info["index"], value)
    interpreter.invoke()
    result = float(np.asarray(interpreter.get_tensor(output_info["index"])).reshape(-1)[0])
    return result, input_info, output_info


def save_result(image: np.ndarray, area: float, prediction: float) -> None:
    result = image.copy()
    text = f"Area: {area:.0f} cm2 | Peso estimado: {prediction:.4f} g"
    cv2.rectangle(result, (10, 10), (620, 62), (25, 25, 25), -1)
    cv2.putText(result, text, (20, 45), cv2.FONT_HERSHEY_SIMPLEX,
                0.72, (255, 255, 255), 2, cv2.LINE_AA)
    cv2.imwrite(str(OUT / "resultado.jpg"), result)


def main() -> None:
    OUT.mkdir(exist_ok=True)
    image = process_image()
    model = convert_model()
    rows = []
    input_info = output_info = None
    for area in AREAS:
        keras_value = keras_predict(model, area)
        tflite_value, input_info, output_info = tflite_predict(area)
        rows.append((area, keras_value, tflite_value, abs(keras_value - tflite_value)))
    save_result(image, AREAS[1], rows[1][2])

    with (OUT / "comparacion_resultados.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["area_cm2", "keras_g", "tflite_g", "diferencia_g"])
        writer.writerows([[a, f"{k:.6f}", f"{t:.6f}", f"{d:.8f}"] for a, k, t, d in rows])

    invalid_message = ""
    try:
        tflite_predict(99)
    except ValueError as error:
        invalid_message = str(error)
    (OUT / "evidencia_entrada_invalida.txt").write_text(
        f"Entrada probada: 99 cm2\nResultado: error controlado\nMensaje: {invalid_message}\n",
        encoding="utf-8"
    )

    keras_bytes = KERAS_PATH.stat().st_size
    tflite_bytes = TFLITE_PATH.stat().st_size
    variation = (tflite_bytes - keras_bytes) / keras_bytes * 100
    with (OUT / "resumen_ejecucion.txt").open("w", encoding="utf-8") as file:
        file.write(f"TensorFlow: {tf.__version__}\nOpenCV: {cv2.__version__}\n")
        file.write(f"Keras: {keras_bytes} bytes\nTFLite optimizado: {tflite_bytes} bytes\n")
        file.write(f"Variación de tamaño: {variation:.2f}%\n")
        file.write(f"Entrada TFLite: forma={input_info['shape'].tolist()}, tipo={input_info['dtype']}\n")
        file.write(f"Salida TFLite: forma={output_info['shape'].tolist()}, tipo={output_info['dtype']}\n")
        for area, keras_value, tflite_value, difference in rows:
            file.write(f"{area:.0f} cm2: Keras={keras_value:.6f} g; TFLite={tflite_value:.6f} g; diferencia={difference:.8f} g\n")
        file.write(f"Entrada inválida: {invalid_message}\n")

    print(f"Tarea 04 completada. Resultados en: {OUT}")


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print(f"Error: {error}", file=sys.stderr)
        raise
