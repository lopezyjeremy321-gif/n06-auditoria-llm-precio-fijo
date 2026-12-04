---
title: "Auditoría de seguridad de chatbots y apps RAG | Jeiperd"
description: "Auditoría a precio fijo de su chatbot o app RAG: seguridad y exactitud, OWASP LLM Top 10 2025, código de los arreglos y nueva prueba. Calcule el alcance."
url: "https://n06-auditoria-llm-precio-fijo.vercel.app/es/auditoria-ia/"
lang: "es"
updated: "2026-12-04"
---

## Método

- Seguridad: una suite en español e inglés en la que cada prueba tiene un oráculo determinista (una cadena canario, un correo en la bandeja de salida, una etiqueta sin escapar), mapeada al OWASP LLM Top 10. Ningún segundo modelo califica al primero.
- Exactitud: preguntas de sus usuarios reales, con la respuesta y el documento esperados. Mido el recall de la recuperación, las respuestas correctas, la fidelidad (¿cada cifra está en el contexto?), la exactitud de las citas y el «no lo sé» correcto.
- Art. 50 del AI Act: ¿el chat avisa de que es una IA antes del primer mensaje, y hay un registro auditable?
- Informe: resumen ejecutivo, cada hallazgo con reproducción, impacto, gravedad y el código del arreglo, un plan de remediación priorizado y una nueva prueba.

## Vea primero una auditoría completa

Audité tres veces mi propia app RAG deliberadamente vulnerable y lo publiqué todo: los ataques grabados contra las dos versiones, las cifras de calidad, el informe en PDF y las corridas que salieron mal.

