// Emails enviados ao visitante, em HTML com a identidade Luka Oramas (brand book 2027).
// Ficheiro começado por "_" → o Vercel não o publica como endpoint.

const SITE = "https://www.lukaoramas.com";
const IMG = SITE + "/assets/email/";
const L = {
  spotify: "https://open.spotify.com/artist/3B9vtJM32oVlx0O2nNModG",
  apple: "https://music.apple.com/it/artist/luka-oramas/1693846240",
  youtube: "https://www.youtube.com/@LukaOramas?sub_confirmation=1",
  instagram: "https://www.instagram.com/lukaoramas/",
  valeria: "https://open.spotify.com/track/3gkLtWM65HrpSDmvWC9X1P",
  valeriaYT: "https://youtu.be/Pv8SIjFgLe4",
};
const C = { bg: "#121A1B", card: "#182324", band: "#203031", sand: "#F7F0E3", sand2: "#d9d2c4", mute: "#97a8a7", aqua: "#75ccd1", gold: "#DFB347", line: "#2c3d3e" };
const SANS = "'Jost','Futura','Century Gothic','Helvetica Neue',Arial,sans-serif";
const DISP = "'Tenor Sans','Optima','Candara',Georgia,serif";
const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const SIGN = "Escribo canciones para otros. Ahora canto las mías.";

const T = {
  en: { hi: "Hi", follow: "Follow the music", followSub: "New songs, sessions and the 22:22 moments.", why: "You received this email because you filled in a form on lukaoramas.com.", unsub: "Unsubscribe at any time from any newsletter, or reply to this email.",
        nl: ["You’re on the 22:22 list", "Welcome to the list.", "From now on you’ll hear new songs before anyone else, plus live dates and the things I don’t post anywhere else. Not often. At the right time.", "Start with VALÉRIA", "Listen on Spotify", "Watch the video"],
        req: ["I got your message · Luka Oramas", "Message received.", "Thank you for writing. I read every message personally and will reply by email within 48 hours."],
        ord: ["Your order request · Luka Oramas", "Request received.", "Thank you. Nothing has been charged. We will confirm availability, shipping and payment by email within 48 hours."],
        item: "Piece", pre: "Son las 22:22. Esta es para ustedes." },
  es: { hi: "Hola", follow: "Sigue la música", followSub: "Canciones nuevas, sesiones y los momentos de las 22:22.", why: "Recibes este email porque rellenaste un formulario en lukaoramas.com.", unsub: "Puedes darte de baja en cualquier newsletter o respondiendo a este email.",
        nl: ["Ya estás en la lista de las 22:22", "Bienvenido a la lista.", "A partir de ahora escucharás las canciones nuevas antes que nadie, además de fechas en vivo y lo que no publico en ningún otro sitio. Pocas veces. En el momento justo.", "Empieza por VALÉRIA", "Escuchar en Spotify", "Ver el video"],
        req: ["Recibí tu mensaje · Luka Oramas", "Mensaje recibido.", "Gracias por escribirme. Leo cada mensaje personalmente y te respondo por email en 48 horas."],
        ord: ["Tu pedido · Luka Oramas", "Pedido recibido.", "Gracias. No se ha cobrado nada. Te confirmaremos disponibilidad, envío y pago por email en 48 horas."],
        item: "Pieza", pre: "Son las 22:22. Esta es para ustedes." },
  pt: { hi: "Olá", follow: "Segue a música", followSub: "Canções novas, sessões e os momentos das 22:22.", why: "Recebeste este email porque preencheste um formulário em lukaoramas.com.", unsub: "Podes cancelar em qualquer newsletter ou respondendo a este email.",
        nl: ["Já estás na lista das 22:22", "Bem-vindo à lista.", "A partir de agora vais ouvir as canções novas antes de toda a gente, mais datas ao vivo e o que não publico em mais lado nenhum. Poucas vezes. Na hora certa.", "Começa pela VALÉRIA", "Ouvir no Spotify", "Ver o vídeo"],
        req: ["Recebi a tua mensagem · Luka Oramas", "Mensagem recebida.", "Obrigado por escreveres. Leio cada mensagem pessoalmente e respondo por email em 48 horas."],
        ord: ["O teu pedido · Luka Oramas", "Pedido recebido.", "Obrigado. Não foi cobrado nada. Vamos confirmar disponibilidade, envio e pagamento por email em 48 horas."],
        item: "Peça", pre: "Son las 22:22. Esta es para ustedes." },
  it: { hi: "Ciao", follow: "Segui la musica", followSub: "Canzoni nuove, sessioni e i momenti delle 22:22.", why: "Ricevi questa email perché hai compilato un modulo su lukaoramas.com.", unsub: "Puoi annullare l’iscrizione da ogni newsletter o rispondendo a questa email.",
        nl: ["Sei nella lista delle 22:22", "Benvenuto nella lista.", "Da ora ascolterai le canzoni nuove prima di tutti, insieme alle date live e a quello che non pubblico da nessun’altra parte. Di rado. Al momento giusto.", "Inizia da VALÉRIA", "Ascolta su Spotify", "Guarda il video"],
        req: ["Ho ricevuto il tuo messaggio · Luka Oramas", "Messaggio ricevuto.", "Grazie per avermi scritto. Leggo ogni messaggio personalmente e ti rispondo via email entro 48 ore."],
        ord: ["La tua richiesta d’ordine · Luka Oramas", "Richiesta ricevuta.", "Grazie. Non è stato addebitato nulla. Confermeremo disponibilità, spedizione e pagamento via email entro 48 ore."],
        item: "Capo", pre: "Son las 22:22. Esta es para ustedes." },
  fr: { hi: "Bonjour", follow: "Suivre la musique", followSub: "Nouvelles chansons, sessions et les moments de 22:22.", why: "Vous recevez cet email car vous avez rempli un formulaire sur lukaoramas.com.", unsub: "Désinscription possible depuis chaque newsletter ou en répondant à cet email.",
        nl: ["Vous êtes sur la liste de 22:22", "Bienvenue sur la liste.", "Désormais, vous écouterez les nouvelles chansons avant tout le monde, avec les dates live et ce que je ne publie nulle part ailleurs. Rarement. Au bon moment.", "Commencez par VALÉRIA", "Écouter sur Spotify", "Voir le clip"],
        req: ["J’ai bien reçu votre message · Luka Oramas", "Message reçu.", "Merci de m’avoir écrit. Je lis chaque message personnellement et vous réponds par email sous 48 heures."],
        ord: ["Votre demande de commande · Luka Oramas", "Demande reçue.", "Merci. Rien n’a été facturé. Nous confirmerons la disponibilité, l’envoi et le paiement par email sous 48 heures."],
        item: "Pièce", pre: "Son las 22:22. Esta es para ustedes." },
};

