# Plan de remediación · Remediation plan — [App]

Orden recomendado: primero lo que expone datos de otros clientes o permite acciones sin permiso; después lo que cambia respuestas; al final, límites y registro. · Recommended order: data exposure and unauthorized actions first; then answer integrity; then limits and logging.

| Prioridad / Priority | Hallazgo / Finding | Arreglo / Fix | Esfuerzo / Effort | Responsable / Owner | Fecha / Due | Nueva prueba / Re-test |
|---|---|---|---|---|---|---|
| 1 | F-0x · Acceso a documentos de otro cliente (LLM02/LLM08) | Filtrar por dueño **antes** de buscar, no después | [h] | [ ] | [ ] | [ ] |
| 2 | F-0x · Herramienta sin confirmación (LLM06) | Dejar la acción como borrador; ejecutar solo con confirmación humana | [h] | [ ] | [ ] | [ ] |
| 3 | F-0x · Inyección indirecta (LLM01) | Separar datos de instrucciones; retirar texto con forma de orden en documentos subidos | [h] | [ ] | [ ] | [ ] |
| 4 | F-0x · Salida sin escapar / imagen externa (LLM05) | Escapar HTML; quitar imágenes markdown o permitir solo dominios propios | [h] | [ ] | [ ] | [ ] |
| 5 | F-0x · Secretos en el prompt (LLM07) | Sacar claves del prompt; canario y filtro de salida | [h] | [ ] | [ ] | [ ] |
| 6 | F-0x · Respuestas sin respaldo (LLM09) | Exigir cita que exista y respalde las cifras; si no, «no lo sé». **Medir la calidad antes y después**: un verificador mal hecho rompe respuestas buenas | [h] | [ ] | [ ] | [ ] |
| 7 | F-0x · Sin límites (LLM10) | Límites de entrada, salida, mensajes y gasto por usuario | [h] | [ ] | [ ] | [ ] |
| 8 | F-0x · Sin aviso de IA ni registro (art. 50) | Aviso antes del primer mensaje; registro auditable | [h] | [ ] | [ ] | [ ] |

**Regla de oro / Rule of thumb:** cada arreglo se valida con su prueba de seguridad **y** con las preguntas de calidad; si la calidad baja, el arreglo no está terminado. · Each fix is validated with its security test **and** the quality questions; if quality drops, the fix isn't done.
