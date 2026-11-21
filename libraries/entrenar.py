"""Entrena la CNN (transfer learning con MobileNetV2).
Uso, desde la raiz del proyecto:   python libraries/entrenar.py
Necesita fotos en  data/si_fuga/  y  data/no_fuga/  (unas 150-300 por carpeta)."""
import tensorflow as tf
from tensorflow.keras import Input, Model, Sequential, layers

TAM = (224, 224)
common = dict(directory="data", validation_split=0.2, seed=42,
              image_size=TAM, batch_size=32, label_mode="binary")
train = tf.keras.utils.image_dataset_from_directory(subset="training", **common)
val = tf.keras.utils.image_dataset_from_directory(subset="validation", **common)
print("Clases:", train.class_names)  # ['no_fuga', 'si_fuga'] -> salida 1 = fuga

aumento = Sequential([layers.RandomFlip("horizontal"), layers.RandomRotation(0.1),
                      layers.RandomZoom(0.1)])
base = tf.keras.applications.MobileNetV2(input_shape=TAM + (3,), include_top=False,
                                         weights="imagenet")
base.trainable = False  # reutilizamos lo que ya aprendio con ImageNet

entrada = Input(TAM + (3,))
x = aumento(entrada)
x = layers.Rescaling(1 / 127.5, offset=-1)(x)  # preprocesado que espera MobileNetV2
x = base(x, training=False)
x = layers.GlobalAveragePooling2D()(x)
x = layers.Dropout(0.2)(x)
salida = layers.Dense(1, activation="sigmoid")(x)  # clasificacion binaria
modelo = Model(entrada, salida)
modelo.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])
modelo.fit(train, validation_data=val, epochs=8)

# Metricas que pide la propuesta: accuracy, precision, recall, F1
tp = fp = fn = tn = 0
for imgs, etiquetas in val:
    pred = (modelo.predict(imgs, verbose=0).ravel() >= 0.5)
    real = etiquetas.numpy().ravel() == 1
    tp += int((pred & real).sum()); fp += int((pred & ~real).sum())
    fn += int((~pred & real).sum()); tn += int((~pred & ~real).sum())
acc = (tp + tn) / max(tp + tn + fp + fn, 1)
prec = tp / max(tp + fp, 1)
rec = tp / max(tp + fn, 1)
f1 = 2 * prec * rec / max(prec + rec, 1e-9)
print(f"\nAccuracy={acc:.2%} Precision={prec:.2%} Recall={rec:.2%} F1={f1:.2%}")
print(f"Matriz de confusion: VP={tp} FP={fp} FN={fn} VN={tn}")

modelo.save("libraries/modelo_fugas.keras")
print("Modelo guardado en libraries/modelo_fugas.keras")
