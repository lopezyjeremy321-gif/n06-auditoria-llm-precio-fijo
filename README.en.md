# N6 · Fixed-price security and accuracy audit for LLM apps

An audit service for small SaaS teams with a chatbot or RAG assistant: **accuracy audit + prompt-injection hardening** in one package. Suite mapped to the OWASP Top 10 for LLM Applications 2025, accuracy with real user questions, AI Act Art. 50, a report with code fixes and a re-test. English and Spanish. Backed by the **PP3** case study (`pp03-auditoria-llm`).

Page: https://n06-auditoria-llm-precio-fijo.vercel.app/llm-audit/ · Español: https://n06-auditoria-llm-precio-fijo.vercel.app/es/auditoria-ia/
Article: https://n06-auditoria-llm-precio-fijo.vercel.app/blog/vulnrag-three-runs/

## What's inside
- **OWASP LLM Top 10 grid** in the header: tested by the suite or reviewed with documentation (LLM03, LLM04), and which ones the PP3 demo confirmed.
- **Scope builder**: 6 questions → tier (Basic US$1,500, Standard US$3,000, Complete US$5,000), price with extra apps and re-tests, timeline; opens an email with the scope.
- **EN/ES article** "I audited my own chatbot three times. The second time, my fix made it worse", with PP3's real numbers (a test checks they match).
- **Business kit** (`negocio/`): authorization and scope letter (rules of engagement), contract, intake questionnaire, report templates, platform copy, outreach drafts, CRM, Creem.

## Measured results (`verificacion/resultados.json`)
| Check | Result |
|---|---|
| Scope builder in the browser (2 apps, tools, multi-user RAG, 1 extra re-test) | Complete · US$8,500 · 18 business days · 2 re-tests = Python |
| Accessibility (axe, pages and articles EN/ES, light and dark) | 0 violations |
| Mobile 390 px, no horizontal scroll | yes |
| Tests | 8/8 OK |

Author: Jeremy López · Jeiperd Solutions · MIT License
