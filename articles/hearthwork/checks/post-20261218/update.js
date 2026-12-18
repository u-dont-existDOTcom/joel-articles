// update.js: run in the Hearthwork post's editor (https://ibogaqueen.substack.com/publish/post/195715173), in the desktop
// app's browser pane, with window.__planHw = {url, sha256}: UPDATE-PLAN.json (make_update.py) at a pushed commit on
// raw.githubusercontent.com, checked by its SHA-256 before use. Adapted from the neuro de-armoring lane's x1209k/update.js
// (copied, not changed there): the same one transaction, with this post's native blocks (two pictures, the Share button,
// three pull quotes, a Substack note). Builds the transaction and checks it block by block; nothing here changes the
// editor until __hwDispatch().
await (async () => {
  const src = window.__planHw;
  const txt = await (await fetch(src.url, {cache: 'no-store'})).text();
  const sha = async (s) => [...new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s)))]
    .map((x) => x.toString(16).padStart(2, '0')).join('');
  if ((await sha(txt)) !== src.sha256) return {ok: false, why: 'UPDATE-PLAN.json SHA-256 is not the one given'};
  const plan = JSON.parse(txt);
  if (!location.pathname.endsWith('/publish/post/' + plan.post)) return {ok: false, why: 'not post ' + plan.post + '\'s editor'};
  const NATIVE = ['captionedImage', 'button', 'pullquote', 'comment'];
  const ed = [...document.querySelectorAll('.ProseMirror')].map((e) => e.editor).find(Boolean);
  if (!ed) return {ok: false, why: 'no editor'};
  const S = ed.schema;
  const doc = ed.state.doc;
  const out = {ok: false, nodesBefore: doc.childCount};
  if (doc.childCount !== plan.base.nodes) return Object.assign(out, {why: 'the editor has ' + doc.childCount + ' nodes, not ' + plan.base.nodes});
  if ((await sha(JSON.stringify(doc.toJSON()))) !== plan.base.doc_json_sha256) {
    return Object.assign(out, {why: 'the editor document is not the one the plan was made from: something changed the post since 2026-12-18 02:3x'});
  }
  const titleEl = document.querySelector('textarea[placeholder="Title"], input[placeholder="Title"]');
  if (!titleEl || titleEl.value !== plan.title.from) return Object.assign(out, {why: 'the title is not the one the plan was made from', title: titleEl && titleEl.value});
  let parser = S.cached && S.cached.domParser;
  if (!parser) {
    ed.can().setContent('<p>x</p>');   // no dispatch: only builds (and caches) the schema's DOM parser
    parser = S.cached.domParser;
  }
  if (!parser || ed.state.doc !== doc) return Object.assign(out, {why: 'no parser, or the doc changed'});
  const parse = (h) => parser.parse(new window.DOMParser().parseFromString('<!doctype html><body>' + h + '</body>', 'text/html').body).content;
  const old = [];
  doc.forEach((n) => old.push(n));
  const used = new Set();
  const find = (pred, what) => {
    const m = old.filter(pred);
    if (m.length !== 1) throw new Error(what + ': ' + m.length + ' matches in the post');
    if (used.has(m[0])) throw new Error(what + ': used twice');
    used.add(m[0]);
    return m[0];
  };
  const nodes = [];
  const wantLinks = [];
  try {
    for (const it of plan.items) {
      if (it.k === 'html') {
        const f = parse(it.html);
        if (f.childCount !== it.n) throw new Error('a block parsed to ' + f.childCount + ' nodes: ' + it.html.slice(0, 80));
        f.forEach((n) => nodes.push(n));
        const d = new window.DOMParser().parseFromString(it.html, 'text/html');
        d.querySelectorAll('a[href]').forEach((a) => wantLinks.push(a.getAttribute('href')));
      } else if (it.k === 'hr') {
        nodes.push(S.nodes.horizontalRule.create());
      } else if (it.k === 'native' && it.type === 'captionedImage') {
        const n = find((x) => x.type.name === 'captionedImage' && x.firstChild && String(x.firstChild.attrs.src).includes('/images/' + it.file + '_'), 'picture ' + it.file);
        if (!it.swap) { nodes.push(n); continue; }
        // round x1209k: the post's own picture block with its new file (R-section-pictures; UPLOADED.json): the image's
        // src, size, bytes and type, and the "open the picture" address that names the file; every other attribute kept
        const img = n.firstChild;
        if (n.childCount !== 1 || img.type.name !== 'image2') throw new Error('picture ' + it.file + ' is not one image2 (it has a caption?)');
        const a = Object.assign({}, img.attrs, it.swap);
        if (img.attrs.internalRedirect) a.internalRedirect = img.attrs.internalRedirect.replace(encodeURIComponent(img.attrs.src), encodeURIComponent(it.swap.src));
        nodes.push(n.type.create(n.attrs, [img.type.create(a)], n.marks));
      } else if (it.k === 'native' && it.type === 'button') {
        nodes.push(find((x) => x.type.name === 'button' && x.attrs.text === it.text, 'button ' + it.text));
      } else if (it.k === 'native' && it.type === 'pullquote') {
        nodes.push(find((x) => x.type.name === 'pullquote' && x.textContent === it.text, 'pull quote ' + it.text.slice(0, 30)));
      } else if (it.k === 'native' && it.type === 'comment') {
        nodes.push(find((x) => x.type.name === 'comment' && x.attrs.commentId === it.commentId, 'note ' + it.commentId));
      } else throw new Error('an unknown item ' + JSON.stringify(it).slice(0, 80));
    }
  } catch (e) {
    return Object.assign(out, {why: String(e)});
  }
  const oldNatives = old.filter((n) => NATIVE.includes(n.type.name));
  if (oldNatives.some((n) => !used.has(n))) return Object.assign(out, {why: 'not every native block of the post is carried over'});
  const tr = ed.state.tr.replaceWith(0, doc.content.size, doc.content.constructor.from(nodes));
  const after = [];
  tr.doc.forEach((n) => after.push(n));
  out.nodesAfter = after.length;
  if (after.length !== plan.expect.length) return Object.assign(out, {why: after.length + ' nodes after, not ' + plan.expect.length});
  const miss = [];
  after.forEach((n, i) => {
    const [type, text] = plan.expect[i];
    if (n.type.name !== type || (!NATIVE.includes(type) && type !== 'horizontalRule' && n.textContent !== text)) {
      miss.push([i, n.type.name, type, n.textContent.slice(0, 60), text.slice(0, 60)]);
    }
  });
  out.mismatches = miss.slice(0, 8);
  if (miss.length) return Object.assign(out, {why: miss.length + ' blocks differ from the plan'});
  const links = [];
  let boldParas = 0;
  let italic = 0;
  const levels = {};
  tr.doc.descendants((n) => {
    if (n.type.name === 'heading') levels[n.attrs.level] = (levels[n.attrs.level] || 0) + 1;
    if (n.isTextblock) {
      let prev = null;
      let first = true;
      n.forEach((c) => {
        const l = c.marks.find((m) => m.type.name === 'link');
        const href = l ? l.attrs.href : null;
        if (c.isText) {
          if (href && href !== prev) links.push(href);
          if (first && c.marks.some((m) => m.type.name === 'bold')) boldParas += 1;
          if (c.marks.some((m) => m.type.name === 'italic')) italic += 1;
        }
        first = false;
        prev = c.isText ? href : prev;
      });
      return false;
    }
    return true;
  });
  out.counts = {links: links.length, boldParas, italicRuns: italic, levels, natives: after.filter((n) => NATIVE.includes(n.type.name)).length,
                dividers: after.filter((n) => n.type.name === 'horizontalRule').length};
  if (links.length !== wantLinks.length || links.some((h, i) => h !== wantLinks[i])) {
    const i = links.findIndex((h, k) => h !== wantLinks[k]);
    return Object.assign(out, {why: 'the links differ from the plan', at: i, got: links[i], want: wantLinks[i]});
  }
  if (boldParas < plan.counts.bold_labels) return Object.assign(out, {why: 'fewer bold labels than the plan has'});
  const srcs = [];
  tr.doc.forEach((n) => { if (n.type.name === 'captionedImage') srcs.push(n.firstChild.attrs.src); });
  const wantSrcs = plan.items.filter((i) => i.type === 'captionedImage').map((i) => i.swap ? i.swap.src : null);
  if (srcs.length !== wantSrcs.length || wantSrcs.some((w, i) => w && srcs[i] !== w)) return Object.assign(out, {why: 'the pictures are not the plan\'s', srcs});
  out.pictures = srcs.map((s) => s.split('/').pop());
  out.steps = tr.steps.length;
  out.textBefore = doc.textContent.length;
  out.textAfter = tr.doc.textContent.length;
  window.__updHw = {tr, base: doc, ed, title: plan.title};
  // dispatch: only if the document is still the one the transaction was built on, then the title's date
  window.__hwDispatch = async () => {
    const u = window.__updHw;
    if (u.ed.state.doc !== u.base) return {ok: false, why: 'the document changed since the transaction was built'};
    const t = document.querySelector('textarea[placeholder="Title"], input[placeholder="Title"]');
    if (!t || t.value !== u.title.from) return {ok: false, why: 'the title is not the one the plan was made from'};
    u.ed.view.dispatch(u.tr);
    const setter = Object.getOwnPropertyDescriptor(Object.getPrototypeOf(t), 'value').set;
    setter.call(t, u.title.to);
    t.dispatchEvent(new Event('input', {bubbles: true}));
    await new Promise((r) => setTimeout(r, 1500));
    return {ok: u.ed.state.doc.eq(u.tr.doc), title: t.value, textLength: u.ed.state.doc.textContent.length};
  };
  return Object.assign(out, {ok: true});
})()
