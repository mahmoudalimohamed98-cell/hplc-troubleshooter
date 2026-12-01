/* HPLC chat panel. Loads after data/kb.js. Set window.HPLC_CHAT_URL to the Worker URL. */
(function () {
  const KB = window.HPLC_KB;
  if (!KB) return;
  const API = window.HPLC_CHAT_URL || "";
  const store = {
    get: (k) => { try { return localStorage.getItem(k); } catch (e) { return null; } },
    set: (k, v) => { try { localStorage.setItem(k, v); } catch (e) { /* storage unavailable */ } },
  };
  const STOP = new Set("the a an and or of to in on is are was it my i we for with at by this that be as from have has do does not no why how what when".split(" "));
  const tok = s => (s.toLowerCase().match(/[a-z0-9<>%]+/g) || []).filter(w => w.length > 1 && !STOP.has(w));
  const flat = x => Array.isArray(x) ? x.map(flat).join(" ") : (x && typeof x === "object") ? Object.values(x).map(flat).join(" ") : String(x ?? "");

  // One chunk per symptom, procedure, glossary term.
  const docs = [];
  KB.symptoms.forEach(s => docs.push({ id: s.id, kind: "symptom", title: s.title, text: flat(s), boost: tok(s.title + " " + (s.aliases || []).join(" ")) }));
  KB.procedures.forEach(p => docs.push({ id: p.id, kind: "procedure", title: p.title, text: flat(p), boost: tok(p.title) }));
  KB.glossary.forEach(g => docs.push({ id: "glossary", kind: "glossary", title: g.term, text: flat(g), boost: tok(g.term) }));
  docs.forEach(d => { d.t = tok(d.text); d.tf = {}; d.t.forEach(w => d.tf[w] = (d.tf[w] || 0) + 1); });
  const N = docs.length, avg = docs.reduce((a, d) => a + d.t.length, 0) / N, df = {};
  docs.forEach(d => Object.keys(d.tf).forEach(w => df[w] = (df[w] || 0) + 1));

  function retrieve(q, k) {
    const qt = tok(q);
    return docs.map(d => {
      let s = 0;
      qt.forEach(w => {
        const f = d.tf[w]; if (!f) return;
        const idf = Math.log(1 + (N - df[w] + .5) / (df[w] + .5));
        s += idf * f * 2.2 / (f + 1.2 * (.25 + .75 * d.t.length / avg));
        if (d.boost.includes(w)) s += idf * 1.5;
      });
      return { d, s };
    }).filter(x => x.s > 0).sort((a, b) => b.s - a.s).slice(0, k).map(x => x.d);
  }

  const T = {
    en: { btn: "Ask AI", title: "HPLC assistant", sub: "answers only from this guide", ph: "e.g. retention times drifting earlier each run", send: "Send", hello: "Describe your HPLC problem (symptom, what changed, column/method). I answer only from this guide.", think: "Thinking…", src: "Sources: ", err: "Sorry, the assistant is unavailable", err2: ". You can still use the search box above.", lang: "العربية" },
    ar: { btn: "اسأل الذكاء الاصطناعي", title: "مساعد HPLC", sub: "يجيب من هذا الدليل فقط", ph: "مثال: أزمنة الاحتجاز تتغير في كل حقنة", send: "إرسال", hello: "صف مشكلتك في HPLC (الأعراض، ما الذي تغيّر، العمود والطريقة). أجيب من هذا الدليل فقط.", think: "جارٍ التفكير…", src: "المصادر: ", err: "عذرًا، المساعد غير متاح", err2: ". يمكنك استخدام مربع البحث في الأعلى.", lang: "English" }
  };
  let L = store.get("hc-lang") || (/^ar/i.test(navigator.language) ? "ar" : "en");
  const hasAr = s => /[\u0600-\u06FF]/.test(s);
  const root = document.createElement("div"); root.id = "hc";
  root.innerHTML = '<button id="hc-btn"></button><section id="hc-panel" hidden><header><span><b id="hc-t"></b><small id="hc-s"></small></span><button type="button" id="hc-lang"></button></header><div id="hc-log" aria-live="polite"></div><form id="hc-form"><input id="hc-in" autocomplete="off"><button id="hc-send"></button></form></section>';
  document.body.appendChild(root);
  const $ = id => root.querySelector(id), log = $("#hc-log"), history = [];
  $("#hc-btn").onclick = () => { const p = $("#hc-panel"); p.hidden = !p.hidden; if (!p.hidden) $("#hc-in").focus(); };

  function applyLang() {
    const t = T[L]; root.dir = L === "ar" ? "rtl" : "ltr";
    $("#hc-btn").textContent = t.btn; $("#hc-t").textContent = t.title; $("#hc-s").textContent = t.sub;
    $("#hc-in").placeholder = t.ph; $("#hc-send").textContent = t.send; $("#hc-lang").textContent = t.lang;
    const h = log.querySelector(".hello"); if (h) h.textContent = t.hello;
  }
  $("#hc-lang").onclick = () => { L = L === "ar" ? "en" : "ar"; store.set("hc-lang", L); applyLang(); };

  async function post(body) {
    if (!API) throw new Error("Chat server URL not set");
    const r = await fetch(API, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) });
    const j = await r.json(); if (!r.ok) throw new Error(j.error || r.status); return j;
  }

  // Minimal, safe Markdown for answers: "# heading" (as bold), "* item" bullets, **bold**, *italic*.
  // Builds DOM nodes, never innerHTML.
  const MD = /(\*\*[^*\n]+?\*\*|\*[^*\s](?:[^*\n]*[^*\s])?\*)/;
  function rich(el, text) {
    String(text)
      .replace(/^[ \t]*#{1,6}[ \t]+(.+)$/gm, (_, h) => { h = h.replace(/[*#]/g, "").trim(); return h ? "**" + h + "**" : ""; })
      .replace(/^(\s*)[*-]\s+/gm, "$1• ").split(MD).forEach(part => {
      const bold = /^\*\*[^*\n]+?\*\*$/.test(part), ital = !bold && /^\*[^*\s](?:[^*\n]*[^*\s])?\*$/.test(part);
      if (!bold && !ital) { if (part) el.append(part); return; }
      const n = document.createElement(bold ? "b" : "i"); n.textContent = part.slice(bold ? 2 : 1, bold ? -2 : -1); el.append(n);
    });
  }

  function add(cls, text, sources) {
    const m = document.createElement("div"); m.className = "m " + cls; rich(m, text);
    if (sources && sources.length) {
      const s = document.createElement("div"); s.className = "src"; s.append(T[L].src);
      sources.forEach(d => { if (d.kind === "glossary") return; const a = document.createElement("a"); a.href = "#" + d.id; a.textContent = d.title; s.append(a, " "); });
      if (s.children.length) m.appendChild(s);
    }
    log.appendChild(m); log.scrollTop = log.scrollHeight; return m;
  }
  add("bot hello", T[L].hello); applyLang();

  $("#hc-form").onsubmit = async e => {
    e.preventDefault();
    const q = $("#hc-in").value.trim(); if (!q) return; $("#hc-in").value = "";
    add("user", q);
    // include the last user turn so follow-ups ("it's only the late peaks") still retrieve well
    const wait = add("bot", T[L].think);
    try {
      // The guide is in English: for Arabic questions, get English search keywords first.
      let sq = q;
      if (hasAr(q)) sq = (await post({ action: "keywords", question: q })).keywords || q;
      const prev = history.filter(h => h.role === "user").slice(-1)[0];
      const hits = retrieve((prev && prev.search ? prev.search + " " : "") + sq, 5);
      const j = await post({ question: q, history: history.slice(-6), context: hits.map(d => ({ id: d.id, kind: d.kind, title: d.title, text: d.text.slice(0, 6000) })) });
      wait.remove(); add("bot", j.answer, hits);
      history.push({ role: "user", text: q, search: sq }, { role: "model", text: j.answer });
    } catch (err) { wait.remove(); add("bot err", T[L].err + " (" + err.message + ")" + T[L].err2); }
  };
})();
