from flask import Blueprint, jsonify, request

from libraries import asistente

bp = Blueprint("chatbot", __name__)


# MODULO DE IA 2: asistente conversacional
@bp.route("/api/chatbot", methods=["POST"])
def chat():
    mensaje = (request.get_json(silent=True) or {}).get("mensaje", "").strip()
    if not mensaje:
        return jsonify({"respuesta": "Escribe una pregunta."})
    return jsonify({"respuesta": asistente.responder(mensaje)})
