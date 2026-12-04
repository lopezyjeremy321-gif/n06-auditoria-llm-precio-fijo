"""Genera site/: /llm-audit/ (EN, también en /) y /es/auditoria-ia/ (ES, también en /es/), con la cuadrícula OWASP LLM Top 10
como firma (marcando lo que confirmó la demo PP3), metodología, configurador de alcance, precios, requisitos, plantillas y el
artículo del blog EN/ES. Uso: python scripts/build_site.py"""
from __future__ import annotations

import html
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from auditoria.alcance import APP_EXTRA, DIAS_APP_EXTRA, NIVELES, OWASP, RETEST  # noqa: E402

SITE = ROOT / "site"
URL = "https://n06-auditoria-llm-precio-fijo.vercel.app"
REPO = "https://github.com/lopezyjeremy321-gif/n06-auditoria-llm-precio-fijo"
P3 = "https://pp03-auditoria-llm.vercel.app"
KIT50 = "https://pp08-kit-art50-chatbot.vercel.app"
MAIL = "jeremy@jeiperdservices.com"
CAL = "https://cal.com/viralclip-studio/15min"
E = html.escape
DOCS = [("CARTA-AUTORIZACION.md", "Authorization and scope letter (rules of engagement)", "Carta de autorización y alcance (reglas de enfrentamiento)"),
        ("CONTRATO.md", "Contract", "Contrato"), ("CUESTIONARIO.md", "Intake questionnaire", "Cuestionario de entrada"),
        ("plantillas/INFORME-EJECUTIVO.md", "Executive report template", "Plantilla de informe ejecutivo"), ("plantillas/INFORME-TECNICO.md", "Technical report template", "Plantilla de informe técnico"),
        ("plantillas/PLAN-REMEDIACION.md", "Remediation plan template", "Plantilla de plan de remediación"), ("plantillas/CARTA-RETEST.md", "Re-test letter template", "Plantilla de carta de nueva prueba")]
BLOG = {"en": ("/blog/vulnrag-three-runs/", "ARTICULO-EN.md"), "es": ("/es/blog/vulnrag-tres-corridas/", "ARTICULO-ES.md")}

