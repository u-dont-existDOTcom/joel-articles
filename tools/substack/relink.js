// relink.js - change where links in a published Substack post point, without touching a word of its text.
//
// The Substack system lane (docs/proposals/2026-11-20-substack-system-HANDOFF.md). Joel, 2026-12-02, on short addresses
// that open nothing and two short addresses for one post: "just change the links to the right urls they are already
// there" and "make sure the other links are updated to those in the posts" (work/substack-system-20261202/OWNER-QUESTIONS.md).
//
// Run in the post's editor tab (/publish/post/<id>), in the desktop app's browser pane, then press Update with
// tools/humanization/substack_update.js (no email):
//   await window.__relink(RULES, {dry: true})   -> the report; nothing changed
//   await window.__relink(RULES)                -> dispatched; the editor saves; then await window.__updateNow()
// RULES is a list of [hostOrUrlPart, newHref]: a link whose host is hostOrUrlPart (a *.u-dont-exist.com name, e.g.
// "music", matches music.u-dont-exist.com) or whose address contains it (anything with a "/" in it) gets newHref;
// newHref null takes the link off and keeps its words.
// Like same_post_links.js, it refuses when the editor's text is not the published post's text (an unpublished edit
// sitting in the draft would go live with Update). The proof is the live post afterwards
// (/api/v1/posts/by-id/<id>: no old address left, the new ones there), never the click.
window.__relink = async (rules, opt) => {
  opt = opt || {};
  const id = (location.pathname.match(/\/publish\/post\/(\d+)/) || [])[1];
  if (!id) return {error: 'open the post\'s editor first'};
  const ed = document.querySelector('.ProseMirror').editor, st = ed.state, tr = st.tr, S = st.schema;
  const rep = {post: id, errors: [], changed: []};
  const norm = t => t.replace(/\s+/g, '');
  const live = await fetch('/api/v1/posts/by-id/' + id, {credentials: 'include'}).then(r => r.json());
  const div = document.createElement('div'); div.innerHTML = (live.post || live).body_html || '';
  div.querySelectorAll('.header-anchor-parent, .image-link-expand, button, style, script').forEach(e => e.remove());
  const liveText = norm([...div.children].filter(e => /^(P|H[1-6]|BLOCKQUOTE|UL|OL)$/.test(e.tagName) && !e.classList.contains('button-wrapper')).map(e => e.textContent).join(''));
  const edParts = []; st.doc.forEach(n => { if (['paragraph', 'heading', 'blockquote', 'bulletList', 'orderedList'].includes(n.type.name)) edParts.push(n.textContent); });
  const edText = norm(edParts.join(''));
  if (edText !== liveText) {
    let k = 0; while (k < edText.length && edText[k] === liveText[k]) k++;
    rep.errors.push('the editor\'s text is not the published post\'s (first difference at character ' + k + ': editor "' + edText.slice(k, k + 50) + '", live "' + liveText.slice(k, k + 50) + '")');
  }
  const target = href => {
    let u; try { u = new URL(href); } catch (e) { return undefined; }
    const host = u.hostname.toLowerCase().replace(/^www\./, '');
    for (const [key, to] of rules) {
      if (key.includes('/') ? href.includes(key) : host === key + '.u-dont-exist.com') return to;
    }
    return undefined;
  };
  st.doc.descendants((n, pos) => {
    if (n.isText) {
      const m = n.marks.find(x => x.type.name === 'link');
      if (!m) return true;
      const to = target(m.attrs.href || '');
      if (to === undefined) return true;
      tr.removeMark(pos, pos + n.nodeSize, m);
      if (to !== null) tr.addMark(pos, pos + n.nodeSize, S.marks.link.create(Object.assign({}, m.attrs, {href: to})));
      rep.changed.push([n.text.slice(0, 40), m.attrs.href, to]);
      return true;
    }
    for (const k of ['href', 'url']) {   // buttons and other nodes that carry an address of their own
      const v = n.attrs && n.attrs[k];
      const to = typeof v === 'string' ? target(v) : undefined;
      if (to === undefined) continue;
      if (to === null) { rep.errors.push('a ' + n.type.name + ' links ' + v + ': taking its link off needs a hand edit'); continue; }
      tr.setNodeMarkup(pos, null, Object.assign({}, n.attrs, {[k]: to}));
      rep.changed.push(['(' + n.type.name + ')', v, to]);
    }
    return true;
  });
  rep.n = rep.changed.length;
  if (rep.errors.length || opt.dry || !rep.n) return rep;
  ed.view.dispatch(tr);
  rep.dispatched = true;
  for (let k = 0; k < 30; k++) {   // wait for the editor to save before anyone presses Update
    await new Promise(r => setTimeout(r, 500));
    const s = [...document.querySelectorAll('button')].map(b => b.innerText.trim()).find(t => /^(Saved|Saving|Unsaved)/.test(t));
    if (s === 'Saved') { rep.saved = true; break; }
  }
  return rep;
};
// On any page of the publication: what each post's live body still has of the old addresses, and has of the new.
window.__relinkCheck = async (ids, rules) => {
  const out = {};
  for (const id of ids) {
    const p = await fetch('/api/v1/posts/by-id/' + id, {credentials: 'include'}).then(r => r.json());
    const html = (p.post || p).body_html || '';
    const hrefs = [...html.matchAll(/href="([^"]+)"/g)].map(m => m[1].replace(/&amp;/g, '&'));
    const old = hrefs.filter(h => rules.some(([key]) => { try { const host = new URL(h).hostname.replace(/^www\./, ''); return key.includes('/') ? h.includes(key) : host === key + '.u-dont-exist.com'; } catch (e) { return false; } }));
    out[id] = {updated_at: (p.post || p).updated_at, old_left: old};
  }
  return out;
};
