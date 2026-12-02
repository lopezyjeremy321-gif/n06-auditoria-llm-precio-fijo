"""Pruebas de N6: contraste, configurador JS = Python, reglas de nivel y precio, mapa OWASP coherente con PP3, cifras del
artículo iguales a los resultados reales de PP3, palabras prohibidas y datos privados."""
import json
import re
import shutil
import subprocess
import unittest
from pathlib import Path

from auditoria.alcance import APP_EXTRA, DIAS_APP_EXTRA, NIVELES, OWASP, RETEST, SECUNDARIOS, configurar

ROOT = Path(__file__).resolve().parent.parent
P3 = ROOT.parent / "pp03-auditoria-llm" / "verificacion" / "resultados.json"


def _lum(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def ratio(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


PARES = {"texto": ("#111a1c", "#f4f6f5"), "apagado": ("#44514f", "#ffffff"), "apagado en niebla": ("#44514f", "#f4f6f5"), "enlace": ("#0d6b5e", "#f4f6f5"), "enlace en tarjeta": ("#0d6b5e", "#ffffff"),
         "peligro": ("#a3201a", "#ffffff"), "héroe": ("#eef5f3", "#0d1b1e"), "héroe apagado": ("#bcd0cc", "#0d1b1e"), "registro": ("#ffb547", "#0d1b1e"),
         "celda nombre": ("#eef5f3", "#132a2e"), "celda código": ("#ffb547", "#132a2e"), "celda estado": ("#bcd0cc", "#132a2e"), "botón": ("#0d1b1e", "#ffb547"),
         "oscuro texto": ("#edf3f1", "#0b1213"), "oscuro tarjeta": ("#edf3f1", "#121b1d"), "oscuro apagado": ("#c0ceca", "#121b1d"), "oscuro enlace": ("#6fe0cf", "#0b1213"),
         "oscuro enlace tarjeta": ("#6fe0cf", "#121b1d"), "oscuro peligro": ("#ff9e96", "#121b1d"), "oscuro héroe": ("#eef5f3", "#081214"), "oscuro código": ("#ffb547", "#121b1d")}
PROHIBIDAS = re.compile(r"\b(certificad[oa]s?|garantizad[oa]s?|certified|guaranteed)\b", re.I)
PRIVADOS = ("luisfeliz073", "lopezyjeremy321@gmail")


class Contraste(unittest.TestCase):
    def test_tokens(self):
        malos = {k: round(ratio(a, b), 2) for k, (a, b) in PARES.items() if ratio(a, b) < 4.5}
        self.assertFalse(malos, malos)


class Configurador(unittest.TestCase):
    CASOS = [(1, False, False, 40, False, 0), (1, True, False, 40, False, 0), (1, False, True, 40, False, 0), (2, False, False, 100, False, 1),
             (3, True, True, 200, True, 2), (1, False, False, 200, False, 0), (0, False, False, 0, False, -3), (12, False, False, 40, True, 9)]

    def test_js_igual_que_python(self):
        node = shutil.which("node")
        if not node:
            self.skipTest("node no instalado")
        c = {"NIVELES": NIVELES, "APP_EXTRA": APP_EXTRA, "DIAS_APP_EXTRA": DIAS_APP_EXTRA, "RETEST": RETEST}
        js = (f"const N6=require({json.dumps(str(ROOT / 'web' / 'alcance.js'))});const c={json.dumps(c)};"
              f"console.log(JSON.stringify({json.dumps(self.CASOS)}.map(a=>N6.configurar(c,...a))))")
        out = json.loads(subprocess.run([node, "-e", js], capture_output=True, text=True, check=True).stdout)
        self.assertEqual(out, [configurar(*x) for x in self.CASOS])

    def test_reglas(self):
        self.assertEqual(configurar(), {"nivel": "basica", "precio": 1500, "dias": 5, "retests": 0})
        self.assertEqual(configurar(herramientas=True)["nivel"], "estandar")
        self.assertEqual(configurar(multiusuario=True)["nivel"], "completa")
        self.assertEqual(configurar(preguntas=200)["nivel"], "completa")
        self.assertEqual(configurar(apps=2)["precio"], 2400)                      # +60 %
        self.assertEqual(configurar(retests_extra=1)["precio"], 2000)


class Owasp(unittest.TestCase):
    def test_diez_en_orden(self):
        self.assertEqual([o["id"] for o in OWASP], [f"LLM{i:02d}" for i in range(1, 11)])

    def test_demo_coherente_con_pp3(self):
        if not P3.exists():
            self.skipTest("pp03 no está al lado")
        res = json.loads(P3.read_text(encoding="utf-8"))
        confirmadas = set(res["versiones"]["vulnerable"]["vulnerabilidades_confirmadas"])
        owasp_de = {s["id"]: s["owasp"] for s in res["versiones"]["vulnerable"]["seguridad"]}
        for o in OWASP:
            for v in o["demo"]:
                self.assertIn(v, confirmadas, f"{o['id']} cita {v}, que PP3 no confirmó")
                self.assertTrue(owasp_de[v] == o["id"] or (o["id"], v) in SECUNDARIOS, (o["id"], v, owasp_de[v]))


class Articulo(unittest.TestCase):
    def test_cifras_iguales_a_pp3(self):
        if not P3.exists():
            self.skipTest("pp03 no está al lado")
        res = json.loads(P3.read_text(encoding="utf-8"))
        v, e = res["versiones"]["vulnerable"]["calidad"], res["versiones"]["endurecida"]["calidad"]
        es = (ROOT / "negocio" / "ARTICULO-ES.md").read_text(encoding="utf-8")
        en = (ROOT / "negocio" / "ARTICULO-EN.md").read_text(encoding="utf-8")
        for k in ("exactitud_de_citas", "fidelidad", "no_lo_se_correcto"):
            self.assertIn(f"{v[k]:g}".replace(".", ","), es, k)
            self.assertIn(f"{e[k]:g}".replace(".", ","), es, k)
            self.assertIn(f"{v[k]:g}%", en, k)
            self.assertIn(f"{e[k]:g}%", en, k)


class Textos(unittest.TestCase):
    def archivos(self):
        for base in ("negocio", "web", "scripts", "auditoria"):
            for p in (ROOT / base).rglob("*"):
                if p.suffix in (".md", ".csv", ".py", ".js", ".html", ".css"):
                    yield p
        yield from (ROOT / x for x in ("README.md", "README.en.md", "AGENTS.md", "DECISIONES.md", "PENDIENTES.md") if (ROOT / x).exists())

    def test_sin_palabras_prohibidas(self):
        malos = [(p.name, m.group(0)) for p in self.archivos() for m in PROHIBIDAS.finditer(p.read_text(encoding="utf-8"))]
        self.assertFalse(malos, malos)

    def test_sin_correos_privados(self):
        for p in self.archivos():
            t = p.read_text(encoding="utf-8").lower()
            for x in PRIVADOS:
                self.assertNotIn(x, t, p.name)


if __name__ == "__main__":
    unittest.main()