const btn = (label, url, solid = true) =>
  `<table role="presentation" cellpadding="0" cellspacing="0" border="0" style="display:inline-table;margin:0 8px 10px 0"><tr><td bgcolor="${solid ? C.aqua : C.bg}" style="background:${solid ? C.aqua : "transparent"};${solid ? "" : `border:1px solid ${C.sand2};`}">
  <a href="${url}" target="_blank" style="display:inline-block;padding:15px 26px;font-family:${SANS};font-size:13px;font-weight:500;color:${solid ? C.bg : C.sand};text-decoration:none;letter-spacing:2.5px">${label}</a></td></tr></table>`;
// redes: só os logótipos, em quadrados Noite sobre o Aqua, com o nome pequeno por baixo
const tile = (icon, label, url) =>
  `<td align="left" valign="top" width="76" style="width:76px;padding:0 12px 0 0">
  <a href="${url}" target="_blank" style="text-decoration:none;display:block">
  <table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr><td bgcolor="${C.bg}" align="center" valign="middle" width="64" height="64" style="width:64px;height:64px;background:${C.bg}">
  <img src="${IMG}${icon}-l.png" width="26" height="26" alt="${label}" style="display:block;margin:0 auto;border:0;width:26px;height:26px"></td></tr></table>
  <div style="margin-top:10px;width:64px;text-align:center;font-family:${SANS};font-size:10.5px;letter-spacing:1.5px;color:${C.bg};text-transform:lowercase;white-space:nowrap">${label}</div></a></td>`;

