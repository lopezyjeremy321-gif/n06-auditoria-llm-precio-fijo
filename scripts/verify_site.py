"""Verificación de N6: axe (WCAG 2.2 AA + buenas prácticas) en EN, ES y los dos artículos, claro y oscuro; móvil sin scroll
horizontal; el configurador usado de verdad (se cambian respuestas y se lee nivel, precio y plazo); la cuadrícula OWASP con 10
celdas y las confirmadas en la demo; documentos servidos. Salida: verificacion/sitio.json y verificacion/resultados.json"""
import functools
import json
import re
import subprocess
import sys
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from axe_playwright_python.sync_playwright import Axe
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from auditoria.alcance import OWASP, configurar  # noqa: E402

TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa", "best-practice"]
PAGINAS = ("/llm-audit/", "/es/auditoria-ia/", "/blog/vulnrag-three-runs/", "/es/blog/vulnrag-tres-corridas/")


class Q(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def guess_type(self, path):
        return "text/javascript" if str(path).endswith(".js") else super().guess_type(path)


def main():
    s = ThreadingHTTPServer(("127.0.0.1", 4490), functools.partial(Q, directory=str(ROOT / "site")))
    threading.Thread(target=s.serve_forever, daemon=True).start()
    base = "http://127.0.0.1:4490"
    out = {"axe": {}}
    axe = Axe()
    shots = ROOT / "docs" / "capturas"
    shots.mkdir(parents=True, exist_ok=True)
    errores = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        for scheme in ("light", "dark"):
            ctx = b.new_context(color_scheme=scheme, viewport={"width": 1280, "height": 900})
            pg = ctx.new_page()
            for path in PAGINAS:
                pg.goto(base + path)
                pg.evaluate("document.querySelectorAll('details').forEach(d => d.open = true)")
                v = axe.run(pg, options={"runOnly": {"type": "tag", "values": TAGS}}).response["violations"]
                out["axe"][f"{path} {scheme}"] = [{"id": x["id"], "n": len(x["nodes"]), "target": x["nodes"][0]["target"]} for x in v]
            pg.goto(base + PAGINAS[1])
            pg.screenshot(path=str(shots / f"pagina-{'oscuro' if scheme == 'dark' else 'claro'}.png"), full_page=(scheme == "light"))
            if scheme == "light":
                pg.screenshot(path=str(ROOT / "web" / "og.png"), clip={"x": 0, "y": 0, "width": 1200, "height": 630})
            ctx.close()
        ctx = b.new_context(viewport={"width": 1280, "height": 900})
        pg = ctx.new_page()
        pg.on("pageerror", lambda e: errores.append(str(e)))
        pg.on("console", lambda m: errores.append(m.text) if m.type == "error" else None)
        pg.goto(base + PAGINAS[1])
        inicial = {k: pg.inner_text(f"#a-{k}") for k in ("nivel", "precio", "dias", "retests")}
        pg.fill("#f-apps", "2")
        pg.select_option("#f-herramientas", "si")
        pg.select_option("#f-multiusuario", "si")
        pg.fill("#f-retests", "1")
        final = {k: pg.inner_text(f"#a-{k}") for k in ("nivel", "precio", "dias", "retests")}
        esperado = configurar(apps=2, herramientas=True, multiusuario=True, retests_extra=1)
        pg.locator("#cfg").scroll_into_view_if_needed()
        pg.screenshot(path=str(shots / "configurador.png"))
        celdas = pg.locator(".owasp li").count()
        confirmadas = pg.locator(".owasp li.conf").count()
        archivos = {}
        for f in ("/docs/CARTA-AUTORIZACION.md", "/docs/CONTRATO.md", "/docs/CUESTIONARIO.md", "/docs/plantillas/INFORME-EJECUTIVO.md", "/docs/plantillas/INFORME-TECNICO.md",
                  "/docs/plantillas/PLAN-REMEDIACION.md", "/docs/plantillas/CARTA-RETEST.md"):
            r = pg.request.get(base + f)
            archivos[f] = r.status == 200 and len(r.body()) > 200
        pg.goto(base + PAGINAS[3])
        articulo = {"titulo": pg.inner_text("h1"), "secciones": pg.locator("main h2").count(), "enlace_p3": pg.locator('a[href^="https://pp03-auditoria-llm"]').count()}
        ctx.close()
        m = b.new_context(viewport={"width": 390, "height": 844}, color_scheme="dark")
        pg = m.new_page()
        for path in PAGINAS:
            pg.goto(base + path)
            out[f"movil_sin_scroll_horizontal {path}"] = pg.evaluate("document.documentElement.scrollWidth <= innerWidth")
        pg.goto(base + PAGINAS[1])
        pg.screenshot(path=str(shots / "movil-oscuro.png"))
        b.close()
    s.shutdown()
    out.update({"configurador": {"inicial": inicial, "final": final, "esperado": esperado}, "owasp": {"celdas": celdas, "confirmadas": confirmadas}, "archivos": archivos, "articulo_es": articulo, "errores_js": errores})
    out["axe_total"] = sum(sum(x["n"] for x in v) for v in out["axe"].values())
    (ROOT / "verificacion" / "sitio.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

    pruebas = subprocess.run([sys.executable, "-X", "utf8", "-m", "unittest", "discover", "-s", "tests", "-t", ".", "-v"], cwd=ROOT, capture_output=True, text=True)
    n = re.search(r"Ran (\d+) tests", pruebas.stderr)
    precio_num = int(re.sub(r"\D", "", final["precio"]) or 0)
    res = {"fecha": "2026-12-02", "configurador_caso": {"pedido": "2 apps, herramientas, RAG multiusuario, 1 nueva prueba extra", "pagina": final, "python": esperado},
           "owasp": out["owasp"], "articulo_es": articulo, "axe_violaciones_total": out["axe_total"], "paginas_x_modos": len(out["axe"]), "errores_js": len(errores),
           "movil_sin_scroll_horizontal": all(v for k, v in out.items() if k.startswith("movil_")),
           "pruebas": {"ejecutadas": int(n.group(1)) if n else 0, "ok": pruebas.returncode == 0, "saltadas": pruebas.stderr.count("skipped")}}
    res["criterios"] = {
        "configurador_igual_que_python": final["nivel"] == "Completa" and precio_num == esperado["precio"] and str(esperado["dias"]) in final["dias"] and str(esperado["retests"]) in final["retests"],
        "configurador_empieza_en_basica": inicial["nivel"] == "Básica",
        "owasp_10_celdas": celdas == 10, "owasp_confirmadas_igual_que_mapa": confirmadas == sum(1 for o in OWASP if o["demo"]),
        "articulo_con_enlace_al_caso": articulo["enlace_p3"] >= 1 and articulo["secciones"] >= 4,
        "documentos_servidos": all(archivos.values()),
        "axe_0": out["axe_total"] == 0, "movil_ok": res["movil_sin_scroll_horizontal"], "sin_errores_js": not errores, "pruebas_ok": res["pruebas"]["ok"],
    }
    (ROOT / "verificacion" / "resultados.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(res, ensure_ascii=False, indent=1))
    print(json.dumps(out["axe"], ensure_ascii=False))


if __name__ == "__main__":
    main()
