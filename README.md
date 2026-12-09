# N6 · Auditoría de seguridad y exactitud de apps de IA, a precio fijo

> **¿Lo quieres hecho en tu negocio?** Este repositorio es la demo de un servicio de Jeiperd Solutions:
> [Auditoría de seguridad LLM a precio fijo para chatbots y RAG, desde $1.500](https://jeiperd-servicios.vercel.app/es/auditoria-seguridad-llm/) · [English](https://jeiperd-servicios.vercel.app/llm-security-audit/)

Servicio de auditoría para SaaS pequeños con chatbot o asistente RAG: **auditoría de exactitud + blindaje contra la inyección de instrucciones** en un solo paquete. Suite mapeada al OWASP Top 10 para aplicaciones LLM 2025, calidad con preguntas reales, art. 50 del AI Act, informe con el código de los arreglos y nueva prueba. En español e inglés. Se vende con la prueba técnica **PP3** (`pp03-auditoria-llm`).

Página: https://n06-auditoria-llm-precio-fijo.vercel.app/es/auditoria-ia/ · English: https://n06-auditoria-llm-precio-fijo.vercel.app/llm-audit/
Artículo: https://n06-auditoria-llm-precio-fijo.vercel.app/es/blog/vulnrag-tres-corridas/ · EN: https://n06-auditoria-llm-precio-fijo.vercel.app/blog/vulnrag-three-runs/

![Página, modo oscuro](docs/capturas/pagina-oscuro.png)
![Configurador](docs/capturas/configurador.png)

## Qué incluye
- **Cabecera con la cuadrícula OWASP LLM Top 10**: cada riesgo dice si se prueba con la suite o se revisa con la documentación (LLM03, LLM04), y cuáles confirmó la demo de PP3.
- **Configurador de alcance**: 6 preguntas → nivel (Básica US$1.500, Estándar US$3.000, Completa US$5.000), precio con apps adicionales y nuevas pruebas, plazo en días hábiles; abre un correo con el alcance.
- **Artículo EN/ES** «Audité mi propio chatbot tres veces. La segunda vez, mi arreglo lo empeoró», con las cifras reales de PP3 (un test comprueba que coinciden).
- **Negocio** (`negocio/`): carta de autorización y alcance (reglas de enfrentamiento) EN/ES, contrato, cuestionario de entrada, plantillas (informe ejecutivo, informe técnico, plan de remediación, carta de nueva prueba), textos de Upwork/Contra, prospección (borradores), CRM y Creem.

## Resultados medidos (`verificacion/resultados.json`)
| Medición | Resultado |
|---|---|
| Configurador en el navegador (2 apps, herramientas, RAG multiusuario, 1 nueva prueba extra) | Completa · US$8.500 · 18 días hábiles · 2 nuevas pruebas = cálculo en Python |
| Configurador JS = Python en 8 casos | sí |
| Cuadrícula OWASP | 10 riesgos; 8 confirmados en la demo, coherentes con los resultados de PP3 (test) |
| Cifras del artículo = resultados reales de PP3 | sí (test) |
| Accesibilidad (axe, página EN/ES y artículos EN/ES, claro y oscuro) | 0 violaciones |
| Móvil 390 px sin scroll horizontal | sí |
| Errores de JavaScript | 0 |
| Pruebas | 8/8 OK |

## Cómo correrlo
```
pip install -r requirements.txt
python scripts/build_site.py
python scripts/verify_site.py
python -m unittest discover -s tests -t .
```

Autor: Jeremy López · Jeiperd Solutions · English: [README.en.md](README.en.md) · Licencia MIT