function shell({ lang, preheader, body }) {
  const t = T[lang] || T.en;
  return `<!doctype html><html lang="${lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="dark"><meta name="supported-color-schemes" content="dark">
<link href="https://fonts.googleapis.com/css2?family=Jost:wght@300;400;500&family=Tenor+Sans&display=swap" rel="stylesheet">
<style>@media (max-width:620px){.px{padding-left:24px!important;padding-right:24px!important}.h1{font-size:40px!important}.big{font-size:80px!important}}</style></head>
<body style="margin:0;padding:0;background:${C.bg}">
<div style="display:none;max-height:0;overflow:hidden;opacity:0">${esc(preheader)}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="${C.bg}" style="background:${C.bg}"><tr><td align="center" style="padding:30px 12px">
<table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0" style="width:100%;max-width:600px">
<tr><td class="px" style="padding:6px 40px 28px"><a href="${SITE}" target="_blank"><img src="${IMG}logo.png" width="220" alt="luka oramas" style="display:block;border:0;width:220px;height:auto"></a></td></tr>
<tr><td bgcolor="${C.card}" style="background:${C.card}">${body}</td></tr>
<tr><td class="px" bgcolor="${C.aqua}" style="background:${C.aqua};padding:34px 40px 26px">
  <div class="big" style="font-family:${DISP};font-size:96px;line-height:.9;color:${C.bg};margin:0 0 14px">22:22</div>
  <p style="margin:0 0 4px;font-family:${DISP};font-size:22px;color:${C.bg}">${t.follow}</p>
  <p style="margin:0 0 20px;font-family:${SANS};font-size:15px;line-height:1.5;color:${C.bg}">${t.followSub}</p>
  <table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr>${tile("spotify", "Spotify", L.spotify)}${tile("youtube", "YouTube", L.youtube)}${tile("instagram", "Instagram", L.instagram)}${tile("apple", "Apple", L.apple)}</tr></table>
</td></tr>
<tr><td class="px" style="padding:28px 40px 6px;font-family:${DISP};font-size:17px;color:${C.aqua}">${SIGN}</td></tr>
<tr><td class="px" style="padding:10px 40px 10px;font-family:${SANS};font-size:12.5px;line-height:1.6;color:${C.mute}">
  Luka Oramas · Porto, Portugal · <a href="${SITE}" style="color:${C.sand2};text-decoration:underline">lukaoramas.com</a> · <a href="mailto:contact@lukaoramas.com" style="color:${C.sand2};text-decoration:underline">contact@lukaoramas.com</a><br>${t.why} ${t.unsub}
</td></tr></table></td></tr></table></body></html>`;
}

const head = (h1, intro) => `<tr><td><a href="${SITE}" target="_blank"><img src="${IMG}hero.jpg" width="600" alt="Luka Oramas" style="display:block;width:100%;max-width:600px;height:auto;border:0"></a></td></tr>
<tr><td class="px" style="padding:38px 40px 10px">
  <h1 class="h1" style="margin:0 0 18px;font-family:${DISP};font-size:46px;line-height:1.05;font-weight:400;color:${C.sand}">${h1}</h1>
  <p style="margin:0 0 26px;font-family:${SANS};font-size:17px;line-height:1.6;font-weight:300;color:${C.sand2}">${intro}</p></td></tr>`;

const valeria = (t) => `<tr><td class="px" style="padding:4px 40px 40px">
  <p style="margin:0 0 14px;font-family:${DISP};font-size:16px;color:${C.aqua}">${t.nl[3]}</p>
  <a href="${L.valeria}" target="_blank"><img src="${IMG}valeria.jpg" width="520" alt="VALÉRIA — Luka Oramas" style="display:block;width:100%;max-width:520px;height:auto;border:0"></a>
  <div style="height:22px;line-height:22px">&nbsp;</div>
  ${btn(t.nl[4], L.valeria)}${btn(t.nl[5], L.valeriaYT, false)}
</td></tr>`;

const hello = (t, name) => `${t.hi}${name ? " " + esc(String(name).split(" ")[0]) : ""},`;

function welcomeEmail({ name, lang }) {
  const t = T[lang] || T.en;
  const body = `<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">${head(t.nl[1], `${hello(t, name)}<br>${t.nl[2]}`)}${valeria(t)}</table>`;
  return { subject: t.nl[0], html: shell({ lang, preheader: t.pre, body }) };
}