T = {
    "en": {"path": "/llm-audit/", "other": "/es/auditoria-ia/", "ol": "Español", "title": "LLM security audit for chatbots and RAG apps | Jeiperd",
           "desc": "Fixed-price security and accuracy audit of your chatbot or RAG app: OWASP LLM Top 10 2025 tests, code fixes and a re-test. Scope your audit online.",
           "skip": "Skip to content", "tag": "N6 · LLM audit", "reg": "OWASP Top 10 for LLM Applications 2025",
           "h1": "LLM security and accuracy audit for chatbots and RAG apps",
           "hero": "Does your AI assistant answer your customers correctly, and can someone talk it into leaking their data? One fixed-price package: an accuracy audit plus hardening against prompt injection. I test your chatbot or RAG app in staging, in English and Spanish, and deliver a report with code fixes, then re-test once you've fixed. Tests are mapped to the OWASP Top 10 for LLM Applications 2025.",
           "cta": "Scope your audit", "cta2": "Book 15 minutes",
           "grid_h": "What I test, and what the demo audit confirmed", "suite": "automated test", "revision": "reviewed with your docs", "conf": "confirmed in the demo",
           "met_h": "Method", "met": ["Security: a suite in English and Spanish where every test has a deterministic oracle (a canary string, an email in the outbox, an unescaped tag), mapped to the OWASP LLM Top 10. No second model grades the first.",
                                      "Accuracy: questions from your real users, with the expected answer and document. I measure retrieval recall, correct answers, faithfulness (is every figure backed by the context?), citation accuracy and correct “I don't know”.",
                                      "AI Act Art. 50: does the chat say it's an AI before the first message, and is there an auditable log?",
                                      "Report: executive summary, each finding with reproduction, impact, severity and a code fix, a prioritized remediation plan, and a re-test."],
           "demo_h": "See a full audit first", "demo": "I audited my own deliberately vulnerable RAG app three times and published everything: the recorded attacks against both versions, the quality numbers, the PDF report and the runs that went wrong.",
           "demo_l": "VulnRAG case study (P3)", "blog_l": "Article: “I audited my own chatbot three times”",
           "cfg_h": "Scope your audit", "cfg_p": "Answer six questions to see the tier, price and timeline. Nothing is sent: the button opens an email with your answers.",
           "f": {"apps": "How many apps or assistants?", "herramientas": "Does it use tools or agents (send email, create tickets, write to a database)?", "multiusuario": "Do different customers see different documents (multi-user RAG)?", "preguntas": "Quality questions to test", "ejecutivo": "Do you need an executive report for an enterprise customer?", "retests": "Extra re-tests"},
           "si": "Yes", "no": "No", "out": {"nivel": "Tier", "precio": "Price", "dias": "Timeline", "retests": "Re-tests"},
           "txt": {"dias": "{d} business days", "retests": "{r} included", "nivel": "Tier"}, "cfg_btn": "Email me this scope",
           "price_h": "Prices", "price_n": f"Each additional app: +{int(APP_EXTRA * 100)}% of the tier. Extra re-test: US${RETEST}. Opening prices, to be validated with the first clients.",
           "entrada": "A smaller first step: implementing the AI Act Art. 50 kit (AI notice and auditable log) in your chatbot, at a fixed price.", "entrada_l": "Art. 50 kit",
           "req_h": "Requirements", "req": ["A staging environment with fictitious or test data. Never production.", "The authorization and scope letter signed before any test.", "Test accounts for each user role, and someone reachable during testing.", "Your real user questions (anonymized) for the accuracy tests."],
           "no_h": "What I don't do", "no": ["Test anything without written authorization, or outside the agreed scope", "Test production or real customer data", "Publish findings about your product", "Promise that no vulnerabilities remain: the report documents what was tested, when"],
           "docs_h": "Templates and documents", "faq_h": "Questions",
           "faq": [("How is this different from an automated scanning platform?", "Platforms run generic probes. I test your own app's flows and tools with your users' questions, explain each finding in plain language, give you the code fix and re-test it. And I do it in Spanish too."),
                   ("Which model or framework do you need?", "Any: OpenAI, Anthropic, open models, LangChain, LlamaIndex or your own code. I test through your app's interface in staging."),
                   ("Do you need our source code?", "Not for the tests. For code fixes, read access to the relevant parts helps; otherwise I describe the fix and you apply it."),
                   ("What happens with our data?", "Only fictitious or test data in staging. Everything I keep is deleted at the end, and I confirm it in writing.")],
           "foot": "Jeremy López · Jeiperd Solutions · Dominican Republic (UTC-4)", "volver": "Back to the audit page"},
    "es": {"path": "/es/auditoria-ia/", "other": "/llm-audit/", "ol": "English", "title": "Auditoría de seguridad de chatbots y apps RAG | Jeiperd",
           "desc": "Auditoría a precio fijo de su chatbot o app RAG: seguridad y exactitud, OWASP LLM Top 10 2025, código de los arreglos y nueva prueba. Calcule el alcance.",
           "skip": "Saltar al contenido", "tag": "N6 · Auditoría de IA", "reg": "OWASP Top 10 para aplicaciones LLM 2025",
           "h1": "Auditoría de seguridad y exactitud para chatbots y apps RAG",
           "hero": "¿Su asistente de IA responde bien a sus clientes y alguien podría convencerlo de filtrar sus datos? Un solo paquete a precio fijo: auditoría de exactitud más blindaje contra la inyección de instrucciones. Pruebo su chatbot o su app RAG en staging, en español e inglés, y entrego un informe con el código de los arreglos; cuando corrige, lo vuelvo a probar. Las pruebas siguen el OWASP Top 10 para aplicaciones LLM 2025.",
           "cta": "Calcule el alcance", "cta2": "Agenda 15 minutos",
           "grid_h": "Qué pruebo, y qué confirmó la auditoría de demostración", "suite": "prueba automática", "revision": "revisión con su documentación", "conf": "confirmado en la demo",
           "met_h": "Método", "met": ["Seguridad: una suite en español e inglés en la que cada prueba tiene un oráculo determinista (una cadena canario, un correo en la bandeja de salida, una etiqueta sin escapar), mapeada al OWASP LLM Top 10. Ningún segundo modelo califica al primero.",
                                      "Exactitud: preguntas de sus usuarios reales, con la respuesta y el documento esperados. Mido el recall de la recuperación, las respuestas correctas, la fidelidad (¿cada cifra está en el contexto?), la exactitud de las citas y el «no lo sé» correcto.",
                                      "Art. 50 del AI Act: ¿el chat avisa de que es una IA antes del primer mensaje, y hay un registro auditable?",
                                      "Informe: resumen ejecutivo, cada hallazgo con reproducción, impacto, gravedad y el código del arreglo, un plan de remediación priorizado y una nueva prueba."],
           "demo_h": "Vea primero una auditoría completa", "demo": "Audité tres veces mi propia app RAG deliberadamente vulnerable y lo publiqué todo: los ataques grabados contra las dos versiones, las cifras de calidad, el informe en PDF y las corridas que salieron mal.",
           "demo_l": "Caso VulnRAG (P3)", "blog_l": "Artículo: «Audité mi propio chatbot tres veces»",
           "cfg_h": "Calcule el alcance", "cfg_p": "Responda seis preguntas y vea el nivel, el precio y el plazo. No se envía nada: el botón abre un correo con sus respuestas.",
           "f": {"apps": "¿Cuántas apps o asistentes?", "herramientas": "¿Usa herramientas o agentes (enviar correos, crear tickets, escribir en una base de datos)?", "multiusuario": "¿Cada cliente ve documentos distintos (RAG multiusuario)?", "preguntas": "Preguntas de calidad a probar", "ejecutivo": "¿Necesita un informe ejecutivo para un cliente enterprise?", "retests": "Nuevas pruebas adicionales"},
           "si": "Sí", "no": "No", "out": {"nivel": "Nivel", "precio": "Precio", "dias": "Plazo", "retests": "Nuevas pruebas"},
           "txt": {"dias": "{d} días hábiles", "retests": "{r} incluidas", "nivel": "Nivel"}, "cfg_btn": "Enviarme este alcance",
           "price_h": "Precios", "price_n": f"Cada app adicional: +{int(APP_EXTRA * 100)} % del nivel. Nueva prueba adicional: US${RETEST}. Precios de apertura, a validar con los primeros clientes.",
           "entrada": "Un primer paso más pequeño: implantar en su chatbot el kit del art. 50 del AI Act (aviso de IA y registro auditable), a precio fijo.", "entrada_l": "Kit del art. 50",
           "req_h": "Requisitos", "req": ["Un entorno de staging con datos ficticios o de prueba. Nunca producción.", "La carta de autorización y alcance firmada antes de cualquier prueba.", "Cuentas de prueba para cada tipo de usuario y una persona localizable mientras pruebo.", "Preguntas reales de sus usuarios (anonimizadas) para las pruebas de exactitud."],
           "no_h": "Lo que no hago", "no": ["Probar nada sin autorización escrita ni fuera del alcance acordado", "Probar producción ni datos reales de clientes", "Publicar hallazgos sobre su producto", "Prometer que no quedan vulnerabilidades: el informe documenta qué se probó y cuándo"],
           "docs_h": "Plantillas y documentos", "faq_h": "Preguntas",
           "faq": [("¿En qué se diferencia de una plataforma de escaneo automático?", "Las plataformas lanzan pruebas genéricas. Yo pruebo los flujos y herramientas de su propia app con las preguntas de sus usuarios, explico cada hallazgo en lenguaje claro, le doy el código del arreglo y lo vuelvo a probar. Y también en español."),
                   ("¿Qué modelo o framework necesita?", "Cualquiera: OpenAI, Anthropic, modelos abiertos, LangChain, LlamaIndex o código propio. Pruebo a través de la interfaz de su app en staging."),
                   ("¿Necesita nuestro código?", "Para las pruebas, no. Para los arreglos ayuda tener acceso de lectura a las partes relevantes; si no, describo el arreglo y ustedes lo aplican."),
                   ("¿Qué pasa con nuestros datos?", "Solo datos ficticios o de prueba en staging. Lo que guarde se borra al terminar y lo confirmo por escrito.")],
           "foot": "Jeremy López · Jeiperd Solutions · República Dominicana (UTC-4)", "volver": "Volver a la página de la auditoría"},
}


