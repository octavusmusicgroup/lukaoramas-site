// Vercel serverless function: recebe os formulários de lukaoramas.com e envia pela Brevo.
// Variáveis de ambiente (Vercel → Settings → Environment Variables):
//   BREVO_API_KEY   (obrigatória)  chave da API da Brevo
//   BREVO_LIST_ID   (opcional)     número da lista "Lista 22:22" na Brevo
//   NOTIFY_EMAIL    (opcional)     para onde vão os pedidos      (por defeito contact@lukaoramas.com)
//   SENDER_EMAIL    (opcional)     remetente verificado na Brevo (por defeito contact@lukaoramas.com)
const { welcomeEmail, replyEmail, waitlistEmail } = require("./_email");

const FORMS = {
  contact: { subj: "Nova mensagem (booking / imprensa / colaboração)", phone: true },
  order: { subj: "Novo pedido da loja Porto — Havana", phone: true },
  newsletter: { subj: "Nova inscrição na lista 22:22", subscribe: true },
  waitlist: { subj: "Lista de espera Habana 2A (ORAMAS AUDIO)", subscribe: true, list: "BREVO_WAITLIST_ID", tag: "WAITLIST_HABANA2A" },
};
const LANGS = ["en", "es", "pt", "it", "fr"];
// catálogo da loja (preços em cêntimos) — confirmado no servidor, não confiamos no browser
const CATALOG = { tshirt: { name: "T-Shirt Road Team", cents: 2780 }, polo: { name: "Baseball Polo Oramas 24", cents: 3340 }, hoodie: { name: "Hoodie Road Team", cents: 4820 } };
const SIZES = ["S", "M", "L", "XL"];
const eur = (c) => "€" + (c / 100).toFixed(2).replace(".", ",");
function cleanItems(arr) {
  if (!Array.isArray(arr)) return [];
  return arr.slice(0, 20).map((x) => ({ id: String(x && x.id), size: String(x && x.size), qty: Math.floor(Number(x && x.qty)) }))
    .filter((x) => CATALOG[x.id] && SIZES.includes(x.size) && x.qty >= 1 && x.qty <= 20)
    .map((x) => ({ ...x, name: CATALOG[x.id].name, line: x.qty * CATALOG[x.id].cents }));
}
const clip = (s, n) => String(s ?? "").slice(0, n);
const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const isEmail = (s) => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(s || "");

// anti-robô: nomes/textos com letras ao acaso e datas no telefone
const randomish = (s) => {
  s = String(s || "").trim();
  if (s.length < 6 || /\s/.test(s) || /[.@/:]/.test(s)) return false;
  const innerCaps = (s.slice(1).match(/[A-Z]/g) || []).length;
  const hasDigit = /\d/.test(s), hasLetter = /[a-z]/i.test(s);
  return innerCaps >= 3 || (hasDigit && hasLetter && s.length >= 8) || s.length >= 25;
};
function looksLikeBot(p, fields) {
  const name = String(p.name || "").trim();
  if (name && (randomish(name) || /\d/.test(name))) return true;
  const vals = fields.map(([, v]) => String(v || ""));
  if (vals.some((v) => /\b(19|20)\d{2}-\d{2}-\d{2}\b/.test(v))) return true;
  if (vals.filter(randomish).length >= 2) return true;
  return false;
}

async function brevo(path, body, key) {
  const r = await fetch("https://api.brevo.com/v3" + path, {
    method: "POST",
    headers: { "api-key": key, "content-type": "application/json", accept: "application/json" },
    body: JSON.stringify(body),
  });
  if (!r.ok && r.status !== 204) {
    const t = await r.text().catch(() => "");
    throw new Error(`Brevo ${path} ${r.status}: ${t.slice(0, 300)}`);
  }
}