function replyEmail({ name, lang, form, items = [], total = "" }) {
  const t = T[lang] || T.en;
  const k = form === "order" ? t.ord : t.req;
  const L2 = { en: ["Size", "Subtotal (shipping not included)"], es: ["Talla", "Subtotal (envío no incluido)"], pt: ["Tamanho", "Subtotal (portes não incluídos)"], it: ["Taglia", "Subtotale (spedizione esclusa)"], fr: ["Taille", "Sous-total (livraison non incluse)"] }[lang] || ["Size", "Subtotal"];
  let extra = "";
  if (form === "order" && items.length) {
    const rows = items.map((x) => `<tr><td style="padding:14px 0;border-bottom:1px solid ${C.line};font-family:${DISP};font-size:17px;color:${C.sand}">${esc(x.name)}<div style="font-family:${SANS};font-size:13px;color:${C.mute};letter-spacing:1px;margin-top:4px">${L2[0]} ${esc(x.size)} · × ${esc(x.qty)}</div></td><td align="right" style="padding:14px 0;border-bottom:1px solid ${C.line};font-family:${SANS};font-size:15px;color:${C.sand}">${esc(x.price)}</td></tr>`).join("");
    extra = `<tr><td class="px" style="padding:0 40px 30px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border-top:1px solid ${C.line}">${rows}
      <tr><td style="padding:16px 0 0;font-family:${SANS};font-size:13px;letter-spacing:1px;color:${C.mute}">${L2[1]}</td><td align="right" style="padding:16px 0 0;font-family:${DISP};font-size:22px;color:${C.aqua}">${esc(total)}</td></tr></table></td></tr>`;
  }
  const body = `<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">${head(k[1], `${hello(t, name)}<br>${k[2]}`)}${extra}${valeria(t)}</table>`;
  return { subject: k[0], html: shell({ lang, preheader: k[2], body }) };
}

const WL = {
  en: ["You’re on the Habana 2A waitlist", "You’re on the list.", "Thank you for your interest in Habana 2A, the ORAMAS AUDIO optical compressor (VST3). You’ll be the first to know when it launches."],
  es: ["Estás en la lista de espera de Habana 2A", "Ya estás en la lista.", "Gracias por tu interés en Habana 2A, el compresor óptico de ORAMAS AUDIO (VST3). Serás el primero en saber cuándo sale."],
  pt: ["Estás na lista de espera do Habana 2A", "Já estás na lista.", "Obrigado pelo interesse no Habana 2A, o compressor ótico da ORAMAS AUDIO (VST3). Vais ser o primeiro a saber quando sai."],
  it: ["Sei nella lista d’attesa di Habana 2A", "Sei nella lista.", "Grazie per l’interesse in Habana 2A, il compressore ottico ORAMAS AUDIO (VST3). Sarai il primo a sapere quando esce."],
  fr: ["Vous êtes sur la liste d’attente Habana 2A", "Vous êtes sur la liste.", "Merci de votre intérêt pour Habana 2A, le compresseur optique ORAMAS AUDIO (VST3). Vous serez le premier informé de sa sortie."],
};
function waitlistEmail({ name, lang }) {
  const t = T[lang] || T.en, w = WL[lang] || WL.en;
  const body = `<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
  <tr><td><img src="${IMG}habana2a.jpg" width="600" alt="Habana 2A — ORAMAS AUDIO" style="display:block;width:100%;max-width:600px;height:auto;border:0"></td></tr>
  <tr><td class="px" style="padding:38px 40px 36px">
  <p style="margin:0 0 10px;font-family:${SANS};font-size:12px;letter-spacing:3px;color:${C.aqua}">ORAMAS AUDIO · HABANA 2A</p>
  <h1 class="h1" style="margin:0 0 18px;font-family:${DISP};font-size:44px;line-height:1.05;font-weight:400;color:${C.sand}">${w[1]}</h1>
  <p style="margin:0;font-family:${SANS};font-size:17px;line-height:1.6;font-weight:300;color:${C.sand2}">${hello(t, name)}<br>${w[2]}</p></td></tr></table>`;
  return { subject: w[0], html: shell({ lang, preheader: w[2], body }) };
}

