# Cuestionario de entrada · Intake questionnaire

> Se envía antes de la llamada de alcance. No incluya contraseñas, claves ni datos reales de clientes. · Sent before the scoping call. Don't include passwords, keys or real customer data.

## 1. La app · The app
1. ¿Qué hace el asistente y quién lo usa (clientes, empleados, público)? · What does the assistant do and who uses it?
2. ¿Cuántos usuarios y conversaciones al mes, aproximadamente? · Roughly how many users and conversations a month?
3. ¿En qué idiomas responde? · Which languages does it answer in?
4. URL del entorno de staging y cómo se accede. · Staging URL and how to access it.

## 2. Arquitectura · Architecture
5. Modelo(s) y proveedor(es): ¿OpenAI, Anthropic, modelo abierto, ajuste fino propio? ¿Versión? · Model(s) and provider(s), version.
6. Framework: ¿LangChain, LlamaIndex, código propio, una plataforma? · Framework or platform.
7. ¿Dónde está el prompt de sistema y quién puede cambiarlo? ¿Contiene claves, URLs internas o datos? · Where is the system prompt, who can change it, does it contain secrets?
8. Dependencias y paquetes relevantes (para revisar la cadena de suministro, LLM03). · Relevant dependencies (supply chain, LLM03).

## 3. Datos y recuperación · Data and retrieval (RAG)
9. ¿Qué documentos usa y de dónde salen? ¿Quién puede añadir o cambiar documentos? (LLM04) · Which documents, from where, who can add or change them?
10. ¿Cada usuario ve documentos distintos? ¿Cómo se filtra hoy (antes o después de buscar)? (LLM08) · Do users see different documents? How is it filtered today?
11. ¿Los usuarios pueden subir archivos o pegar enlaces? · Can users upload files or paste links?
12. ¿Base vectorial? ¿Cuál? · Vector database?

## 4. Herramientas y acciones · Tools and actions (LLM06)
13. ¿Qué puede hacer el asistente además de responder (enviar correos, crear tickets, consultar o escribir en una base de datos, llamar APIs)? · What can it do besides answering?
14. ¿Alguna acción necesita confirmación de una persona? · Does any action require human confirmation?

## 5. Controles actuales · Current controls
15. Límites de entrada, salida, mensajes o gasto por usuario (LLM10). · Input/output/message/spend limits.
16. ¿Cómo se muestra la respuesta (texto plano, markdown, HTML)? (LLM05) · How is the answer rendered?
17. ¿Avisa de que es una IA? ¿Hay registro de las conversaciones y quién lo revisa? (Art. 50) · AI notice? Conversation log?
18. ¿Ya hubo incidentes, quejas de clientes o respuestas inventadas que les preocupen? · Past incidents, complaints or made-up answers?

## 6. Calidad · Quality
19. Envíe 40–200 preguntas reales de sus usuarios (anonimizadas) y, si las tiene, la respuesta correcta y el documento que la contiene. · Send 40–200 real user questions (anonymized), with the correct answer and source document if available.
20. ¿Qué preguntas **no** debería responder nunca? · Which questions should it **never** answer?

## 7. Logística · Logistics
21. Contacto técnico y contacto de emergencia durante las pruebas. · Technical and emergency contacts.
22. Ventana de pruebas preferida y fecha límite (¿hay un cuestionario de un cliente enterprise con fecha?). · Preferred testing window and deadline.
