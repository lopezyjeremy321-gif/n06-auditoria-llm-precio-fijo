# DECISIONES · N6

| Fecha | Decisión | Por qué |
|---|---|---|
| 2026-12-02 | Un solo mensaje: «auditoría de exactitud + blindaje contra la inyección», no «seguridad». | Lo pide el prompt: muchos fundadores no compran seguridad hasta que les pasa algo, pero todos sufren cuando su RAG responde mal. |
| 2026-12-02 | Precios: Básica 1.500, Estándar 3.000, Completa 5.000, nueva prueba 500, **+60 % por app adicional**, 50 % al firmar. **[inferencia]** | Los niveles son los del prompt («sin fuente: estimación a validar»). El +60 % por app y el pago 50/50 son propuesta mía; **Jeremy debe aprobarlos.** |
| 2026-12-02 | Cuadrícula OWASP con LLM03 (cadena de suministro) y LLM04 (envenenamiento) como «revisión con su documentación», no como prueba automática. | La suite de PP3 no los prueba; decir que sí sería falso. Se cubren con el cuestionario (preguntas 8 y 9). |
| 2026-12-02 | V05 aparece en LLM02 además de LLM08 (mapeo secundario documentado en `SECUNDARIOS`). | En PP3 V05 está en LLM08, pero también expone datos de otro cliente y un memo interno (LLM02); el código de PP3 lo marca «LLM08/LLM02». Un test exige que cualquier otro cruce coincida con PP3. |
| 2026-12-02 | El artículo cuenta las tres corridas de PP3, incluida la que empeoró, con cifras comprobadas por un test contra `resultados.json` de PP3. | Es el contenido más creíble que existe para vender una auditoría: muestra método, honestidad y que los guardarraíles también se auditan. |
| 2026-12-02 | El configurador abre un correo (mailto); la reserva y el pago van por Creem cuando Jeremy cree los productos. | Sin backend; CSP con `form-action 'none'`. |
| 2026-12-02 | Fuentes: Big Shoulders Display 700, Schibsted Grotesk 400/700, Red Hat Mono 400 (OFL-1.1, Fontsource 5.3 vía jsDelivr). | Combinación no usada en otros proyectos; permiso de descargas abiertas (2026-12-02). |

## 2026-12-02 · Precios aprobados y Creem

- **Precios aprobados por delegación**: Jeremy delegó la aprobación en el chat el 2026-12-02 («sé tú el juez»). Se aprueban los precios ya publicados; se revisan tras el primer cliente real con horas medidas.
- Productos creados en Creem (merchant of record, tienda Jeiperd, modo live, categoría fiscal «Digital goods or service»). Solo productos de precio fijo; lo que es «desde» o a medida sigue por presupuesto.
- Los productos «50% deposit» se cobran dos veces: al firmar y al entregar (el mismo enlace sirve para ambos pagos).
- La página muestra una sección «Contratar / Buy» generada por `scripts/creem.py` a partir de `negocio/creem-links.json`.

| Producto | Precio | Enlace de pago |
|---|---|---|
| LLM audit · Basic · 50% deposit | US$750 | https://www.creem.io/payment/prod_3fNDqxPu8TWveG87xKjHpF |
| LLM audit · Standard · 50% deposit | US$1,500 | https://www.creem.io/payment/prod_ShOjjUYU2Q0kVyGNjbf0S |
| LLM audit · Complete · 50% deposit | US$2,500 | https://www.creem.io/payment/prod_6EZdrKLMQNQRLxt0YoWa4M |
| LLM audit · extra re-test | US$500 | https://www.creem.io/payment/prod_DTJm23KI6EZpiDUXJMct6 |