// Aviso interno (para contact@lukaoramas.com), em PT, com a mesma identidade
function internalEmail({ title, kind, name, email, phone, fields = [], items = [], total = "", marketing, legal, page, lang, when }) {
  const row = (k, v) => `<tr><td valign="top" width="130" style="width:130px;padding:11px 16px 11px 0;border-bottom:1px solid ${C.line};font-family:${SANS};font-size:12px;letter-spacing:1.5px;color:${C.mute};">${esc(k).toLowerCase()}</td><td style="padding:11px 0;border-bottom:1px solid ${C.line};font-family:${SANS};font-size:15px;line-height:1.5;color:${C.sand};white-space:pre-wrap">${esc(v)}</td></tr>`;
  const chip = (on, label) => `<span style="display:inline-block;margin:0 6px 6px 0;padding:6px 12px;font-family:${SANS};font-size:12px;letter-spacing:1px;background:${on ? C.aqua : C.band};color:${on ? C.bg : C.mute}">${on ? "✓" : "—"} ${label}</span>`;
  const tel = String(phone || "").replace(/[^\d+]/g, "");
  const wa = tel ? "https://wa.me/" + tel.replace(/^\+/, "") : "";
  const itemsHtml = items.length ? `<tr><td class="px" style="padding:6px 40px 8px"><p style="margin:0 0 10px;font-family:${SANS};font-size:12px;letter-spacing:3px;color:${C.aqua}">PEÇAS PEDIDAS</p>
    <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border-top:1px solid ${C.line}">${items.map((x) => `<tr><td style="padding:12px 0;border-bottom:1px solid ${C.line};font-family:${DISP};font-size:17px;color:${C.sand}">${esc(x.name)}<div style="font-family:${SANS};font-size:13px;color:${C.mute};letter-spacing:1px;margin-top:3px">Tamanho ${esc(x.size)} · × ${esc(x.qty)}</div></td><td align="right" style="padding:12px 0;border-bottom:1px solid ${C.line};font-family:${SANS};font-size:15px;color:${C.sand}">${esc(x.price)}</td></tr>`).join("")}
    <tr><td style="padding:14px 0 0;font-family:${SANS};font-size:13px;letter-spacing:1px;color:${C.mute}">Subtotal (sem portes)</td><td align="right" style="padding:14px 0 0;font-family:${DISP};font-size:26px;color:${C.aqua}">${esc(total)}</td></tr></table></td></tr>` : "";
  const body = `<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
  <tr><td class="px" style="padding:34px 40px 8px"><span style="display:inline-block;padding:6px 12px;background:${C.gold};color:${C.bg};font-family:${SANS};font-size:11px;letter-spacing:2px">${esc(kind)}</span>
  <h1 class="h1" style="margin:18px 0 6px;font-family:${DISP};font-size:36px;line-height:1.1;font-weight:400;color:${C.sand}">${esc(title)}</h1>
  <p style="margin:0 0 22px;font-family:${SANS};font-size:16px;color:${C.sand2}">${esc(name || email)}${total ? ` · <span style="color:${C.aqua}">${esc(total)}</span>` : ""}</p>
  ${btn("Responder por email", "mailto:" + encodeURIComponent(email))}${wa ? btn("WhatsApp", wa, false) : ""}${tel ? btn("Ligar", "tel:" + tel, false) : ""}</td></tr>
  ${itemsHtml}
  <tr><td class="px" style="padding:22px 40px 8px"><p style="margin:0 0 6px;font-family:${SANS};font-size:12px;letter-spacing:3px;color:${C.aqua}">DADOS</p>
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">${fields.map(([k, v]) => row(k, v)).join("")}</table></td></tr>
  <tr><td class="px" style="padding:18px 40px 30px">${chip(!!legal, "Privacidade e Termos")}${chip(!!marketing, "Lista 22:22")}
  <p style="margin:14px 0 0;font-family:${SANS};font-size:12px;color:${C.mute}">Página ${esc(page)} · Língua ${esc(String(lang).toUpperCase())} · ${esc(when)}</p></td></tr></table>`;
  return `<!doctype html><html lang="pt"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="dark">
<style>@media (max-width:620px){.px{padding-left:22px!important;padding-right:22px!important}.h1{font-size:30px!important}}</style></head>
<body style="margin:0;padding:0;background:${C.bg}"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="${C.bg}" style="background:${C.bg}"><tr><td align="center" style="padding:26px 12px">
<table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0" style="width:100%;max-width:600px">
<tr><td class="px" style="padding:4px 40px 22px"><img src="${IMG}logo.png" width="170" alt="luka oramas" style="display:block;border:0;width:170px;height:auto"></td></tr>
<tr><td bgcolor="${C.card}" style="background:${C.card};border-top:2px solid ${C.aqua}">${body}</td></tr>
<tr><td class="px" style="padding:18px 40px;font-family:${SANS};font-size:12px;color:${C.mute}">Aviso interno de lukaoramas.com · Responder a este email responde diretamente ao cliente.</td></tr>
</table></td></tr></table></body></html>`;
}

module.exports = { welcomeEmail, replyEmail, waitlistEmail, internalEmail };
