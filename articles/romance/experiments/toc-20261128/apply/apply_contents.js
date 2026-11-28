// apply_contents.js - his contents picks and answers into the romance post (PLAN.json, make_plan.py), in two phases.
//
// Run in the desktop app's browser pane. First set the plan: window.__contentsPlan = <PLAN.json>. Then:
//   in the post's editor (/publish/post/197034035):
//     await __contents.phase1({dry: true})     -> the report of phase 1's transaction; nothing changes
//     await __contents.phase1()                 -> the same transaction, dispatched (then Update: substack_update.js)
//     await __contents.phase2()                 -> phase 2 applied to a copy of the editor's document (never
//                                                  dispatched here); its JSON goes to localStorage, with its report
//     await __contents.phase2({dispatch: true}) -> after his whole-post check: phase 2 on the post itself
//   in a temporary draft's editor (TEMP title):
//     await __contents.fillDraft('A' | 'B')     -> the draft's document becomes that half of the phase-2 copy
// Phase 1 changes no body words: heading words and levels, two new headings, link targets, one new link on his own
// words, curly quotes straightened. Phase 2 (moves, a new first line, three link words) waits for his whole-post check.
window.__contents = (() => {
  const P = () => { if (!window.__contentsPlan) throw new Error('set window.__contentsPlan first'); return window.__contentsPlan; };
  const editor = () => {
    const ed = [...document.querySelectorAll('.ProseMirror')].map((e) => e.editor).find(Boolean);
    if (!ed) throw new Error('no editor on this page');
    return ed;
  };
  const straight = (s) => s.replace(/[‘’]/g, "'").replace(/[“”]/g, '"');
  const norm = (s) => straight(s).replace(/\s+/g, ' ').trim();
  const slug = (h) => {
    let s = h.replace(/\s+/g, ' ').toLowerCase().replace(/&/g, ' and ');
    s = [...s].map((ch) => {
      const base = ch.normalize('NFKD').replace(/[̀-ͯ]/g, '');
      return base !== ch && base.length === 1 && /[a-z0-9 -]/.test(base) ? base : ch;
    }).join('');
    s = [...s].filter((ch) => /[a-z0-9 -]/.test(ch)).join('');
    return s.replace(/ /g, '-').replace(/-+/g, '-').replace(/^-|-$/g, '');
  };
  const tops = (doc) => { const out = []; doc.forEach((node, offset) => out.push({node, pos: offset})); return out; };
  const headings = (doc) => tops(doc).filter((t) => t.node.type.name === 'heading');
  const linkOf = (node) => { let m = null; node.descendants((n) => { const l = n.marks && n.marks.find((x) => x.type.name === 'link'); if (l && !m) m = l; }); return m; };

  // a heading's new content: plain text, or with the link the old heading had on the words the plan names
  const headingContent = (S, oldNode, text, linkWords) => {
    const link = linkWords ? linkOf(oldNode) : null;
    if (!link) return [S.text(text)];
    const i = text.indexOf(linkWords);
    if (i < 0) throw new Error('link words not in the new heading: ' + linkWords);
    const parts = [];
    if (i > 0) parts.push(S.text(text.slice(0, i)));
    parts.push(S.text(linkWords, [link]));
    if (i + linkWords.length < text.length) parts.push(S.text(text.slice(i + linkWords.length)));
    return parts;
  };

  const report = (doc) => {
    const hs = headings(doc).map((h) => ({level: h.node.attrs.level, text: h.node.textContent}));
    const anchors = new Set(hs.map((h) => slug(h.text)));
    const links = [];
    let curly = 0;
    doc.descendants((n) => {
      if (n.isText) {
        curly += (n.text.match(/[‘’“”]/g) || []).length;
        const l = n.marks.find((m) => m.type.name === 'link');
        if (l && /^#§|%C2%A7/.test(l.attrs.href || '')) links.push({words: n.text, href: l.attrs.href, lands: anchors.has(decodeURIComponent(l.attrs.href).split('#§')[1])});
      }
    });
    return {headings: hs, links, curly};
  };

  const phase1Tr = (ed) => {
    const plan = P().phase1;
    const S = ed.schema;
    const doc = ed.state.doc;
    const hs = headings(doc);
    if (hs.length !== plan.headings.length) throw new Error('the editor has ' + hs.length + ' headings, the plan ' + plan.headings.length);
    const bad = [];
    hs.forEach((h, k) => { const e = plan.headings[k]; if (norm(h.node.textContent) !== norm(e.old) || h.node.attrs.level !== e.old_level) bad.push([k, h.node.textContent, e.old]); });
    if (bad.length) throw new Error('headings differ from the plan: ' + JSON.stringify(bad.slice(0, 5)));
    const ops = [];
    hs.forEach((h, k) => {
      const e = plan.headings[k];
      if (e.new === h.node.textContent && e.level === h.node.attrs.level) return;
      ops.push({pos: h.pos, kind: 'heading', h, e});
    });
    for (const ins of plan.insert_headings) {
      const t = tops(doc).find((x) => x.node.type.name === 'paragraph' && norm(x.node.textContent).startsWith(norm(ins.before)));
      if (!t) throw new Error('no paragraph starting ' + ins.before);
      ops.push({pos: t.pos, kind: 'insert', ins});
    }
    ops.sort((a, b) => b.pos - a.pos);
    const tr = ed.state.tr;
    for (const op of ops) {
      if (op.kind === 'heading') {
        const {h, e} = op;
        tr.setNodeMarkup(h.pos, undefined, Object.assign({}, h.node.attrs, {level: e.level}));
        tr.replaceWith(h.pos + 1, h.pos + 1 + h.node.content.size, headingContent(S, h.node, e.new, e.link_words));
      } else {
        tr.insert(op.pos, S.nodes.heading.create({level: op.ins.level}, S.text(op.ins.text)));
      }
    }
    // link targets, and the one new link on his own words
    const swaps = [];
    tr.doc.descendants((n, pos) => {
      if (!n.isText) return;
      const l = n.marks.find((m) => m.type.name === 'link');
      if (!l) return;
      const href = decodeURIComponent(l.attrs.href || '');
      const to = plan.href_map[href];
      if (to) swaps.push({from: pos, to: pos + n.nodeSize, mark: l, href: to});
    });
    for (const s of swaps) { tr.removeMark(s.from, s.to, s.mark); tr.addMark(s.from, s.to, S.marks.link.create(Object.assign({}, s.mark.attrs, {href: s.href}))); }
    const added = [];
    for (const a of plan.add_links) {
      let done = false;
      tr.doc.descendants((n, pos) => {
        if (done || n.type.name !== 'paragraph' || !norm(n.textContent).startsWith(norm(a.in_paragraph))) return !done;
        const at = straight(n.textContent).indexOf(straight(a.words));
        if (at < 0) throw new Error('words not found: ' + a.words);
        tr.addMark(pos + 1 + at, pos + 1 + at + a.words.length, S.marks.link.create({href: a.href, target: null, rel: null, class: null}));
        added.push({words: a.words, href: a.href});
        done = true;
        return false;
      });
      if (!done) throw new Error('no paragraph starting ' + a.in_paragraph);
    }
    // curly quotes straightened, each mark kept on its own characters (same length, so no position moves)
    const curls = [];
    tr.doc.descendants((n, pos) => { if (n.isText && /[‘’“”]/.test(n.text)) curls.push({pos, n}); });
    for (const c of curls) tr.replaceWith(c.pos, c.pos + c.n.nodeSize, S.text(straight(c.n.text), c.n.marks));
    return {tr, ops: ops.length, swaps: swaps.length, added, curls: curls.length};
  };

  const phase2Doc = (doc, S, live) => {
    const plan = P().phase2;
    // a transform on a copy of the document (a fresh state of the same class), or, live, on the editor's own state
    const ed = editor();
    const tr = live ? ed.state.tr : ed.state.constructor.create({doc, schema: S}).tr;
    const find = (pred) => tops(tr.doc).find(pred);
    // 1. the section that moves: its heading and every block up to the next heading
    const ms = plan.move_section;
    const all = tops(tr.doc);
    const k = all.findIndex((t) => t.node.type.name === 'heading' && norm(t.node.textContent) === norm(ms.heading));
    if (k < 0) throw new Error('no heading ' + ms.heading);
    let end = k + 1;
    while (end < all.length && all[end].node.type.name !== 'heading') end++;
    const from = all[k].pos, to = end < all.length ? all[end].pos : tr.doc.content.size;
    const nodes = all.slice(k, end).map((t) => t.node);
    const moved = nodes.map((n, i) => i === 0 ? n.type.create(Object.assign({}, n.attrs, {level: ms.level}), n.content, n.marks) : n);
    tr.delete(from, to);
    const after = find((t) => t.node.type.name === 'heading' && norm(t.node.textContent) === norm(ms.after_heading));
    if (!after) throw new Error('no heading ' + ms.after_heading);
    tr.insert(after.pos + after.node.nodeSize, moved);
    // 2. the paragraph that moves
    const mp = plan.move_paragraph;
    const para = find((t) => t.node.type.name === 'paragraph' && norm(t.node.textContent).startsWith(norm(mp.starts)));
    if (!para) throw new Error('no paragraph starting ' + mp.starts);
    const pnode = para.node;
    tr.delete(para.pos, para.pos + pnode.nodeSize);
    const before = find((t) => t.node.type.name === 'heading' && norm(t.node.textContent) === norm(mp.before_heading));
    if (!before) throw new Error('no heading ' + mp.before_heading);
    tr.insert(before.pos, pnode);
    // 3. the new first line
    const ip = plan.insert_paragraph;
    const h = find((t) => t.node.type.name === 'heading' && norm(t.node.textContent) === norm(ip.after_heading));
    if (!h) throw new Error('no heading ' + ip.after_heading);
    tr.insert(h.pos + h.node.nodeSize, S.nodes.paragraph.create(null, S.text(ip.text)));
    // 4. the link words that name a renamed heading
    const words = [];
    for (const w of plan.link_words) {
      const hits = [];
      tr.doc.descendants((n, pos) => { if (n.isText && n.marks.some((m) => m.type.name === 'link') && norm(n.text) === norm(w.old)) hits.push({pos, n}); });
      if (hits.length !== 1) throw new Error(hits.length + ' links with the words ' + w.old);
      const {pos, n} = hits[0];
      tr.replaceWith(pos, pos + n.nodeSize, S.text(w.new, n.marks));
      words.push(w);
    }
    return {doc: tr.doc, tr, moved: nodes.length, words};
  };

  return {
    slug,
    report: () => report(editor().state.doc),
    phase1: async (opt) => {
      opt = opt || {};
      const ed = editor();
      if (!/\/publish\/post\/197034035/.test(location.pathname)) throw new Error('not the romance post\'s editor');
      const before = report(ed.state.doc);
      const r = phase1Tr(ed);
      const after = report(r.tr.doc);
      const out = {ops: r.ops, link_targets: r.swaps, added: r.added, curly_nodes: r.curls, before: {headings: before.headings.length, links: before.links.length, curly: before.curly},
                   after: {headings: after.headings, links: after.links, curly: after.curly},
                   not_landing: after.links.filter((l) => !l.lands)};
      if (opt.dry) return out;
      if (out.not_landing.length || after.curly) return Object.assign(out, {dispatched: false, why: 'a link lands nowhere, or a curly quote is left'});
      ed.view.dispatch(r.tr);
      return Object.assign(out, {dispatched: true});
    },
    phase2: async (opt) => {
      opt = opt || {};
      const ed = editor();
      if (opt.dispatch && !/\/publish\/post\/197034035/.test(location.pathname)) throw new Error('not the romance post\'s editor');
      const r = phase2Doc(ed.state.doc, ed.schema, !!opt.dispatch);
      const rep = report(r.doc);
      const json = r.doc.toJSON();
      const split = json.content.findIndex((n) => n.type === 'heading' && norm((n.content || []).map((c) => c.text || '').join('')) === norm(P().phase2.split_at_heading));
      if (split < 0) throw new Error('no split heading');
      if (opt.dispatch) {   // after his whole-post check: the same phase 2, on the post itself
        if (rep.links.some((l) => !l.lands) || rep.curly) return {dispatched: false, why: 'a link lands nowhere, or a curly quote is left'};
        ed.view.dispatch(r.tr);
        return {dispatched: true, moved_blocks: r.moved, words: r.words, headings: rep.headings.length};
      }
      localStorage.setItem('romance-contents-phase2', JSON.stringify({at: new Date().toISOString(), split, doc: json}));
      return {moved_blocks: r.moved, words: r.words, split, blocks: json.content.length, headings: rep.headings, not_landing: rep.links.filter((l) => !l.lands), curly: rep.curly};
    },
    fillDraft: async (half) => {
      const ed = editor();
      const saved = JSON.parse(localStorage.getItem('romance-contents-phase2') || 'null');
      if (!saved) throw new Error('no phase-2 copy in this browser: run phase2() in the post\'s editor first');
      const id = (location.pathname.match(/\/publish\/post\/(\d+)/) || [])[1];
      const d = await (await fetch('/api/v1/drafts/' + id, {credentials: 'include'})).json();
      const title = d.draft_title || '';
      if (d.is_published || !/^TEMP\b|temp, delete after/i.test(title)) throw new Error('not a temporary draft: ' + title);
      const S = ed.schema;
      const all = saved.doc.content;
      const part = half === 'A' ? all.slice(0, saved.split) : all.slice(saved.split);
      const nodes = part.map((j) => S.nodeFromJSON(j));
      const tr = ed.state.tr.replaceWith(0, ed.state.doc.content.size, nodes);
      ed.view.dispatch(tr);
      return {draft: id, title, half, blocks: nodes.length, chars: ed.state.doc.textContent.length};
    },
  };
})();
'apply_contents.js loaded';
