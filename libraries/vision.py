"""Usa la CNN entrenada (libraries/entrenar.py) para revisar la foto de un reporte."""
import os

from config.config import Config

_modelo = None


def predecir(ruta):
    """Devuelve un texto con el resultado. Nunca rompe el reporte si falla la IA."""
    global _modelo
    if not os.path.exists(Config.MODEL_PATH):
        return "Sin analizar (modelo aún no entrenado)"
    try:
        import numpy as np
        import tensorflow as tf
        if _modelo is None:
            _modelo = tf.keras.models.load_model(Config.MODEL_PATH)
        img = tf.keras.utils.load_img(ruta, target_size=(224, 224))
        x = np.expand_dims(tf.keras.utils.img_to_array(img), 0)
        p = float(_modelo.predict(x, verbose=0)[0][0])  # probabilidad de "si_fuga"
    except Exception as e:
        print("Error en vision.predecir:", e)
        return "Sin analizar (error en el modelo)"
    if p >= 0.5:
        return f"Posible fuga ({p * 100:.0f}%)"
    return f"No parece fuga ({(1 - p) * 100:.0f}%)"