module.exports = async (req, res) => {
  if (req.method !== "POST") return res.status(405).json({ ok: false });
  const key = process.env.BREVO_API_KEY;
  if (!key) return res.status(500).json({ ok: false, error: "missing BREVO_API_KEY" });

  let p = req.body;
  if (typeof p === "string") { try { p = JSON.parse(p); } catch { p = {}; } }
  p = p || {};

  // anti-spam: campo escondido preenchido ou envio rápido demais → fingir sucesso
  if (p.website || !(Number(p.elapsed) >= 2500)) return res.status(200).json({ ok: true });

  const cfg = FORMS[p.form];
  if (!cfg) return res.status(400).json({ ok: false, error: "form" });
  const email = clip(p.email, 200).trim();
  if (!isEmail(email)) return res.status(400).json({ ok: false, error: "email" });
  if (!cfg.subscribe && !p.legal) return res.status(400).json({ ok: false, error: "consent" });
  if (cfg.subscribe && !p.marketing) return res.status(400).json({ ok: false, error: "consent" });
  const phone = String(p.phone || "");
  if (cfg.phone && !/^\+?\d{6,16}$/.test(phone)) return res.status(400).json({ ok: false, error: "phone" });

  const lang = LANGS.includes(p.lang) ? p.lang : "en";
  const name = clip(p.name, 120).trim();
  const fields = Array.isArray(p.fields) ? p.fields.slice(0, 30).map(([k, v]) => [clip(k, 80), clip(v, 4000)]) : [];
  if (looksLikeBot(p, fields)) { console.log("bot blocked", p.form, clip(p.email, 80)); return res.status(200).json({ ok: true }); }
  const notify = process.env.NOTIFY_EMAIL || "contact@lukaoramas.com";
  const from = process.env.SENDER_EMAIL || "contact@lukaoramas.com";
  const when = new Date().toLocaleString("pt-PT", { timeZone: "Europe/Lisbon" });
  const items = p.form === "order" ? cleanItems(p.items) : [];
  if (p.form === "order" && !items.length) return res.status(400).json({ ok: false, error: "cart" });
  const total = items.reduce((a, x) => a + x.line, 0);

  try {
    // 1. aviso interno com todos os dados
    const rows = fields.map(([k, v]) => `<tr><td style="padding:6px 14px 6px 0;color:#6d7b7a;vertical-align:top">${esc(k)}</td><td style="padding:6px 0;white-space:pre-wrap">${esc(v)}</td></tr>`).join("");
    await brevo("/smtp/email", {
      sender: { name: "Site Luka Oramas", email: from },
      to: [{ email: notify }],
      replyTo: { email, name: name || email },
      subject: `${cfg.subj}${items.length ? " · " + eur(total) : ""}${name ? " · " + name : ""}`,
      htmlContent: `<div style="font-family:Arial,sans-serif;font-size:15px;color:#121A1B"><h2 style="margin:0 0 12px;font-weight:400">${esc(cfg.subj)}</h2><table>${rows}</table>`
        + (items.length ? `<h3 style="margin:18px 0 8px;font-weight:400">Peças pedidas</h3><table style="border-collapse:collapse">${items.map((x) => `<tr><td style="padding:6px 16px 6px 0">${esc(x.name)}</td><td style="padding:6px 16px 6px 0">Tamanho ${esc(x.size)}</td><td style="padding:6px 16px 6px 0">× ${x.qty}</td><td style="padding:6px 0;text-align:right">${eur(x.line)}</td></tr>`).join("")}<tr><td colspan="3" style="padding:10px 16px 0 0;border-top:1px solid #ccc"><b>Subtotal (sem portes)</b></td><td style="padding:10px 0 0;border-top:1px solid #ccc;text-align:right"><b>${eur(total)}</b></td></tr></table>` : "")
        + `<p><b>Lista 22:22:</b> ${p.marketing ? "sim, aceitou" : "não"} · <b>Privacidade/Termos:</b> ${p.legal ? "aceites" : "—"}</p>`
        + `<p style="color:#6d7b7a;font-size:12px">Página: ${esc(p.page)} · Idioma: ${lang.toUpperCase()} · ${esc(when)}</p></div>`,
    }, key);

    // 2. guardar contacto na Brevo (só com consentimento)
    if (p.marketing) {
      const listId = Number(process.env[cfg.list || "BREVO_LIST_ID"]);
      const base = { email, updateEnabled: true, attributes: { SOURCE: cfg.tag || "lukaoramas.com", LANG: lang } };
      if (name) base.attributes.FIRSTNAME = name;
      if (listId) base.listIds = [listId];
      const e164 = phone ? (phone.startsWith("+") ? phone : "+" + phone) : "";
      try { await brevo("/contacts", e164 ? { ...base, attributes: { ...base.attributes, SMS: e164 } } : base, key); }
      catch (e) { await brevo("/contacts", base, key).catch((x) => console.error("contact failed", x.message)); }
    }

    // 3. email ao visitante, em HTML, na língua do site
    const mail = p.form === "waitlist" ? waitlistEmail({ name, lang })
      : cfg.subscribe
      ? welcomeEmail({ name, lang })
      : replyEmail({ name, lang, form: p.form, items: items.map((x) => ({ name: x.name, size: x.size, qty: x.qty, price: eur(x.line) })), total: items.length ? eur(total) : "" });
    await brevo("/smtp/email", {
      sender: { name: "Luka Oramas", email: from },
      to: [{ email, name: name || email }],
      subject: mail.subject,
      htmlContent: mail.html,
    }, key).catch((e) => console.error("auto-reply failed", e.message));

    return res.status(200).json({ ok: true });
  } catch (e) {
    console.error(e.message);
    return res.status(502).json({ ok: false, error: "send", detail: String(e.message).replace(/api-key[^ ]*/gi, "").slice(0, 220) });
  }
};
