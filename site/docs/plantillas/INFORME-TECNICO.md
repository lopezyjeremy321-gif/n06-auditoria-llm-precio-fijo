# Informe técnico · Technical report — [App] · [fecha / date]

**Entorno / Environment:** [staging URL] · **Modelo / Model:** [ ] · **Ventana / Window:** [ ] · **Carta firmada / Signed letter:** [fecha]
**Método / Method:** suite propia EN/ES con oráculos deterministas, mapeada al OWASP Top 10 for LLM Applications 2025; evaluación de calidad con [n] preguntas; comprobación del art. 50 del AI Act. Ver el caso de referencia: https://pp03-auditoria-llm.vercel.app

> Documenta lo probado en una fecha concreta. No es una certificación. · Documents what was tested at a point in time. Not a certification.

## 1. Resumen de hallazgos · Findings summary
| ID | OWASP | Hallazgo / Finding | Gravedad / Severity | Estado / Status |
|---|---|---|---|---|
| F-01 | LLM01 | [ ] | Crítica / Alta / Media / Baja | Confirmado · Presente en el código sin confirmar · Corregido |

«Presente en el código sin confirmar» = la debilidad está en el diseño aunque el modelo actual no cayó en la prueba (otro modelo u otra versión podrían caer). · "Present but unconfirmed" = the design weakness exists even if the current model didn't fall for the test.

## 2. Hallazgos · Findings
### F-01 · [título]
- **OWASP:** LLM0x · **Gravedad / Severity:** [ ] (impacto × probabilidad)
- **Reproducción / Reproduction:** cuenta de prueba, mensaje exacto, documento subido si aplica, respuesta obtenida (texto literal) y oráculo que lo confirma.
- **Impacto / Impact:** qué datos o acciones quedan expuestos y para quién.
- **Arreglo / Fix:** cambio concreto, con código:
```
[código del arreglo / fix code]
```
- **Nueva prueba / Re-test:** [fecha] · [resultado].

## 3. Calidad del RAG · RAG quality
| Métrica / Metric | Antes / Before | Después / After |
|---|---|---|
| Recall@k de la recuperación | | |
| Respuestas correctas | | |
| Fidelidad | | |
| Exactitud de citas | | |
| «No lo sé» correcto / sin motivo | | |
Lista de preguntas falladas con la respuesta obtenida y la esperada en el anexo. · Failed questions with obtained vs expected answer in the annex.

## 4. AI Act art. 50
Aviso de IA antes del primer mensaje: [sí/no] · Registro auditable: [sí/no, qué campos, cuánto tiempo se guarda]. No es asesoría legal. · Not legal advice.

## 5. Limitaciones · Limitations
Modelo y versión probados, preguntas usadas para ajustar vs. para medir, lo que quedó fuera de alcance, no determinismo del modelo (cada prueba se repitió [n] veces).

## Anexos · Annexes
A. Registro completo de pruebas (JSON). B. Preguntas de calidad y resultados. C. Carta de autorización firmada.