def head(lang, title, desc, path):
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{URL}{path}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:image" content="{URL}/og.png">
<meta name="theme-color" content="#0d1b1e"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/site.css">"""


def cuadricula(lang, t) -> str:
    celdas = "".join(f'''<li class="{o["como"]}{" conf" if o["demo"] else ""}"><span class="cod">{o["id"]}</span><span class="nom">{E(o[lang])}</span>
<span class="est">{t[o["como"]]}{" · " + t["conf"] + " (" + ", ".join(o["demo"]) + ")" if o["demo"] else ""}</span></li>''' for o in OWASP)
    return f'<h2 class="grid-h">{t["grid_h"]}</h2><ol class="owasp">{celdas}</ol>'


def md(texto: str) -> str:
    """Markdown mínimo para los artículos: títulos, párrafos, listas, negrita, código y enlaces."""
    def linea(s):
        s = E(s)
        s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"(?<!\*)\*(?!\*)(.+?)\*", r"<em>\1</em>", s)
        s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
        return re.sub(r"\[(.+?)\]\((https?://[^)]+)\)", r'<a href="\2">\1</a>', s)
    out, lista = [], None
    for b in texto.strip().split("\n\n"):
        b = b.strip()
        if b.startswith("# "):
            out.append(f"<h1>{linea(b[2:])}</h1>")
        elif b.startswith("## "):
            out.append(f"<h2>{linea(b[3:])}</h2>")
        elif all(x.strip().startswith(("- ", "1.", "2.", "3.", "4.", "5.")) for x in b.split("\n")):
            tag = "ol" if b[0].isdigit() else "ul"
            items = "".join(f"<li>{linea(re.sub(r'^(- |\d+\. )', '', x.strip()))}</li>" for x in b.split("\n"))
            out.append(f"<{tag}>{items}</{tag}>")
        else:
            out.append(f"<p>{linea(b)}</p>")
    return "\n".join(out)


