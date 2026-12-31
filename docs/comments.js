/* Reader comments adapted from IC-MAGE HCA calibration.
   Copyright (c) 2026 Imperial College London. BSD-3-Clause. See LICENSE. */
(() => {
  "use strict";
  const script = document.currentScript;
  const {root, service, version, library, revision} = script.dataset;
  const main = document.querySelector("main#main");
  const page = script.dataset.page.replace(/^\//, "") || "index.html";
  const preview = service === "/api/comments";
  const loopback = ["127.0.0.1", "localhost"].includes(location.hostname);
  if (!main || !service || location.protocol === "file:") return;
  if (preview && !loopback) return;

  const host = document.createElement("div");
  host.id = "comments-host";
  const ui = host.attachShadow({mode: "open"});
  ui.innerHTML = `
    <link rel="stylesheet">
    <div class="marks"></div><div class="tip" role="status" hidden></div>
    <button class="ask primary" hidden>Comment</button>
    <div class="editor" role="dialog" aria-label="Comment" hidden></div>
    <aside class="panel" aria-label="Tutorial comments" hidden>
      <header>
        <div class="head"><h2>Comments</h2><button class="hide">Close</button></div>
        <p class="small notice"></p>
        <div class="row"><input type="search" aria-label="Search comments" placeholder="Search comments">
          <button class="reload">Refresh</button></div>
        <div class="row"><label><input type="checkbox"> Show resolved</label>
          <button class="toggle text">Hide comments</button></div>
        <div class="error" role="alert" hidden></div>
      </header>
      <div class="items"></div>
    </aside>
    <div class="bar"><button class="pick">Add comment</button><button class="open primary">Show comments</button></div>
  `;
  const $ = selector => ui.querySelector(selector);
  const [marks, tip, ask, editor, panel, pick, open, resolved, search] =
    [".marks", ".tip", ".ask", ".editor", ".panel", ".pick", ".open", "input[type=checkbox]", "input[type=search]"].map($);
  const css = new URL(script.src);
  css.pathname = css.pathname.replace(/\.js$/, ".css");
  $("link").href = css.href;
  const notice = preview
    ? "Local preview. Comments are saved on this computer. Nothing is sent to Google."
    : "Your comment and initials are public. Initials are unverified. Leave out personal or confidential details. " +
      "This browser stores an edit key and retries unsent comments. Deletion removes the public comment. " +
      "IC-MAGE keeps a private copy in Google Sheets with no automatic expiry.";
  function showNotice(container) {
    container.textContent = notice;
    if (preview) return;
    const link = element("a", null, "Contact the moderator");
    link.href = "https://profiles.imperial.ac.uk/pishun.tantivangphaisal20";
    link.target = "_blank";
    link.rel = "noopener noreferrer";
    container.append(" ", link);
  }
  showNotice($(".notice"));
  document.body.append(host);

  // Use text nodes for all reader, moderator and page content.
  function element(tag, cls, text, fn) {
    const e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    if (fn) e.addEventListener("click", fn);
    return e;
  }
  const button = (text, fn, cls) => element("button", cls, text, fn);
  if (loopback) $(".bar").prepend(element("span", "hint", preview ? "Local" : "Google Sheets"));
  const clamp = (n, hi) => Math.max(8, Math.min(n, hi - 8));
  function place(e, x, y) {
    e.style.left = clamp(x, innerWidth - e.offsetWidth) + "px";
    e.style.top = clamp(y, innerHeight - e.offsetHeight) + "px";
  }
  let timer;
  function tell(text) {
    clearTimeout(timer);
    tip.textContent = text;
    tip.hidden = !text;
    timer = setTimeout(() => tip.hidden = true, 5500);
  }

  // Index the article without including duplicated headings in the side menus.
  // Wrap display equations before MathJax replaces the original TeX.
  const equations = new WeakMap();
  const walker = document.createTreeWalker(main, NodeFilter.SHOW_TEXT);
  const nodes = [];
  while (walker.nextNode()) {
    const n = walker.currentNode;
    if (n.data.includes("\\[") && !n.parentElement.closest("code,pre,script")) nodes.push(n);
  }
  for (const node of nodes) {
    const parts = node.data.split(/(\\\[[\s\S]*?\\\])/g);
    node.replaceWith(...parts.map((s, i) => {
      if (i % 2 === 0) return s;
      const e = element("span", "comment-equation", s);
      equations.set(e, s);
      return e;
    }));
  }
  const tidy = value => value.replace(/\s+/g, " ").trim();
  const selector = "h1,h2,h3,h4,p,li,td,th,pre,img,.comment-equation";
  const targets = new Map();
  let heading = "", section = "";
  for (const e of main.querySelectorAll(selector)) {
    if (e.matches("h1,h2,h3,h4")) {
      heading = tidy(e.textContent);
      section = e.id;
    }
    const kind = e.matches("img") ? "figure" : e.matches("pre") ? "code" :
      e.matches("td,th") ? "cell" : equations.has(e) ? "equation" : "text";
    let label = tidy(equations.get(e) || e.textContent);
    if (kind === "figure") label = e.alt || e.getAttribute("src");
    if (kind === "cell") {
      const row = e.closest("tr").cells[0];
      const header = e.closest("table").rows[0].cells[e.cellIndex];
      const context = [...new Set([row, header])].filter(v => v && v !== e);
      label = [...context.map(v => tidy(v.textContent)), label || "(blank cell)"].join(" · ");
    }
    if (!label) continue;
    targets.set(e, {page, section, heading, kind, label: label.slice(0, 420)});
  }
  // A heading may contain the same caption more than once. Its occurrence
  // is reliable only while the article is at the same revision.
  const groups = new Map();
  for (const a of targets.values()) {
    const key = JSON.stringify([a.section, a.kind, a.label]);
    if (!groups.has(key)) groups.set(key, []);
    groups.get(key).push(a);
  }
  for (const group of groups.values()) {
    if (group.length > 1) group.forEach((a, index) => { a.occurrence = index; });
  }
  const target = e => e?.closest?.(selector);
  const onPage = id => /^[\w-]+(?:\/[\w-]+)*\.html$/.test(id);
  const pageName = id => ({"index.html": "Home", "getting-started.html": "Get started",
    "licences.html": "Licences", "tutorials/01-excel-input.html": "Excel input",
    "tutorials/02-build-analysis.html": "Build analysis", "tutorials/03-extract-results.html": "Extract results",
    "tutorials/04-visualise-results.html": "Plot results", "tutorials/errors-and-warnings.html": "Errors and warnings"})[id] || id;

  function selection() {
    const s = getSelection();
    if (!s?.rangeCount || s.isCollapsed) return;
    const r = s.getRangeAt(0);
    const e = target(r.startContainer.nodeType === 1 ? r.startContainer : r.startContainer.parentElement);
    const a = targets.get(e);
    if (!a || !main.contains(r.endContainer) || a.kind === "equation") return;
    const quote = r.toString();
    if (!quote.trim()) return;
    if (quote.length > 8000) { tell("Select a shorter passage to comment on."); return; }
    const across = !e.contains(r.endContainer);
    const before = document.createRange();
    before.selectNodeContents(across ? main : e);
    before.setEnd(r.startContainer, r.startOffset);
    const start = before.toString().length;
    return {...a, start, end: start + quote.length, quote, across};
  }

  function textRange(e, a) {
    const text = e.textContent;
    let start = a.start;
    if (text.slice(start, a.end) !== a.quote) {
      start = text.indexOf(a.quote);
      if (start < 0 || start !== text.lastIndexOf(a.quote)) return;
    }
    const end = start + a.quote.length;
    const tree = document.createTreeWalker(e, NodeFilter.SHOW_TEXT);
    const r = document.createRange();
    let offset = 0;
    while (tree.nextNode()) {
      const n = tree.currentNode;
      if (start >= offset && start < offset + n.length) r.setStart(n, start - offset);
      if (end <= offset + n.length) {
        r.setEnd(n, end - offset);
        return r;
      }
      offset += n.length;
    }
  }

  // A replacement image with the same filename may show different worksheet cells.
  const images = new Map();
  function imageID(e) {
    if (!images.has(e.src)) {
      images.set(e.src, (async () => {
        const result = await fetch(e.src, {mode: "same-origin"});
        if (!result.ok) throw Error("Image unavailable");
        const bytes = await crypto.subtle.digest("SHA-256", await result.arrayBuffer());
        return Array.from(new Uint8Array(bytes), n => n.toString(16).padStart(2, "0")).join("");
      })().catch(() => { images.delete(e.src); return null; }));
    }
    return images.get(e.src);
  }
  async function locate({anchor: a, revision: createdAt}) {
    const matches = [];
    for (const [e, t] of targets) {
      if (t.section !== a.section || t.kind !== a.kind || t.label !== a.label) continue;
      if (a.occurrence !== t.occurrence || (a.occurrence != null && createdAt !== revision)) continue;
      if (a.kind === "figure" && (!a.image || await imageID(e) !== a.image)) continue;
      const range = a.quote && textRange(a.across ? main : e, a);
      if (a.quote && (!range || !e.contains(range.startContainer))) continue;
      matches.push({e, range});
    }
    return matches.length === 1 ? matches[0] : null;
  }

  // Keep each pending operation separate so two tabs cannot overwrite each other's queues.
  const prefix = "icmage-monopile:" + service + ":";
  const queue = prefix + "pending:";
  const read = key => { try { return localStorage.getItem(prefix + key); } catch { return null; } };
  function pending() {
    try {
      return Object.keys(localStorage).filter(k => k.startsWith(queue))
        .map(k => JSON.parse(localStorage.getItem(k))).filter(Boolean);
    } catch { return []; }
  }
  function remember(key, value) {
    try { localStorage.setItem(prefix + key, value); } catch { /* Optional preference. */ }
  }
  function enqueue(op, comment) {
    try {
      if (!read("owner")) {
        const token = Array.from(crypto.getRandomValues(new Uint8Array(24)), b => b.toString(16).padStart(2, "0"));
        localStorage.setItem(prefix + "owner", token.join(""));
      }
      localStorage.setItem(queue + comment.id, JSON.stringify({op, comment}));
    } catch {
      tell("Enable browser storage to send comments. Your changes have not been sent.");
      return;
    }
    remember("initials", comment.by);
    closeEditor(true);
    show(true);
  }
  let comments = [], showing = false, issue = "", busy, draft, picking = false;
  const visible = c => !c.resolved || resolved.checked;
  const tag = c => c.by + (c.number || "") + (c.pending ? " · pending" : "");
  function entries() {
    const waiting = pending();
    const sent = comments.filter(c => !waiting.some(j => j.comment.id === c.id));
    return sent.concat(waiting.filter(j => j.op === "put")
      .map(j => ({...j.comment, mine: true, pending: true})));
  }
  async function request({op, comment}) {
    // Keep a full draft locally. Send only the fields needed for each operation.
    if (op === "delete") comment = {id: comment.id};
    else if (op === "put" && comment.number) {
      comment = {id: comment.id, text: comment.text, website: comment.website};
    }
    const r = await fetch(service, {
      method: "POST", credentials: "omit", headers: {"Content-Type": "text/plain;charset=utf-8"},
      body: JSON.stringify({op, comment, browser: read("owner") || ""}),
      signal: AbortSignal.timeout(18000)
    });
    if (!r.ok) throw Error("Service unavailable");
    return r.json();
  }
  async function sync() {
    if (busy) return busy.then(sync);
    busy = (async () => {
      try {
        issue = "";
        let response;
        for (const job of pending()) {
          const key = queue + job.comment.id;
          // A later job may have been discarded or replaced while the previous request ran.
          if (localStorage.getItem(key) !== JSON.stringify(job)) continue;
          if (job.refused) { issue = job.refused; continue; }
          if (!preview) tell(job.op === "delete" ? "Removing comment…" : "Sending comment…");
          const result = await request(job);
          if (!result.ok && result.retryable) {
            issue = "Not sent. Saved in this browser. Choose Refresh to retry.";
            continue;
          }
          if (!result.ok) {
            issue = String(result.error || "The service refused the comment.") + " Review the unsent change.";
            if (localStorage.getItem(key) === JSON.stringify(job)) {
              localStorage.setItem(key, JSON.stringify({...job, refused: issue}));
            }
            continue;
          }
          // Preserve a newer edit made while the previous submission was in flight.
          if (localStorage.getItem(key) === JSON.stringify(job)) localStorage.removeItem(key);
          response = result;
          tell(job.op === "delete" ? "Comment deleted." : preview ? "Saved on this computer." : "Comment saved.");
        }
        response = response || await request({op: "list"});
        if (!response.ok || !Array.isArray(response.comments)) throw Error("Invalid response");
        comments = response.comments.filter(c => onPage(c?.anchor?.page) && typeof c.text === "string");
      } catch {
        issue = pending().length ? "Not sent. Saved in this browser. Reconnect and choose Refresh to retry."
          : "Cannot reach comments. Choose Refresh to retry.";
      } finally {
        busy = null;
        if (issue) tell(issue);
        await refresh();
      }
    })();
    return busy;
  }
  function show(on) {
    showing = on;
    remember("show", on ? "yes" : "");
    if (!on) panel.hidden = true;
    refresh();
    return on ? sync() : Promise.resolve();
  }

  // Use the position within the original figure, even after a resize or page zoom.
  let places = new Map(), frame, generation = 0, focused;
  function draw() {
    marks.replaceChildren();
    if (picking && hovered) {
      const b = hovered.getBoundingClientRect();
      const outline = element("div", "frame");
      Object.assign(outline.style, {left: b.left + "px", top: b.top + "px", width: b.width + "px", height: b.height + "px"});
      marks.append(outline);
    }
    if (!showing || picking) return;
    const used = [];
    for (const c of entries().filter(visible)) {
      const place = places.get(c.id);
      if (!place) continue;
      const {e, range} = place;
      const b = (range || e).getBoundingClientRect();
      if (b.bottom < 0 || b.top > innerHeight || b.width < 1) continue;
      const clip = e.closest("table,pre")?.getBoundingClientRect();
      const left = Math.max(b.left, clip?.left || 0);
      const right = Math.min(b.right, clip?.right ?? innerWidth);
      if (left >= right) continue;
      let x = left - 46, y = b.top;
      const a = c.anchor;
      if (a.kind === "figure") {
        x = b.left + b.width * a.x - 12;
        y = b.top + b.height * a.y - 12;
      } else if (!c.resolved) {
        const boxes = range ? [...range.getClientRects()] : [b];
        for (const q of boxes) {
          const l = Math.max(q.left, left), w = Math.min(q.right, right) - l;
          if (w < 1 || q.bottom < 0 || q.top > innerHeight) continue;
          const hl = element("div", "hl");
          Object.assign(hl.style, {left: l + "px", top: q.top + "px", width: w + "px", height: q.height + "px"});
          marks.append(hl);
        }
      }
      if (y < -18 || y > innerHeight) continue;
      x = clamp(x, innerWidth - 48);
      while (used.some(([u, v]) => Math.abs(u - x) < 44 && Math.abs(v - y) < 24)) y += 25;
      used.push([x, y]);
      const pin = button(c.number ? tag(c) : "…", () => edit(c, x + 35, y), "pin");
      pin.classList.toggle("done", c.resolved);
      pin.classList.toggle("active", focused === c.id);
      pin.title = c.text;
      pin.setAttribute("aria-label", "Comment " + tag(c) + " · " + c.text.slice(0, 100));
      pin.style.left = x + "px";
      pin.style.top = y + "px";
      marks.append(pin);
    }
  }
  function redraw() {
    cancelAnimationFrame(frame);
    frame = requestAnimationFrame(draw);
  }
  async function refresh() {
    const turn = ++generation;
    const all = entries();
    const here = all.filter(c => c.anchor.page === page);
    const located = await Promise.all(here.map(async c => [c.id, await locate(c)]));
    if (turn !== generation) return;
    places = new Map(located);
    const count = all.filter(c => !c.resolved && !c.pending).length;
    open.textContent = showing ? "Comments (" + count + ")" : "Show comments";
    if (pending().length) open.textContent += " · not sent";
    if (!panel.hidden) list();
    draw();
  }

  function dirty() {
    return draft && draft.area.value !== (draft.c.text || "");
  }
  function closeEditor(force = false) {
    if (!force && dirty() && !confirm("Discard your unsaved changes?")) return false;
    draft = null;
    editor.onkeydown = null;
    editor.hidden = true;
    editor.replaceChildren();
    return true;
  }
  function edit(c, x, y) {
    if (!closeEditor()) return;
    panel.hidden = true;
    ask.hidden = true;
    setPick(false);
    const fresh = !c.id, own = fresh || c.mine;
    const a = c.anchor;
    const area = element("textarea"), row = element("div", "row");
    area.value = c.text || "";
    draft = {c, area};
    editor.append(element("h2", null, fresh ? "Add comment" : tag(c) + (c.resolved ? " · Resolved" : "")),
      element("div", "context", a.heading), element("div", "quote", a.quote || a.label));
    if (own) {
      const label = element("label", null, "Your initials");
      const by = element("input", "initials");
      by.value = c.by || read("initials") || "";
      by.maxLength = 5;
      by.autocomplete = "off";
      by.disabled = !fresh;
      label.append(by);
      area.maxLength = 2000;
      area.placeholder = "Write your comment";
      area.setAttribute("aria-label", "Your comment");
      const trap = element("input", "trap");
      trap.tabIndex = -1;
      trap.autocomplete = "off";
      trap.name = "website";
      trap.setAttribute("aria-hidden", "true");
      const details = element("p", "small");
      showNotice(details);
      editor.append(area, label, trap, details);
      const save = button(fresh ? "Send" : "Save", () => {
        const initials = by.value.trim().toUpperCase(), text = area.value.trim();
        if (!text) { area.focus(); return tell("Write a comment first."); }
        if (!/^\p{L}{1,5}$/u.test(initials)) { by.focus(); return tell("Enter one to five letters."); }
        enqueue("put", {id: c.id || crypto.randomUUID(), text, by: initials, website: trap.value,
          number: c.number, resolved: c.resolved, reply: c.reply,
          anchor: a, version: c.version || version, library: c.library || library, revision: c.revision || revision});
      }, "primary");
      row.append(save);
      editor.onkeydown = ev => {
        if (ev.key === "Enter" && (ev.ctrlKey || ev.metaKey)) { ev.preventDefault(); save.click(); }
      };
    } else editor.append(element("div", "comment", c.text));
    if (c.reply) editor.append(element("p", "reply", "Author reply · " + c.reply));
    row.append(button(own ? "Cancel" : "Close", () => closeEditor()));
    if (own && !fresh) row.append(button("Delete", () => {
      const question = preview ? "Delete this comment?" :
        "Remove this comment from the website? A private copy will remain in Google Sheets.";
      if (confirm(question)) enqueue("delete", c);
    }, "text danger"));
    editor.append(row);
    editor.hidden = false;
    place(editor, x, y);
    (own ? area : row.firstChild).focus({preventScroll: true});
  }

  function list() {
    const items = $(".items");
    items.replaceChildren();
    $(".error").textContent = issue;
    $(".error").hidden = !issue;
    for (const job of pending()) {
      const c = job.comment;
      const action = job.op === "delete" ? "Unsent deletion" : "Unsent comment";
      const message = element("div", "item pending");
      message.append(element("div", "context", action + " · " + (c.number || c.by)),
        element("p", "quote", c.text || c.anchor?.label || ""),
        button("Discard local change", () => {
          if (!confirm("Discard this local change? A request already sent may still be saved.")) return;
          const key = queue + c.id;
          if (localStorage.getItem(key) === JSON.stringify(job)) localStorage.removeItem(key);
          issue = "";
          refresh();
          sync();
        }, "text danger"));
      items.append(message);
    }
    const term = search.value.trim().toLowerCase();
    const rows = entries().filter(c => {
      const a = c.anchor;
      return visible(c) && [tag(c), pageName(a.page), a.heading, a.label, a.quote, c.text, c.reply]
        .join(" ").toLowerCase().includes(term);
    });
    if (!rows.length) items.append(element("p", null, term ? "No matches." : "No comments to show."));
    const files = new Set(rows.map(c => c.anchor.page));
    for (const file of [page, ...[...files].filter(f => f !== page).sort()]) {
      const group = rows.filter(c => c.anchor.page === file);
      if (!group.length) continue;
      items.append(element("h3", null, pageName(file) + (file === page ? " · This page" : "")));
      for (const c of group) {
        const a = c.anchor;
        const item = element("article", "item" + (c.resolved ? " done" : ""));
        const missing = file === page && !places.get(c.id);
        item.append(element("div", "context", [tag(c), c.mine && "Yours", c.resolved && "Resolved", a.heading]
          .filter(Boolean).join(" · ")), element("div", "quote", a.quote || a.label),
          element("div", "comment", c.text));
        if (c.reply) item.append(element("p", "reply", "Author reply · " + c.reply));
        const actions = element("div", "row");
        if (missing) item.append(element("p", "small", "Original location unavailable. The page may have changed."));
        else actions.append(button("Go to", () => go(c)));
        if (c.mine) actions.append(button("Edit", () => edit(c, innerWidth - 395, 70)));
        item.append(actions);
        items.append(item);
      }
    }
  }
  function go(c) {
    const a = c.anchor;
    if (a.page !== page) {
      const url = new URL(root + a.page, location.href);
      url.searchParams.set("comment", c.id);
      location.assign(url);
      return;
    }
    if (c.resolved) resolved.checked = true;
    const place = places.get(c.id);
    if (!place) {
      panel.hidden = false;
      list();
      return tell("Original location unavailable. The comment remains in the list.");
    }
    panel.hidden = true;
    const {e, range} = place;
    const details = e.closest("details");
    if (details) details.open = true;
    e.scrollIntoView({block: "center", inline: "nearest"});
    const pos = (range || e).getBoundingClientRect();
    scrollBy(0, pos.top + (a.y ?? 0.5) * pos.height - innerHeight / 2);
    focused = c.id;
    draw();
    tell(tag(c) + " · " + c.text.slice(0, 130));
    setTimeout(() => { if (focused === c.id) { focused = null; redraw(); } }, 4500);
  }

  let selected, hovered;
  function highlight(e) {
    if (hovered === e) return;
    hovered = e;
    redraw();
  }
  function setPick(on) {
    picking = on;
    highlight(null);
    ask.hidden = true;
    pick.classList.toggle("on", on);
    pick.textContent = on ? "Stop adding" : "Add comment";
    pick.setAttribute("aria-pressed", String(on));
    tell(on ? "Click a figure, cell, equation or passage. Press Esc to cancel." : "");
    redraw();
  }
  const inside = ev => ev.composedPath().includes(host);
  $(".hide").onclick = () => { panel.hidden = true; open.focus(); };
  $(".toggle").onclick = () => show(false);
  $(".reload").onclick = () => sync();
  resolved.onchange = () => { list(); draw(); };
  search.oninput = list;
  open.onclick = () => {
    if (!closeEditor()) return;
    setPick(false);
    panel.hidden = !panel.hidden;
    if (!panel.hidden) { show(true); search.focus({preventScroll: true}); }
  };
  pick.onclick = () => {
    if (!closeEditor()) return;
    panel.hidden = true;
    setPick(!picking);
    getSelection()?.removeAllRanges();
  };
  ask.onmousedown = ev => ev.preventDefault();
  ask.onclick = () => {
    if (!selected) return;
    getSelection()?.removeAllRanges();
    edit({anchor: selected}, ask.offsetLeft, ask.offsetTop);
  };
  main.addEventListener("pointermove", ev => {
    if (picking) {
      const e = target(ev.target);
      highlight(targets.has(e) ? e : null);
    }
  });
  main.addEventListener("pointerleave", () => highlight(null));
  addEventListener("mousedown", ev => { if (!inside(ev)) ask.hidden = true; }, true);
  function offer(ev) {
    if (picking || inside(ev) || draft || !panel.hidden) return;
    selected = selection();
    ask.hidden = !selected;
    if (selected) {
      const b = getSelection().getRangeAt(0).getBoundingClientRect();
      place(ask, ev.clientX ?? b.left, (ev.clientY ?? b.bottom) + 8);
    }
  }
  addEventListener("mouseup", ev => { if (ev.button === 0 && !inside(ev)) offer(ev); });
  addEventListener("keyup", ev => { if (ev.shiftKey && !inside(ev)) offer(ev); });
  main.addEventListener("click", async ev => {
    if (!picking) { panel.hidden = true; return; }
    ev.preventDefault();
    ev.stopImmediatePropagation();
    const e = target(ev.target);
    if (!targets.has(e)) return;
    const a = {...targets.get(e)};
    setPick(false);
    if (a.kind === "figure") {
      const b = e.getBoundingClientRect();
      a.x = Math.min(1, Math.max(0, (ev.clientX - b.left) / b.width));
      a.y = Math.min(1, Math.max(0, (ev.clientY - b.top) / b.height));
      a.image = await imageID(e);
      if (!a.image) return tell("Could not verify this figure. Reload the page and try again.");
    }
    edit({anchor: a}, ev.clientX + 12, ev.clientY + 8);
  }, true);
  addEventListener("keydown", ev => {
    if (ev.key !== "Escape") return;
    if (draft) closeEditor();
    else if (picking) setPick(false);
    else { panel.hidden = true; ask.hidden = true; }
  });
  addEventListener("beforeunload", ev => { if (dirty()) ev.preventDefault(); });
  addEventListener("scroll", redraw, true);
  addEventListener("resize", redraw);
  document.addEventListener("toggle", redraw, true);
  new ResizeObserver(redraw).observe(main);
  addEventListener("online", () => { if (pending().length) sync(); });
  addEventListener("focus", () => { if (showing && !busy && !draft) sync(); });
  setInterval(() => { if (showing && !busy && !draft && !document.hidden) sync(); }, 120000);

  const wanted = new URLSearchParams(location.search).get("comment");
  if (wanted || read("show") || pending().length) {
    show(true).then(() => {
      if (!wanted) return;
      const c = entries().find(item => item.id === wanted);
      if (!c) return tell("This comment is unavailable.");
      if (document.readyState === "complete") go(c);
      else addEventListener("load", () => go(c), {once: true});
    });
  }
})();
