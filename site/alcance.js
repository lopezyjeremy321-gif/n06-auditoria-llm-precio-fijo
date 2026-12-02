// Configurador de alcance: elige el nivel y calcula precio y plazo en el navegador. Misma lógica que auditoria/alcance.py.
// El botón abre un correo con el alcance; no se envía nada a ningún servidor.
"use strict";
const N6 = {
  configurar(c, apps, herramientas, multiusuario, preguntas, ejecutivo, retestsExtra) {
    const a = Math.max(1, Math.min(10, Math.floor(Number(apps) || 1)));
    const q = Math.floor(Number(preguntas) || 40);
    const r = Math.max(0, Math.min(5, Math.floor(Number(retestsExtra) || 0)));
    const nivel = multiusuario || ejecutivo || q > 100 ? "completa" : herramientas || q > 40 ? "estandar" : "basica";
    const n = c.NIVELES[nivel];
    return { nivel, precio: Math.round(n.precio * (1 + c.APP_EXTRA * (a - 1)) + c.RETEST * r), dias: n.dias + c.DIAS_APP_EXTRA * (a - 1), retests: n.retests + r };
  },
};
if (typeof module !== "undefined") module.exports = N6;

if (typeof document !== "undefined") {
  const f = document.getElementById("alcance");
  if (f) {
    const c = JSON.parse(document.getElementById("datos-alcance").textContent);
    const lang = document.documentElement.lang === "es" ? "es" : "en";
    const fmt = (x) => "US$" + x.toLocaleString(lang === "es" ? "es-ES" : "en-US", { useGrouping: "always" });
    const leer = () => {
      const d = new FormData(f);
      return N6.configurar(c, d.get("apps"), d.get("herramientas") === "si", d.get("multiusuario") === "si", d.get("preguntas"), d.get("ejecutivo") === "si", d.get("retests"));
    };
    const pintar = () => {
      const r = leer();
      document.getElementById("a-nivel").textContent = c.NIVELES[r.nivel].nombre[lang];
      document.getElementById("a-precio").textContent = fmt(r.precio);
      document.getElementById("a-dias").textContent = c.textos.dias.replace("{d}", r.dias);
      document.getElementById("a-retests").textContent = c.textos.retests.replace("{r}", r.retests);
    };
    f.addEventListener("input", pintar);
    f.addEventListener("change", pintar);
    pintar();
    f.addEventListener("submit", (ev) => {
      ev.preventDefault();
      const r = leer();
      const lineas = [...f.querySelectorAll("[data-etiqueta]")].map((el) => `${el.dataset.etiqueta}: ${el.tagName === "SELECT" ? el.selectedOptions[0].textContent : (el.value || "—")}`);
      lineas.push(`${c.textos.nivel}: ${c.NIVELES[r.nivel].nombre[lang]} · ${fmt(r.precio)} · ${c.textos.dias.replace("{d}", r.dias)}`);
      const asunto = encodeURIComponent(lang === "es" ? "Alcance de auditoría de IA" : "LLM audit scope");
      window.location.href = `mailto:jeremy@jeiperdservices.com?subject=${asunto}&body=${encodeURIComponent(lineas.join("\n"))}`;
    });
  }
}