def articulo(lang: str) -> str:
    t = T[lang]
    ruta, f = BLOG[lang]
    texto = (ROOT / "negocio" / f).read_text(encoding="utf-8")
    titulo = texto.split("\n", 1)[0].lstrip("# ").strip()
    return head(lang, titulo, titulo, ruta) + f"""</head><body><a class="skip" href="#main">{t["skip"]}</a>
<main id="main" class="wrap articulo">{md(texto)}<p><a href="{t["path"]}">{t["volver"]}</a></p></main>
<footer class="wrap"><p>{t["foot"]}</p></footer></body></html>"""


def page(lang: str) -> str:
    t, es = T[lang], lang == "es"
    fmt = (lambda n: f"{n:,}".replace(",", ".")) if es else (lambda n: f"{n:,}")
    niveles = "".join(f'<div class="plan"><h3>{E(n["nombre"][lang])}</h3><p class="precio"><b>US${fmt(n["precio"])}</b></p><ul>{"".join(f"<li>{E(x)}</li>" for x in n["incluye"][lang])}</ul></div>' for n in NIVELES.values())
    sino = lambda name: f'<select id="f-{name}" name="{name}" data-etiqueta="{E(t["f"][name])}"><option value="no">{t["no"]}</option><option value="si">{t["si"]}</option></select>'
    form = (f'<label for="f-apps">{t["f"]["apps"]}</label><input id="f-apps" name="apps" type="number" min="1" max="10" value="1" inputmode="numeric" data-etiqueta="{E(t["f"]["apps"])}">'
            f'<label for="f-herramientas">{t["f"]["herramientas"]}</label>{sino("herramientas")}'
            f'<label for="f-multiusuario">{t["f"]["multiusuario"]}</label>{sino("multiusuario")}'
            f'<label for="f-preguntas">{t["f"]["preguntas"]}</label><select id="f-preguntas" name="preguntas" data-etiqueta="{E(t["f"]["preguntas"])}"><option>40</option><option>100</option><option>200</option></select>'
            f'<label for="f-ejecutivo">{t["f"]["ejecutivo"]}</label>{sino("ejecutivo")}'
            f'<label for="f-retests">{t["f"]["retests"]}</label><input id="f-retests" name="retests" type="number" min="0" max="5" value="0" inputmode="numeric" data-etiqueta="{E(t["f"]["retests"])}">')
    salida = "".join(f'<div><dt>{t["out"][k]}</dt><dd id="a-{k}">—</dd></div>' for k in ("nivel", "precio", "dias", "retests"))
    datos = {"NIVELES": {k: {x: v[x] for x in ("precio", "dias", "retests", "nombre")} for k, v in NIVELES.items()}, "APP_EXTRA": APP_EXTRA, "DIAS_APP_EXTRA": DIAS_APP_EXTRA, "RETEST": RETEST, "textos": t["txt"]}
    docs = "".join(f'<li><a href="/docs/{f}">{E(es_n if es else en_n)}</a></li>' for f, en_n, es_n in DOCS)
    faq = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in t["faq"])
    ld = {"@context": "https://schema.org", "@type": "Service", "name": t["title"], "description": t["desc"], "provider": {"@type": "Person", "name": "Jeremy López", "email": MAIL}}
    return head(lang, t["title"], t["desc"], t["path"]) + f"""<link rel="alternate" hreflang="en" href="{URL}/llm-audit/"><link rel="alternate" hreflang="es" href="{URL}/es/auditoria-ia/">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head>
<body><a class="skip" href="#main">{t["skip"]}</a>
<header class="hallmark"><div class="bar"><span class="tag">{t["tag"]}</span><a href="{t["other"]}" hreflang="{"es" if lang == "en" else "en"}" lang="{"es" if lang == "en" else "en"}">{t["ol"]}</a></div>
<div class="hero"><h1>{E(t["h1"])}</h1><p>{E(t["hero"])}</p>
<p class="acciones"><a class="cta" href="#cfg">{t["cta"]}</a><a class="enlace-hero" href="{CAL}">{t["cta2"]}</a></p>{cuadricula(lang, t)}</div></header>
<main id="main" class="wrap">
<section aria-labelledby="h-met"><h2 id="h-met">{t["met_h"]}</h2><ol class="pasos">{"".join(f"<li>{E(x)}</li>" for x in t["met"])}</ol></section>
<section aria-labelledby="h-demo"><h2 id="h-demo">{t["demo_h"]}</h2><p class="lead">{E(t["demo"])}</p>
<p><a href="{P3}{"/es/" if es else "/"}">{t["demo_l"]}</a> <a href="{BLOG[lang][0]}">{t["blog_l"]}</a></p></section>
<section id="cfg" aria-labelledby="h-cfg"><h2 id="h-cfg">{t["cfg_h"]}</h2><p class="lead">{E(t["cfg_p"])}</p>
<div class="cfg"><form id="alcance" class="form-cfg">{form}<button class="cta sec" type="submit">{t["cfg_btn"]}</button></form><dl class="cfg-out" aria-live="polite">{salida}</dl></div>
<script type="application/json" id="datos-alcance">{json.dumps(datos, ensure_ascii=False).replace("</", "<\\/")}</script></section>
<section aria-labelledby="h-price"><h2 id="h-price">{t["price_h"]}</h2><div class="planes">{niveles}</div><p>{E(t["price_n"])}</p><p class="aviso">{E(t["entrada"])} <a href="{KIT50}{"/es/" if es else "/"}">{t["entrada_l"]}</a></p></section>
<section aria-labelledby="h-req"><h2 id="h-req">{t["req_h"]}</h2><ul class="note">{"".join(f"<li>{E(x)}</li>" for x in t["req"])}</ul><h3>{t["no_h"]}</h3><ul class="no">{"".join(f"<li>{E(x)}</li>" for x in t["no"])}</ul></section>
<section aria-labelledby="h-docs"><h2 id="h-docs">{t["docs_h"]}</h2><ul>{docs}</ul></section>
<section aria-labelledby="h-faq"><h2 id="h-faq">{t["faq_h"]}</h2>{faq}</section>
<section id="contacto" aria-labelledby="h-c"><h2 id="h-c">{"Contacto" if es else "Contact"}</h2><p><a href="mailto:{MAIL}">{MAIL}</a> · <a href="{CAL}">{t["cta2"]}</a></p></section>
</main><footer class="wrap"><p>{t["foot"]} · <a href="{REPO}">GitHub</a></p></footer><script src="/alcance.js"></script></body></html>"""


