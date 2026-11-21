"""Asistente sobre el cuidado del agua.
- Si existe la variable ANTHROPIC_API_KEY y la libreria 'anthropic', usa un LLM.
- Si no, responde con palabras clave (siempre funciona, sirve de respaldo)."""
import os

SYSTEM = ("Eres el asistente de 'Agua Responsable', plataforma de Villahermosa, Tabasco. "
          "Solo respondes sobre ahorro de agua, detección de fugas, captación de agua de lluvia "
          "y cómo usar la plataforma (registrarse, reportar una fuga con foto y ubicación, "
          "consultar el estado del reporte). Responde en español, claro y en máximo 5 oraciones. "
          "Si preguntan otra cosa, di amablemente que solo puedes ayudar con esos temas.")

RESPUESTAS = [
    (["ahorrar", "ahorro", "consumo", "reducir"],
     "Cierra la llave al lavarte los dientes, ducha de 5 minutos, usa cubeta en vez de manguera, "
     "lava ropa con carga completa y reutiliza el agua de enjuague para el escusado o las plantas."),
    (["lluvia", "pluvial", "captación", "captacion", "captar"],
     "La captación pluvial recoge el agua de lluvia del techo con canaletas y la guarda en un tanque. "
     "En Tabasco llueve mucho: sirve para regar, lavar y limpiar. Para beber necesita filtrado y cloración."),
    (["fuga", "gotea", "goteo", "detectar"],
     "Para detectar una fuga en casa cierra todas las llaves y revisa el medidor: si sigue avanzando, hay fuga. "
     "Echa colorante en el tanque del escusado: si el color baja sin jalar, está goteando."),
    (["reportar", "reporte", "denunciar", "registrar"],
     "Inicia sesión, entra a 'Reportar fuga', describe el problema, sube una foto y marca la ubicación en el mapa. "
     "Después puedes ver el estado en 'Mis reportes': pendiente, en revisión o atendido."),
    (["estado", "seguimiento", "atendido"],
     "En 'Mis reportes' ves el estado de cada reporte: Pendiente, En revisión o Atendido."),
]


def responder(mensaje):
    if os.environ.get("ANTHROPIC_API_KEY"):
        try:
            import anthropic
            r = anthropic.Anthropic().messages.create(
                model="claude-haiku-5-5", max_tokens=300, system=SYSTEM,
                messages=[{"role": "user", "content": mensaje}])
            return r.content[0].text
        except Exception as e:
            print("LLM no disponible, uso respaldo:", e)
    m = mensaje.lower()
    for claves, texto in RESPUESTAS:
        if any(c in m for c in claves):
            return texto
    return ("Puedo ayudarte con: cómo ahorrar agua, detectar fugas, captación de lluvia "
            "y cómo hacer un reporte. ¿Sobre cuál quieres saber?")
