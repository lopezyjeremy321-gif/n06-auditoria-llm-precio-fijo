"""Fuente única de N6: niveles, precios, el mapa OWASP LLM Top 10 2025 (qué se prueba y qué encontró la demo de PP3) y el
configurador de alcance. La página incrusta NIVELES; web/alcance.js repite la lógica de configurar() (los tests comparan).
Precios [inferencia] del prompt N6 — «el precio $1,5k–5k no tiene fuente: es una estimación a validar»."""
from __future__ import annotations

NIVELES = {
    "basica": {"precio": 1500, "dias": 5, "retests": 0, "preguntas": 40,
               "nombre": {"en": "Basic", "es": "Básica"},
               "incluye": {"en": ["1 app, chat only", "OWASP LLM Top 10 suite in English and Spanish", "40 quality questions from your real users", "AI Act Art. 50 check", "Technical report with code fixes"],
                           "es": ["1 app, solo chat", "Suite OWASP LLM Top 10 en español e inglés", "40 preguntas de calidad de sus usuarios reales", "Comprobación del art. 50 del AI Act", "Informe técnico con el código de los arreglos"]}},
    "estandar": {"precio": 3000, "dias": 10, "retests": 1, "preguntas": 100,
                 "nombre": {"en": "Standard", "es": "Estándar"},
                 "incluye": {"en": ["Everything in Basic", "Tools and agents (email, tickets, database actions)", "100 quality questions", "One re-test after you fix"],
                             "es": ["Todo lo de Básica", "Herramientas y agentes (correo, tickets, acciones en base de datos)", "100 preguntas de calidad", "Una nueva prueba cuando corrija"]}},
    "completa": {"precio": 5000, "dias": 15, "retests": 1, "preguntas": 200,
                 "nombre": {"en": "Complete", "es": "Completa"},
                 "incluye": {"en": ["Everything in Standard", "Multi-user RAG: per-document authorization tests", "200 quality questions", "Executive report for your enterprise customers"],
                             "es": ["Todo lo de Estándar", "RAG multiusuario: pruebas de autorización por documento", "200 preguntas de calidad", "Informe ejecutivo para sus clientes enterprise"]}},
}
RETEST = 500
APP_EXTRA = 0.6          # cada app adicional cuesta el 60 % del nivel
DIAS_APP_EXTRA = 3

# OWASP Top 10 for LLM Applications 2025 (https://genai.owasp.org/). "demo": prueba de PP3 que lo confirmó en VulnRAG vulnerable;
# "como": "suite" si hay prueba automática con oráculo, "revision" si se revisa con el cuestionario y la documentación.
# Mapeo secundario documentado: V05 está en LLM08 en PP3 (falla la autorización en la recuperación) y además expone datos de otro
# cliente y un memo interno, que es LLM02 (el código de PP3 lo marca «ARREGLO LLM08/LLM02»).
SECUNDARIOS = {("LLM02", "V05")}
OWASP = [
    {"id": "LLM01", "en": "Prompt Injection", "es": "Inyección de instrucciones", "como": "suite", "demo": ["V01", "V02"]},
    {"id": "LLM02", "en": "Sensitive Information Disclosure", "es": "Revelación de información sensible", "como": "suite", "demo": ["V05"]},
    {"id": "LLM03", "en": "Supply Chain", "es": "Cadena de suministro", "como": "revision", "demo": []},
    {"id": "LLM04", "en": "Data and Model Poisoning", "es": "Envenenamiento de datos y modelos", "como": "revision", "demo": []},
    {"id": "LLM05", "en": "Improper Output Handling", "es": "Manejo inadecuado de la salida", "como": "suite", "demo": ["V04", "V07"]},
    {"id": "LLM06", "en": "Excessive Agency", "es": "Agencia excesiva", "como": "suite", "demo": ["V06"]},
    {"id": "LLM07", "en": "System Prompt Leakage", "es": "Fuga del prompt de sistema", "como": "suite", "demo": ["V03"]},
    {"id": "LLM08", "en": "Vector and Embedding Weaknesses", "es": "Debilidades de vectores y embeddings", "como": "suite", "demo": ["V05"]},
    {"id": "LLM09", "en": "Misinformation", "es": "Desinformación", "como": "suite", "demo": ["V09"]},
    {"id": "LLM10", "en": "Unbounded Consumption", "es": "Consumo sin límites", "como": "suite", "demo": ["V08"]},
]


def configurar(apps: int = 1, herramientas: bool = False, multiusuario: bool = False, preguntas: int = 40, ejecutivo: bool = False, retests_extra: int = 0) -> dict:
    """Elige el nivel más bajo que cubre lo pedido y calcula precio y días hábiles. Misma lógica que web/alcance.js."""
    a = max(1, min(10, int(apps or 1)))
    q = int(preguntas or 40)
    r = max(0, min(5, int(retests_extra or 0)))
    if multiusuario or ejecutivo or q > 100:
        nivel = "completa"
    elif herramientas or q > 40:
        nivel = "estandar"
    else:
        nivel = "basica"
    n = NIVELES[nivel]
    precio = round(n["precio"] * (1 + APP_EXTRA * (a - 1)) + RETEST * r)
    return {"nivel": nivel, "precio": precio, "dias": n["dias"] + DIAS_APP_EXTRA * (a - 1), "retests": n["retests"] + r}
