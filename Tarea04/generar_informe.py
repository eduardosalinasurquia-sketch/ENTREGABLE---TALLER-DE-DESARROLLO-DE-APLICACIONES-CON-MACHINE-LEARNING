from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak

OUT = Path(__file__).resolve().parent
pdf = OUT / "Informe_HT04.pdf"
styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="Small", parent=styles["BodyText"], fontSize=9, leading=12))
styles["Title"].textColor = colors.HexColor("#17479E")
styles["Heading1"].textColor = colors.HexColor("#17479E")

doc = SimpleDocTemplate(str(pdf), pagesize=A4, rightMargin=1.8*cm, leftMargin=1.8*cm,
                        topMargin=1.6*cm, bottomMargin=1.6*cm)
story = []
story += [Paragraph("Informe técnico - Tarea de Aprendizaje 04 / HT-04", styles["Title"]),
          Paragraph("Visión artificial e IA en dispositivos de bajo consumo", styles["Heading2"]),
          Spacer(1, 8),
          Paragraph("Estudiante: ____________________________________", styles["BodyText"]),
          Paragraph("Proyecto: EcoSort AI | Curso: Taller de Desarrollo de Aplicaciones con Machine Learning", styles["BodyText"]),
          Spacer(1, 12)]

story += [Paragraph("1. Problema y objetivo", styles["Heading1"]),
          Paragraph("EcoSort AI debe operar localmente con recursos computacionales limitados. En esta tarea se procesa una imagen de papel con OpenCV, se recibe manualmente el área en cm² y se estima su peso en gramos mediante un modelo TensorFlow Lite. El objetivo es demostrar una inferencia local reproducible y proponer un despliegue en el borde.", styles["BodyText"]),
          Paragraph("El área se ingresa manualmente; la imagen no detecta dimensiones automáticamente. La estimación usa el supuesto de papel de 80 g/m² y no reemplaza una balanza certificada.", styles["BodyText"]),
          Spacer(1, 8),
          Paragraph("2. Recursos y procedimiento", styles["Heading1"]),
          Paragraph("Se reutilizó el modelo peso_papel.keras de la práctica anterior y una imagen de papel del conjunto del proyecto. OpenCV generó una copia original, una imagen redimensionada a 640 x 480 píxeles y una versión en escala de grises. El modelo Keras se convirtió con TFLiteConverter y tf.lite.Optimize.DEFAULT. Después se ejecutó tf.lite.Interpreter con allocate_tensors, set_tensor, invoke y get_tensor.", styles["BodyText"]),
          Spacer(1, 8),
          Paragraph("3. Resultados", styles["Heading1"])]

data = [["Área (cm²)", "Keras (g)", "TFLite (g)", "Diferencia (g)"],
        ["200", "1.566184", "1.566184", "0.00000000"],
        ["500", "3.980766", "3.980766", "0.00000000"],
        ["900", "7.200207", "7.200207", "0.00000000"]]
table = Table(data, colWidths=[3.5*cm, 3.5*cm, 3.5*cm, 4*cm])
table.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,0), colors.HexColor("#17479E")),
                           ("TEXTCOLOR", (0,0), (-1,0), colors.white), ("GRID", (0,0), (-1,-1), .4, colors.grey),
                           ("ALIGN", (0,0), (-1,-1), "CENTER"), ("BACKGROUND", (0,1), (-1,-1), colors.HexColor("#EAF0F8")),
                           ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"), ("FONTSIZE", (0,0), (-1,-1), 9)]))
story += [table, Spacer(1, 8),
          Paragraph("El modelo Keras ocupa 17,009 bytes y el modelo TFLite optimizado ocupa 1,140 bytes. La variación es de -93.30 %, por lo que el archivo TFLite resulta adecuado para inferencia local. La forma de entrada es [1, 1] y el tipo de dato es float32.", styles["BodyText"]),
          Paragraph("La entrada inválida 99 cm² fue rechazada con el mensaje: El área debe estar entre 100 y 1000 cm².", styles["BodyText"]),
          Spacer(1, 8),
          Paragraph("4. Arquitectura y despliegue", styles["Heading1"]),
          Paragraph("Cámara o imagen + área manual → procesamiento local con OpenCV → inferencia TensorFlow Lite → peso estimado en gramos", styles["BodyText"]),
          Paragraph("TinyML consiste en ejecutar modelos pequeños en dispositivos con memoria, energía y capacidad de cómputo limitadas. Edge Computing procesa los datos cerca de la fuente, mientras que Fog Computing incorpora una capa local intermedia que puede coordinar varios dispositivos.", styles["BodyText"]),
          Paragraph("Arduino Nano 33 BLE Sense ofrece bajo consumo y sensores integrados, pero tiene restricciones de memoria y procesamiento; sería apropiado para una versión reducida del modelo y adquisición simple. Raspberry Pi dispone de más memoria y CPU, por lo que puede ejecutar OpenCV, manejar la cámara y realizar la inferencia TFLite con mayor facilidad, aunque con mayor consumo.", styles["BodyText"]),
          Spacer(1, 8),
          Paragraph("5. Conclusiones", styles["Heading1"]),
          Paragraph("La aplicación procesó la imagen y ejecutó el modelo TFLite localmente. Las predicciones Keras y TFLite coincidieron en los tres casos probados. La optimización redujo considerablemente el tamaño del modelo y la validación evitó áreas fuera del rango establecido. La implementación física es opcional y queda planteada como propuesta técnica.", styles["BodyText"]),
          Spacer(1, 8),
          Paragraph("Declaración: los datos del modelo provienen de la práctica anterior; se declara cualquier dato simulado según corresponda. Se utilizó asistencia de IA como apoyo para organizar y revisar el código y la documentación.", styles["Small"])]

doc.build(story)
print(pdf)