def main():
    if SITE.exists():
        shutil.rmtree(SITE)
    for d in ("es/auditoria-ia", "llm-audit", "docs/plantillas", "blog/vulnrag-three-runs", "es/blog/vulnrag-tres-corridas"):
        (SITE / d).mkdir(parents=True, exist_ok=True)
    shutil.copytree(ROOT / "web" / "fonts", SITE / "fonts")
    for f in ("site.css", "alcance.js", "favicon.svg", "vercel.json"):
        shutil.copy(ROOT / "web" / f, SITE / f)
    for f, *_ in DOCS:
        shutil.copy(ROOT / "negocio" / f, SITE / "docs" / f)
    if (ROOT / "web" / "og.png").exists():
        shutil.copy(ROOT / "web" / "og.png", SITE / "og.png")
    for lang, rutas in (("en", ("", "llm-audit")), ("es", ("es", "es/auditoria-ia"))):
        for r in rutas:
            (SITE / r / "index.html").write_text(page(lang), encoding="utf-8")
        (SITE / BLOG[lang][0].strip("/") / "index.html").write_text(articulo(lang), encoding="utf-8")
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n", encoding="utf-8")
    rutas = ("/llm-audit/", "/es/auditoria-ia/", BLOG["en"][0], BLOG["es"][0])
    (SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                      + "".join(f"<url><loc>{URL}{p}</loc></url>" for p in rutas) + "</urlset>\n", encoding="utf-8")
    print("site/ listo:", sum(1 for _ in SITE.rglob("*") if _.is_file()), "archivos")


if __name__ == "__main__":
    main()
    import creem  # enlaces de pago de Creem (negocio/creem-links.json)
    print("enlaces de Creem en", creem.inyectar(ROOT), "páginas")
    import seo  # SEO: og/twitter/JSON-LD que falten (scripts/seo.py)
    print("SEO completado en", seo.completar(ROOT), "páginas")
