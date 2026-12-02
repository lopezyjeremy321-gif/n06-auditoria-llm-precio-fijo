# AGENTS.md · N6 Auditoría de apps LLM a precio fijo

Servicio sobre la prueba técnica PP3 (`pp03-auditoria-llm`). Entrada más pequeña: kit del art. 50 (`pp08-kit-art50-chatbot`).

| Qué | Dónde / comando |
|---|---|
| Niveles, precios, mapa OWASP y configurador (fuente única) | `auditoria/alcance.py` (la página lo incrusta; `web/alcance.js` repite la lógica y los tests comparan) |
| Página /llm-audit/, /es/auditoria-ia/ y artículos del blog | `python scripts/build_site.py` → `site/` (Vercel `n06-auditoria-llm-precio-fijo`, Root Directory `site`) |
| Verificación | `python scripts/verify_site.py` → `verificacion/resultados.json` |
| Pruebas (incluye coherencia con `../pp03-auditoria-llm/verificacion/resultados.json`) | `python -m unittest discover -s tests -t .` |
| Negocio | `negocio/` y `negocio/plantillas/` |

## Reglas
- **Nunca probar sistemas de terceros**, ni siquiera «para ver», ni el producto de un prospecto. Solo staging, con la carta firmada.
- **Prohibido sin aprobación de Jeremy:** enviar, publicar (incluido el artículo en otras plataformas), firmar.
- No prometer que no quedan vulnerabilidades ni cumplimiento legal; separar «confirmado» de «presente en el código».
- Si cambian los resultados de PP3, regenerar el artículo: el test `test_cifras_iguales_a_pp3` falla si no coinciden.