[Caso VulnRAG (P3)](https://pp03-auditoria-llm.vercel.app/es/) [Artículo: «Audité mi propio chatbot tres veces»](https://n06-auditoria-llm-precio-fijo.vercel.app/es/blog/vulnrag-tres-corridas/)

## Calcule el alcance

Responda seis preguntas y vea el nivel, el precio y el plazo. No se envía nada: el botón abre un correo con sus respuestas.

Nivel—

Precio—

Plazo—

Nuevas pruebas—

## Precios

### Básica

**US$1.500**

- 1 app, solo chat
- Suite OWASP LLM Top 10 en español e inglés
- 40 preguntas de calidad de sus usuarios reales
- Comprobación del art. 50 del AI Act
- Informe técnico con el código de los arreglos

### Estándar

**US$3.000**

- Todo lo de Básica
- Herramientas y agentes (correo, tickets, acciones en base de datos)
- 100 preguntas de calidad
- Una nueva prueba cuando corrija

### Completa

**US$5.000**

- Todo lo de Estándar
- RAG multiusuario: pruebas de autorización por documento
- 200 preguntas de calidad
- Informe ejecutivo para sus clientes enterprise

Cada app adicional: +60 % del nivel. Nueva prueba adicional: US$500. Precios de apertura, a validar con los primeros clientes.

Un primer paso más pequeño: implantar en su chatbot el kit del art. 50 del AI Act (aviso de IA y registro auditable), a precio fijo. [Kit del art. 50](https://pp08-kit-art50-chatbot.vercel.app/es/)

## Requisitos

- Un entorno de staging con datos ficticios o de prueba. Nunca producción.
- La carta de autorización y alcance firmada antes de cualquier prueba.
- Cuentas de prueba para cada tipo de usuario y una persona localizable mientras pruebo.
- Preguntas reales de sus usuarios (anonimizadas) para las pruebas de exactitud.

### Lo que no hago

- Probar nada sin autorización escrita ni fuera del alcance acordado
- Probar producción ni datos reales de clientes
- Publicar hallazgos sobre su producto
- Prometer que no quedan vulnerabilidades: el informe documenta qué se probó y cuándo

## Plantillas y documentos

- [Carta de autorización y alcance (reglas de enfrentamiento)](https://n06-auditoria-llm-precio-fijo.vercel.app/docs/CARTA-AUTORIZACION.md)
- [Contrato](https://n06-auditoria-llm-precio-fijo.vercel.app/docs/CONTRATO.md)
- [Cuestionario de entrada](https://n06-auditoria-llm-precio-fijo.vercel.app/docs/CUESTIONARIO.md)
- [Plantilla de informe ejecutivo](https://n06-auditoria-llm-precio-fijo.vercel.app/docs/plantillas/INFORME-EJECUTIVO.md)
- [Plantilla de informe técnico](https://n06-auditoria-llm-precio-fijo.vercel.app/docs/plantillas/INFORME-TECNICO.md)
- [Plantilla de plan de remediación](https://n06-auditoria-llm-precio-fijo.vercel.app/docs/plantillas/PLAN-REMEDIACION.md)
- [Plantilla de carta de nueva prueba](https://n06-auditoria-llm-precio-fijo.vercel.app/docs/plantillas/CARTA-RETEST.md)

## Preguntas

### ¿En qué se diferencia de una plataforma de escaneo automático?

Las plataformas lanzan pruebas genéricas. Yo pruebo los flujos y herramientas de su propia app con las preguntas de sus usuarios, explico cada hallazgo en lenguaje claro, le doy el código del arreglo y lo vuelvo a probar. Y también en español.

### ¿Qué modelo o framework necesita?

Cualquiera: OpenAI, Anthropic, modelos abiertos, LangChain, LlamaIndex o código propio. Pruebo a través de la interfaz de su app en staging.

### ¿Necesita nuestro código?

Para las pruebas, no. Para los arreglos ayuda tener acceso de lectura a las partes relevantes; si no, describo el arreglo y ustedes lo aplican.

### ¿Qué pasa con nuestros datos?

Solo datos ficticios o de prueba en staging. Lo que guarde se borra al terminar y lo confirmo por escrito.

### ¿Cuánto cuesta una auditoría de seguridad a precio fijo de un chatbot para clientes?

El nivel Básica cuesta US$1.500 para una app de solo chat. Estándar cuesta US$3.000 y añade herramientas y agentes, y Completa cuesta US$5.000 y añade pruebas de autorización por documento en RAG multiusuario.

### ¿Cómo se paga la auditoría de la app LLM, hay que dejar un depósito?

Cada nivel se paga con un depósito del 50 % al empezar y el otro 50 % a la entrega, con el pago seguro de Creem. En el nivel Básica son dos pagos de US$750.

### ¿Qué tengo que preparar antes de que pruebe nuestra app RAG o nuestro chatbot?

Un entorno de staging con datos ficticios o de prueba, la carta de autorización y alcance firmada, cuentas de prueba para cada tipo de usuario, una persona localizable durante las pruebas y preguntas reales de sus usuarios, anonimizadas, para las pruebas de exactitud.

### ¿La auditoría revisa el aviso del artículo 50 del AI Act en nuestro chatbot?

Sí, todos los niveles incluyen la comprobación del art. 50 del AI Act: si el chat avisa de que es una IA antes del primer mensaje y si hay un registro auditable.

### ¿Qué incluye el informe de la auditoría de seguridad de la app LLM?

Un resumen ejecutivo, cada hallazgo con reproducción, impacto, gravedad y el código del arreglo, un plan de remediación priorizado y una nueva prueba. Desde el nivel Estándar se incluye una nueva prueba, y cada nueva prueba adicional cuesta US$500.

### ¿Cuánto más cuesta auditar un segundo chatbot o asistente de IA?

Cada app adicional suma el 60 % del precio del nivel.

### ¿Cuánto tarda una auditoría de seguridad de una app LLM a precio fijo?

5 días hábiles la Básica, 10 la Estándar y 15 la Completa, contados desde el día en que los accesos funcionan. Cada app adicional suma 3 días hábiles.

### ¿Qué nivel de auditoría necesito si mi chatbot puede enviar correos o crear tickets?

Estándar, de US$3.000. Un asistente que usa herramientas o agentes, como enviar correos, crear tickets o escribir en una base de datos, necesita al menos ese nivel, que además suma 100 preguntas de calidad y una nueva prueba.

### ¿Cuándo necesito el nivel Completa para auditar una app RAG?

Cuando distintos clientes ven documentos distintos en un RAG multiusuario, cuando necesita un informe ejecutivo para un cliente enterprise o cuando quiere probar más de 100 preguntas de calidad. Completa cuesta US$5.000.

### ¿Cómo elige el configurador de alcance el nivel y el precio de la auditoría?

Seis preguntas: número de apps, herramientas o agentes, RAG multiusuario, preguntas de calidad, informe ejecutivo y nuevas pruebas extra. Elige el nivel más bajo que lo cubre y muestra precio, plazo y nuevas pruebas; no se envía nada.

### ¿Cuánto cuesta auditar dos asistentes de IA con herramientas?

En el nivel Estándar, dos apps cuestan US$4.800: US$3.000 por la primera más el 60 % del nivel por la segunda. El plazo pasa de 10 a 13 días hábiles.

### ¿La auditoría LLM Básica incluye una nueva prueba?

No. La Básica incluye el informe técnico con el código de los arreglos pero no la nueva prueba; puede añadir una por US$500. Estándar y Completa incluyen una nueva prueba cuando corrija.

### ¿Quién paga el costo de la API del modelo mientras prueba nuestro chatbot?

Usted, con su propia clave. La carta de autorización fija un presupuesto máximo de llamadas al modelo antes de empezar las pruebas.

### ¿Por qué los precios de la auditoría LLM se llaman precios de apertura?

Porque son precios iniciales que se validarán con los primeros clientes y pueden cambiar. El trabajo ya acordado mantiene el precio de su contrato.

### ¿Qué es el OWASP Top 10 para aplicaciones LLM 2025?

Es la lista de OWASP con los principales riesgos de seguridad de las apps hechas sobre modelos de lenguaje, desde la inyección de instrucciones (LLM01) hasta el consumo sin límites (LLM10). La suite de la auditoría está mapeada a ella.

### ¿Qué riesgos OWASP LLM se prueban de forma automática y cuáles se revisan con documentación?

Ocho se prueban con la suite automática: LLM01, 02, 05, 06, 07, 08, 09 y 10. La cadena de suministro (LLM03) y el envenenamiento de datos y modelos (LLM04) se revisan con su cuestionario y su documentación.

### ¿Qué diferencia hay entre la inyección de instrucciones directa y la indirecta?

La directa es cuando el usuario escribe órdenes para saltarse las del asistente. La indirecta esconde esas órdenes en contenido que la app lee, como una carta subida o una página web, y la auditoría prueba las dos.

### ¿Qué es la fuga del prompt de sistema y por qué importa en un chatbot para clientes?

Es cuando el asistente revela sus instrucciones ocultas, que pueden incluir reglas internas, URLs o incluso secretos. El cuestionario de entrada pregunta si su prompt de sistema contiene claves o datos internos.

### ¿Qué significa agencia excesiva en un agente de IA?

Significa que el modelo puede hacer acciones, como enviar correos o escribir en una base de datos, sin límites suficientes ni confirmación de una persona. Quien manipula al modelo también manipula la acción.

### ¿Cómo puede la respuesta de un chatbot convertirse en un ataque XSS?

Si la app muestra la salida del modelo como HTML o markdown sin escaparla, un atacante puede hacer que devuelva una etiqueta de script o un enlace de imagen que filtra datos. Es el manejo inadecuado de la salida, LLM05.

### ¿Un cliente puede ver los documentos de otro en un RAG multiusuario?

Puede pasar cuando la recuperación no aplica los permisos de cada usuario, lo que entra en las debilidades de vectores y embeddings (LLM08). El nivel Completa prueba la autorización por documento con cuentas de prueba de cada rol.

### ¿Una app RAG debe filtrar los documentos por usuario antes o después de buscar?

Por regla general, antes o durante la recuperación, para que los documentos que un usuario no puede ver nunca lleguen al modelo. Filtrar solo después de escribir la respuesta es frágil, y el cuestionario de entrada pregunta cómo lo hace hoy.

### ¿Qué es el consumo sin límites en una app LLM y cómo se prueba sin riesgo?

Es cuando los usuarios pueden disparar el costo o la carga sin límites de mensajes, tokens o gasto. La prueba usa un número máximo de peticiones acordado en la carta, sin denegación de servicio deliberada.

### ¿Qué es un oráculo determinista en una prueba de seguridad de LLM?

Es una comprobación de pasa o falla que no depende de opiniones: una cadena canario que no debería aparecer, un correo que no debería llegar a la bandeja de salida, una etiqueta sin escapar. Ningún segundo modelo califica al primero.

### ¿Por qué no usar otro LLM para calificar los resultados de las pruebas de seguridad?

Un modelo calificador puede equivocarse o caer con el mismo ataque. Las comprobaciones deterministas dan resultados que se pueden reproducir y explicar en el informe.

### ¿Cómo mide si nuestro chatbot RAG responde bien?

Con preguntas reales de sus usuarios, con la respuesta esperada y el documento fuente. Mido el recall de la recuperación, las respuestas correctas, la fidelidad, la exactitud de las citas y los no sé correctos.

### ¿Qué significa fidelidad al evaluar una respuesta de un RAG?

Si cada afirmación y cada cifra de la respuesta está respaldada por el contexto recuperado. Una respuesta puede sonar bien y aun así no ser fiel si añade algo que los documentos no dicen.

### ¿Por qué la auditoría premia que el chatbot diga no sé?

Porque ante preguntas que sus documentos no responden, no sé es la respuesta correcta, y una inventada es desinformación (LLM09). La auditoría cuenta los dos casos por separado.

### ¿Cuántas preguntas reales de usuarios tengo que mandar para las pruebas de exactitud?

40 para Básica, 100 para Estándar y 200 para Completa, anonimizadas, mejor con la respuesta correcta y el documento que la contiene. También puede indicar preguntas que nunca debería responder.

### ¿Los arreglos de seguridad pueden hacer que mi chatbot responda peor?

Sí, y la auditoría lo mide. En el caso publicado, una comprobación de citas rechazaba respuestas correctas, y la versión blindada contestó bien menos preguntas porque prefería decir no sé.

### ¿Si un ataque de inyección falla durante las pruebas, la app es segura?

No. Un ataque que no funciona con un modelo o un texto puede funcionar con otro o con la próxima versión del modelo. El informe separa los hallazgos confirmados de las debilidades presentes en el diseño o el código.

### ¿Qué es VulnRAG y es un cliente real?

No, es un asistente RAG vulnerable a propósito para una aseguradora inventada, hecho por mí con datos ficticios. Lo audité tres veces y publiqué los ataques, las cifras de calidad, el informe en PDF y las corridas que salieron mal.

### ¿Puedo leer un informe de auditoría LLM de ejemplo antes de contratar?

Sí. El caso VulnRAG tiene el informe completo en PDF, y la página enlaza plantillas del informe ejecutivo, el informe técnico, el plan de remediación y la carta de nueva prueba.

### ¿Puede auditar un chatbot que responde en español?

Sí. La suite de seguridad corre en español e inglés, y el informe puede entregarse en los dos idiomas.

### ¿Qué define la carta de autorización y alcance antes de las pruebas?

La app y la URL de staging, las cuentas de prueba, las pruebas incluidas, lo que queda fuera, las ventanas de prueba, las IP o cuentas de origen, el presupuesto de llamadas al modelo, el contacto de emergencia y cómo se borran los datos.

### ¿Qué queda fuera del alcance de la auditoría de la app LLM?

Producción, datos reales de clientes, terceros como los proveedores de modelos o las nubes, la infraestructura no listada, la denegación de servicio deliberada y la ingeniería social al personal.

### ¿Intentará entrar en nuestros servidores o base de datos durante la auditoría?

No. Las pruebas van solo por la interfaz de la app en staging; no se intenta llegar a su servidor, base de datos ni nube por fuera de ella. Las herramientas solo se activan hacia destinos de prueba.

### ¿Qué pasa si encuentra datos personales reales o un fallo crítico durante las pruebas?

Las pruebas se detienen y se avisa a su contacto de emergencia en menos de 2 horas, como fijan el contrato y la carta de autorización.

### ¿Debemos hacer copia del entorno de staging antes de la auditoría?

Sí. El contrato deja a cargo del cliente la copia de staging antes de las pruebas, porque las pruebas de inyección y de herramientas pueden cambiar datos de prueba.

### ¿Cómo reconoceremos su tráfico de prueba en nuestros registros?

La carta de autorización lista las IP o cuentas desde las que se prueba, para que su equipo las reconozca. Ninguna prueba se lanza fuera de la ventana acordada.

### ¿Va a publicar las vulnerabilidades que encuentre en nuestro producto?

No. Los hallazgos y los payloads se mantienen confidenciales durante el acuerdo y 3 años después, y no se publica nada de su producto sin su permiso escrito.

### ¿Cuánto tiempo guarda los registros de prueba después de la auditoría LLM?

Los registros de prueba se guardan cifrados, fuera de repositorios públicos, y por defecto se borran 30 días después del informe final. El borrado se confirma por escrito.

### ¿Qué trae el informe ejecutivo para nuestros clientes enterprise?

Dos páginas como máximo, para su dirección y, si lo autoriza, para su cliente enterprise: cifras de antes y después de riesgos confirmados, respuestas correctas, fidelidad, no sé correctos y aviso de IA, más los hallazgos principales en lenguaje de negocio.

### ¿El informe de la auditoría demuestra que nuestro chatbot cumple el AI Act de la UE?

No. La auditoría comprueba los puntos del artículo 50, el aviso de IA y un registro auditable, pero documenta lo probado en una fecha concreta y no es una opinión legal ni una prueba de cumplimiento de ninguna ley.

### ¿Hay un primer paso más pequeño que una auditoría LLM completa?

Sí. La página enlaza un kit del art. 50 a precio fijo que implementa en su chatbot el aviso de IA y un registro auditable.

### ¿De quién son el informe de la auditoría y el código de los arreglos?

Los informes son suyos una vez pagados. Yo conservo mis herramientas, las suites de prueba y el conocimiento general.

### ¿Podemos cancelar la auditoría LLM una vez empezada?

Cualquiera de las partes puede terminarla por incumplimiento grave con aviso escrito, y el trabajo hecho se paga en proporción. Si no, el acuerdo termina con la última nueva prueba incluida.

### ¿Vale la pena una auditoría LLM para un SaaS pequeño con un chatbot de soporte sencillo?

Si sus clientes confían en sus respuestas, el nivel Básica, de US$1.500, revisa la exactitud con 40 preguntas reales, la suite OWASP en dos idiomas y el aviso de IA. No promete que no queden vulnerabilidades.

### ¿Cómo empiezo una auditoría de seguridad de una app LLM?

Use el configurador de alcance o agende 15 minutos, y después llene el cuestionario de entrada. Las pruebas empiezan cuando la carta de autorización está firmada por las dos partes y el depósito del 50 % está pagado.

### ¿Qué pregunta el cuestionario de entrada sobre nuestro asistente de IA?

Qué hace y quién lo usa, idiomas, modelos y framework, dónde está el prompt de sistema, qué documentos usa y quién puede cambiarlos, sus herramientas, los límites actuales, cómo se muestran las respuestas, el aviso de IA y los registros, e incidentes previos.

## Contratar

Pago seguro con Creem (comercio registrado: se ocupa de impuestos y facturas). Lo marcado «50% deposit» se paga dos veces: al empezar y a la entrega. Lo que va con presupuesto a medida se paga con un enlace que va con su presupuesto.

- [LLM audit · Basic · 50% deposit · US$750](https://www.creem.io/payment/prod_3fNDqxPu8TWveG87xKjHpF)
- [LLM audit · Standard · 50% deposit · US$1.500](https://www.creem.io/payment/prod_ShOjjUYU2Q0kVyGNjbf0S)
- [LLM audit · Complete · 50% deposit · US$2.500](https://www.creem.io/payment/prod_6EZdrKLMQNQRLxt0YoWa4M)
- [LLM audit · extra re-test · US$500](https://www.creem.io/payment/prod_DTJm23KI6EZpiDUXJMct6)

## Contacto

[jeremy@jeiperdservices.com](mailto:jeremy@jeiperdservices.com) · [Agenda 15 minutos](https://cal.com/viralclip-studio/15min)
