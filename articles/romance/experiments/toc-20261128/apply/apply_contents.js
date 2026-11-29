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
// Phase 2 also makes the five moves he approved on 2026-11-28 at 19:21 UTC (plan.phase2.moves, from add_moves.py), and
// compares the finished outline with the one he approved (plan.phase2.expect_outline) before anything is saved.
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
  const S_text = (j) => (j.text || '') + (j.content || []).map(S_text).join('');
  const tops = (doc) => { const out = []; doc.forEach((node, offset) => out.push({node, pos: offset})); return out; };
  const headings = (doc) => tops(doc).filter((t) => t.node.type.name === 'heading');
  const linkOf = (node) => { let m = null; node.descendants((n) => { const l = n.marks && n.marks.find((x) => x.type.name === 'link'); if (l && !m) m = l; }); return m; };
  const isH = (n) => n.type.name === 'heading';
  const isHr = (n) => n.type.name === 'horizontalRule' || n.type.name === 'horizontal_rule';   // Substack's schema: horizontalRule
  const headingIdx = (all, text) => {
    const ks = [];
    all.forEach((t, i) => { if (isH(t.node) && norm(t.node.textContent) === norm(text)) ks.push(i); });
    if (ks.length !== 1) throw new Error(ks.length + ' headings named ' + text);
    return ks[0];
  };
  // where a heading's blocks end: 'own' stops at the next heading, 'tree' at the next heading of its level or above
  const spanEnd = (all, k, scope) => {
    const lvl = all[k].node.attrs.level;
    let e = k + 1;
    while (e < all.length && !(isH(all[e].node) && (scope === 'own' || all[e].node.attrs.level <= lvl))) e++;
    return e;
  };
  // the document position of a character of a paragraph's text (a straight-quoted copy has the same length)
  const posAt = (para, paraPos, off) => {
    let acc = 0, res = null;
    para.forEach((child, cOff) => {
      if (res !== null) return;
      const len = child.isText ? child.text.length : 0;
      if (child.isText && off <= acc + len) { res = paraPos + 1 + cOff + (off - acc); return; }
      acc += len;
    });
    if (res === null) throw new Error('offset ' + off + ' not in the paragraph');
    return res;
  };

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
    if (ms.trailing_hr_stays) while (end > k + 1 && isHr(all[end - 1].node)) end--;   // a divider marks a break between parts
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
    // 5. the five moves he approved (2026-11-28 19:21 UTC), with the flow fixes that go with them
    const steps = [];
    for (const m of plan.moves || []) {
      const all = tops(tr.doc);
      if (m.op === 'move') {
        const k = headingIdx(all, m.heading);
        let a = k, e = spanEnd(all, k, m.scope);
        while (e > a + 1 && isHr(all[e - 1].node)) e--;            // its trailing divider stays where it is
        if (m.lead_hr && a > 0 && isHr(all[a - 1].node)) a--;       // the divider before it goes along
        const d = m.level - all[k].node.attrs.level;
        const nodes = all.slice(a, e).map((t) => t.node).map((n) => isH(n) && d ? n.type.create(Object.assign({}, n.attrs, {level: n.attrs.level + d}), n.content, n.marks) : n);
        tr.delete(all[a].pos, e < all.length ? all[e].pos : tr.doc.content.size);
        const all2 = tops(tr.doc);
        let at;
        if (m.before_heading) at = all2[headingIdx(all2, m.before_heading)].pos;
        else {
          const j = headingIdx(all2, m.after_part);
          let e2 = spanEnd(all2, j, 'tree');
          while (e2 > j + 1 && isHr(all2[e2 - 1].node)) e2--;
          at = e2 < all2.length ? all2[e2].pos : tr.doc.content.size;
        }
        tr.insert(at, nodes);
        steps.push({op: m.op, heading: m.heading, blocks: nodes.length, level_shift: d});
      } else if (m.op === 'rename') {
        const t = all[headingIdx(all, m.heading)];
        if (linkOf(t.node)) throw new Error('the heading has a link: ' + m.heading);
        tr.replaceWith(t.pos + 1, t.pos + 1 + t.node.content.size, S.text(m.new));
        steps.push({op: m.op, heading: m.heading, new: m.new});
      } else if (m.op === 'level') {
        const t = all[headingIdx(all, m.heading)];
        tr.setNodeMarkup(t.pos, undefined, Object.assign({}, t.node.attrs, {level: m.level}));
        steps.push({op: m.op, heading: m.heading, from: t.node.attrs.level, to: m.level});
      } else if (m.op === 'delete_paragraph') {
        const hits = all.filter((t) => t.node.type.name === 'paragraph' && norm(t.node.textContent) === norm(m.text));
        if (hits.length !== 1) throw new Error(hits.length + ' paragraphs reading ' + m.text);
        tr.delete(hits[0].pos, hits[0].pos + hits[0].node.nodeSize);
        steps.push({op: m.op, text: m.text});
      } else if (m.op === 'insert_text') {
        const hits = all.filter((t) => t.node.type.name === 'paragraph' && norm(t.node.textContent).startsWith(norm(m.paragraph_starts)));
        if (hits.length !== 1) throw new Error(hits.length + ' paragraphs starting ' + m.paragraph_starts);
        const {node, pos} = hits[0];
        const txt = straight(node.textContent), after = straight(m.after);
        const i = txt.indexOf(after);
        if (i < 0 || txt.indexOf(after, i + 1) >= 0) throw new Error('not once in the paragraph: ' + m.after);
        if (txt.includes(straight(m.text).trim())) throw new Error('already there: ' + m.text);
        tr.insert(posAt(node, pos, i + after.length), S.text(m.text));
        steps.push({op: m.op, after: m.after, text: m.text});
      } else if (m.op === 'add_link') {   // a link on words already there; no word changes
        const hits = all.filter((t) => t.node.type.name === 'paragraph' && norm(t.node.textContent).startsWith(norm(m.paragraph_starts)));
        if (hits.length !== 1) throw new Error(hits.length + ' paragraphs starting ' + m.paragraph_starts);
        const {node, pos} = hits[0];
        const txt = straight(node.textContent), w = straight(m.words);
        const i = txt.indexOf(w);
        if (i < 0 || txt.indexOf(w, i + 1) >= 0) throw new Error('not once in the paragraph: ' + m.words);
        tr.addMark(posAt(node, pos, i), posAt(node, pos, i + w.length), S.marks.link.create({href: m.href, target: null, rel: null, class: null}));
        steps.push({op: m.op, words: m.words, href: m.href});
      } else if (m.op === 'replace_text') {   // words inside one text node of a paragraph, its marks kept
        const hits = all.filter((t) => t.node.type.name === 'paragraph' && norm(t.node.textContent).startsWith(norm(m.paragraph_starts)));
        if (hits.length !== 1) throw new Error(hits.length + ' paragraphs starting ' + m.paragraph_starts);
        const {node, pos} = hits[0];
        const txt = straight(node.textContent), o = straight(m.old);
        const i = txt.indexOf(o);
        if (i < 0 || txt.indexOf(o, i + 1) >= 0) throw new Error('not once in the paragraph: ' + m.old);
        const from = posAt(node, pos, i), to = posAt(node, pos, i + o.length);
        const $f = tr.doc.resolve(from), tn = $f.parent.childAfter($f.parentOffset).node;
        if (!tn || !tn.isText || $f.parentOffset - $f.textOffset + tn.nodeSize < to - pos - 1) throw new Error('the words cross a mark: ' + m.old);
        tr.replaceWith(from, to, S.text(m.new, tn.marks));
        steps.push({op: m.op, old: m.old, new: m.new});
      } else if (m.op === 'tidy_dividers') {
        const gone = [];
        for (let i = all.length - 1; i >= 0; i--) {
          if (!isHr(all[i].node)) continue;
          const prev = i > 0 ? all[i - 1].node : null;
          if (!prev || isH(prev) || isHr(prev)) {
            gone.push({after: prev ? (isH(prev) ? 'heading ' : isHr(prev) ? 'divider' : '') + prev.textContent.slice(0, 60) : 'start',
                       before: i + 1 < all.length ? all[i + 1].node.textContent.slice(0, 60) : 'end'});
            tr.delete(all[i].pos, all[i].pos + all[i].node.nodeSize);
          }
        }
        steps.push({op: m.op, removed: gone});
      } else throw new Error('unknown step ' + m.op);
    }
    return {doc: tr.doc, tr, moved: nodes.length, words, steps};
  };

  // the finished outline against the one he approved; the paragraphs whose text changed
  const outlineCheck = (doc) => {
    const want = P().phase2.expect_outline || [];
    const have = headings(doc).map((h) => [h.node.attrs.level, h.node.textContent]);
    const diff = [];
    for (let i = 0; i < Math.max(want.length, have.length); i++) {
      const w = want[i], h = have[i];
      if (!w || !h || w[0] !== h[0] || norm(w[1]) !== norm(h[1])) diff.push({at: i, want: w || null, have: h || null});
    }
    return {headings: have.length, differs: diff.slice(0, 8), same: !diff.length && want.length > 0};
  };
  const textDiff = (before, after) => {
    const bag = (doc) => { const m = new Map(); tops(doc).forEach((t) => { if (!isH(t.node) && t.node.textContent.trim()) { const k = norm(t.node.textContent); m.set(k, (m.get(k) || 0) + 1); } }); return m; };
    const b = bag(before), a = bag(after), gone = [], added = [];
    for (const [k, n] of b) { const d = n - (a.get(k) || 0); for (let i = 0; i < d; i++) gone.push(k); }
    for (const [k, n] of a) { const d = n - (b.get(k) || 0); for (let i = 0; i < d; i++) added.push(k); }
    return {gone, added};
  };
  // every heading with the text just before and just after it, to read each seam the moves made
  const seams = (doc) => {
    const all = tops(doc), out = [];
    all.forEach((t, i) => {
      if (!isH(t.node)) return;
      let j = i - 1, hr = false;
      while (j >= 0 && (isHr(all[j].node) || !all[j].node.textContent.trim())) { if (isHr(all[j].node)) hr = true; j--; }
      let k = i + 1;
      while (k < all.length && !isH(all[k].node) && !all[k].node.textContent.trim()) k++;
      const prev = j >= 0 ? all[j].node : null, next = k < all.length ? all[k].node : null;
      out.push({h: '#'.repeat(t.node.attrs.level) + ' ' + t.node.textContent, hr_before: hr,
                before: prev ? (isH(prev) ? '[heading] ' : '') + prev.textContent.slice(-170) : '',
                after: next ? (isH(next) ? '[heading] ' : '') + next.textContent.slice(0, 170) : ''});
    });
    return out;
  };

  return {
    slug,
    seams: () => window.__phase2Seams || null,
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
      const before = ed.state.doc;
      const r = phase2Doc(ed.state.doc, ed.schema, !!opt.dispatch);
      const rep = report(r.doc);
      const outline = outlineCheck(r.doc);
      if (!outline.same) return {saved: false, dispatched: false, why: 'the outline differs from the one he approved', outline};
      const json = r.doc.toJSON();
      const split = json.content.findIndex((n) => n.type === 'heading' && norm((n.content || []).map((c) => c.text || '').join('')) === norm(P().phase2.split_at_heading));
      if (split < 0) throw new Error('no split heading');
      if (opt.dispatch) {   // after his whole-post check: the same phase 2, on the post itself
        if (rep.links.some((l) => !l.lands) || rep.curly) return {dispatched: false, why: 'a link lands nowhere, or a curly quote is left'};
        ed.view.dispatch(r.tr);
        return {dispatched: true, moved_blocks: r.moved, words: r.words, steps: r.steps, headings: rep.headings.length, outline_same: outline.same};
      }
      localStorage.setItem('romance-contents-phase2', JSON.stringify({at: new Date().toISOString(), split, doc: json}));
      window.__phase2Seams = seams(r.doc);
      return {moved_blocks: r.moved, words: r.words, steps: r.steps, split, blocks: json.content.length, chars: r.doc.textContent.length,
              chars_a: json.content.slice(0, split).map((n) => S_text(n)).join('').length,
              outline_same: outline.same, headings: rep.headings.length, links: rep.links.length,
              not_landing: rep.links.filter((l) => !l.lands), curly: rep.curly, text_changes: textDiff(before, r.doc)};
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
