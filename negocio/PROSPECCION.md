# Prospección (BORRADORES: nada se envía sin la aprobación de Jeremy)

## A quién
- CTOs y fundadores técnicos de **SaaS pequeños (5–50 personas)** con un chatbot o asistente RAG **en producción** que **venden a empresas grandes** (señales públicas: página de «Security» o «Trust», logos enterprise, SOC 2 en curso, ofertas de empleo de «AI engineer»).
- Entrada más pequeña: SaaS europeos con chatbot **sin aviso de IA** visible (art. 50 del AI Act, desde el 2 de agosto de 2026) → ofrecer primero el kit del art. 50 a precio fijo (`pp08-kit-art50-chatbot`), y después la auditoría.

## Reglas
- **Nunca probar el producto del prospecto**: ni un mensaje de inyección, ni «a ver qué pasa». Personalizar solo con lo que dice su web pública (qué hace el asistente, a quién vende).
- Se puede decir que su chat no muestra aviso de IA **si se ve a simple vista** al abrirlo como cualquier visitante, sin escribirle nada.
- CAN-SPAM (EE. UU.): asunto honesto, dirección postal, baja con «no». UE: interés legítimo B2B, identificación clara, baja sencilla.
- Mensaje central: no «seguridad» en abstracto, sino **exactitud + blindaje**: «¿responde bien a sus clientes y nadie puede convencerlo de filtrar datos?».

## Correo · CTO de SaaS que vende a enterprise
**Asunto:** {{producto}}'s assistant and your next enterprise security questionnaire
> Hi {{nombre}}, I saw {{producto}} has an AI assistant that {{lo_que_hace}}, and that you sell to companies like {{logo}}. Their security questionnaires now ask about prompt injection and data leaks between users.
> I do fixed-price audits of LLM apps in staging: an OWASP LLM Top 10 suite, accuracy on your real users' questions, code fixes and a re-test. You can see a full public example on my own deliberately vulnerable app, including the run where my own fix made things worse: {{url_p3}}
> If useful, a 15-minute scoping call. If not, reply "no" and I won't write again. — Jeremy López · Jeiperd Solutions · Calle María Teresa Mirabal, Santo Domingo Este 11802, República Dominicana

## Correo · SaaS europeo sin aviso de IA (entrada por el art. 50)
**Asunto:** {{producto}}: AI notice before the first message (AI Act Art. 50)
> Hi {{nombre}}, when I open {{producto}}'s chat as a visitor, I don't see a notice that it's an AI before the first message. Article 50 of the AI Act applies from 2 August 2026. I implement the notice and an auditable log at a fixed price, with an open-source kit: {{url_kit}}. Not legal advice. Reply "no" and I won't follow up.

## LinkedIn (nota de conexión, ≤300 caracteres)
> Hi {{nombre}} — I audit LLM apps (accuracy + prompt injection, OWASP LLM Top 10) at a fixed price, in EN/ES. Wrote up how I audited my own chatbot three times: {{url_blog}}

## Seguimiento y KPI
Un solo recordatorio a los 7 días. `CRM.csv`. KPI a 60 días: 5 conversaciones y 1 auditoría pagada; si no, revisar oferta.
