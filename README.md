# 💧 Agua Responsable

Plataforma web con IA para el uso responsable del agua y el reporte de fugas (Villahermosa, Tabasco).
Materia: Fundamentos de Inteligencia Artificial, UT Tabasco.

## Módulos de IA
1. **Visión computacional**: CNN (transfer learning, MobileNetV2) que revisa la foto de cada reporte. `libraries/entrenar.py` y `libraries/vision.py`
2. **Asistente conversacional**: `libraries/asistente.py` (LLM si hay API key, palabras clave si no)
3. **Mapa de calor**: Leaflet.heat alimentado por `/api/heatmap`. `controllers/mapa.py` y `views/mapa.html`

## Estructura (MVC, igual que IFAT)
```
app.py            arranca Flask (equivale a index.php)
config/           configuración
controllers/      rutas: auth, reportes, mapa, chatbot
models/           acceso a SQLite: usuario, reporte
helpers/          login/admin y guardado de fotos
libraries/        IA: vision, asistente, entrenar
views/            plantillas HTML
assets/           css y fotos subidas
database/         schema.sql
data/             dataset (no se sube a git)
```

## Cómo correrlo
```bash
python -m venv venv
venv\Scripts\activate            # Mac/Linux: source venv/bin/activate
pip install flask                # lo mínimo para ver la plataforma
python app.py                    # abre http://127.0.0.1:5000
```
Admin de prueba: `admin@agua.mx` / `admin123` (cámbiala). La primera vez se crean 30 reportes de ejemplo para ver el mapa.

## Entrenar la CNN (José)
```bash
pip install tensorflow pillow    # Python 3.11 o 3.12
```
1. Pon ~200 fotos en `data/si_fuga/` y ~200 en `data/no_fuga/` (calles, fachadas, paisajes, tuberías sin fuga).
2. `python libraries/entrenar.py` (imprime accuracy, precision, recall y F1, y guarda `libraries/modelo_fugas.keras`).
3. Reinicia la app: los reportes con foto ya se analizan solos.

## Chatbot con LLM (opcional)
```bash
pip install anthropic
set ANTHROPIC_API_KEY=tu_clave   # Mac/Linux: export ...
```
Sin clave funciona con respuestas por palabras clave.

## Reparto
- **Miguel**: `app.py`, `config/`, `controllers/`, `models/`, `database/`
- **Mariana**: `views/`, `assets/`
- **José**: `libraries/`, `data/`
