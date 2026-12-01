"use strict";
const $ = (s, el = document) => el.querySelector(s);
const audio = $("#audio");
let stopAt = null;
audio.addEventListener("timeupdate", () => { if (stopAt !== null && audio.currentTime >= stopAt) { audio.pause(); stopAt = null; } });

const NAMES = { title: "Título", description: "Descripción", thumbnail: "Texto de miniatura" };
function label(it) { return it.kind === "segment" ? `Frase ${it.i + 1}` : NAMES[it.kind] || it.kind; }
function setSummary(s) { $("#estado").textContent = `${s.approved} de ${s.total} aprobadas · ${s.edited} editadas · ${s.en_fixed} correcciones de transcripción`; }

function paint(li, it) {
  li.classList.toggle("ok", !!it.approved);
  $(".sello", li).textContent = it.approved ? "Aprobada" : "Pendiente";
  $(".aprobar", li).textContent = it.approved ? "Quitar aprobación" : "Aprobar";
  const n = $(".es", li).value.length;
  const c = $(".cuenta", li);
  c.textContent = it.max_chars ? `${n} de ${it.max_chars} caracteres que caben en el tiempo` : `${n} caracteres`;
  c.classList.toggle("largo", !!it.max_chars && n > it.max_chars);
  const ul = $(".bit ul", li); ul.textContent = "";
  for (const e of it.log || []) {
    const parts = [];
    if (e.en) parts.push(`inglés: «${e.en.from}» → «${e.en.to}»`);
    if (e.es) parts.push(`español: «${e.es.from}» → «${e.es.to}»`);
    if (e.approval_reset) parts.push("aprobación anulada por cambio");
    if ("approved" in e) parts.push(e.approved ? "aprobada" : "desaprobada");
    if ("comment" in e) parts.push(`comentario: ${e.comment}`);
    const x = document.createElement("li"); x.textContent = `${e.at} · ${e.by} · ${parts.join("; ")}`; ul.append(x);
  }
}

async function send(i, change) {
  const r = await fetch(`/api/item/${i}`, { method: "POST", headers: { "Content-Type": "application/json", "X-Revision": "1" }, body: JSON.stringify(change) });
  const j = await r.json();
  if (!r.ok) throw new Error(j.error || String(r.status));
  setSummary(j.summary); return j.item;
}

async function load() {
  const { review, summary } = await (await fetch("/api/review")).json();
  $("#titulo").textContent = `Revisión de doblaje · ${review.project}`;
  setSummary(summary);
  const list = $("#lista");
  for (const it of review.items) {
    const li = $("#tpl").content.firstElementChild.cloneNode(true);
    li.id = `item-${it.i}`;
    $(".num", li).textContent = label(it) + (it.kind === "segment" ? ` · ${it.start.toFixed(1)}–${it.end.toFixed(1)} s` : "");
    const en = $(".en", li);
    if (it.kind === "segment") en.value = it.en; else { $(".lbl-en", li).hidden = true; $(".play", li).hidden = true; }
    $(".raw", li).textContent = it.raw || "—";
    $(".prop", li).textContent = it.proposed;
    $(".es", li).value = it.es;
    $(".com", li).value = it.comment || "";
    const err = $(".err", li);
    const fields = () => (it.kind === "segment" ? { es: $(".es", li).value, en: en.value, comment: $(".com", li).value } : { es: $(".es", li).value, comment: $(".com", li).value });
    $(".play", li).addEventListener("click", () => { audio.currentTime = it.start; stopAt = it.end + 0.15; audio.play(); });
    $(".es", li).addEventListener("input", () => paint(li, it));
    $(".guardar", li).addEventListener("click", async () => {
      err.textContent = "";
      try { Object.assign(it, await send(it.i, fields())); paint(li, it); } catch (e) { err.textContent = e.message; }
    });
    $(".aprobar", li).addEventListener("click", async () => {
      err.textContent = "";
      try {
        const want = !it.approved;
        Object.assign(it, await send(it.i, fields()));
        Object.assign(it, await send(it.i, { approved: want })); paint(li, it);
      } catch (e) { err.textContent = e.message; }
    });
    paint(li, it);
    list.append(li);
  }
}
load();
