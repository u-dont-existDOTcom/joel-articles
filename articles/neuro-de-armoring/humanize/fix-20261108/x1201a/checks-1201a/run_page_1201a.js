// The page script for batch checks-1201a: paste into the Pangram dashboard tab (signed in), in one call; it types and
// submits the six texts (window.__run, logging to window.b1201a), then read the results back with
// JSON.stringify(await window.__readIdx(window.ITEMS_1201a)) and save them with ../x1126a/save_gui.py checks-1201a.
// Pangram web-app page helpers (2026-10-18). Paste into the dashboard tab (https://www.pangram.com/dashboard) after any
// reload or navigation, which clears them. window.__run(name, items) types each item's text into the check box, checks its
// SHA-256, clicks "Check for AI" and logs to window[name]; window.__readC(items, maxPages) reads the results back from the
// history by SHA-256 in the compact form the lane's fill_preds.py takes:
//   [headline, ai likelihood (2 decimals), words, "label, confidence, words; ...", "HH:MM:SS" UTC, "/uuid", [flagged windows]]
// items: [[key, text, sha256], ...]. __run is the source the page held on 2026-10-17 (read back from the page); __readC is
// rebuilt from bNNN-read.js and checked against batch 427g's saved results.
window.__run = async function(name, items) {
  window[name] = [];
  const log = m => window[name].push(m);
  const setter = Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype, 'value').set;
  const sha = async t => Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(t)))).map(b => b.toString(16).padStart(2, '0')).join('');
  const button = () => [...document.querySelectorAll('button[type=submit]')].find(b => /check for ai/i.test(b.innerText));
  const wait = ms => new Promise(r => setTimeout(r, ms));
  for (const [k, T, want] of items) {
    for (let j = 0; j < 20 && !(button() && document.querySelector('textarea')); j++) await wait(500);
    const ta = document.querySelector('textarea');
    if (!ta) { log(k + ': no textarea'); break; }
    setter.call(ta, T); ta.dispatchEvent(new Event('input', {bubbles: true}));
    let b = null;
    for (let j = 0; j < 30; j++) { await wait(500); b = button(); if (b && !b.disabled) break; }
    const h = await sha(ta.value);
    if (h !== want) { log(k + ': hash mismatch ' + h); break; }
    if (!b || b.disabled) { log(k + ': button not ready'); break; }
    try { sessionStorage.setItem(k, T); } catch (e) {}
    b.click(); log(k + ': clicked');
    await wait(10000);
  }
  log('end');
};
window.__readC = async (items, maxPages) => {
  const want = {}; for (const [k, t, h] of items) want[h] = k;
  const sha = async t => Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(t)))).map(b => b.toString(16).padStart(2, '0')).join('');
  const out = {};
  let url = 'https://web.pangram.com/api/history-list/?limit=20&offset=0';
  for (let p = 0; url && p < (maxPages || 8) && Object.keys(out).length < Object.keys(want).length; p++) {
    const l = await fetch(url, {credentials: 'include'}).then(r => r.json());
    const ds = await Promise.all((l.results || []).map(it => fetch('https://web.pangram.com/api/history/' + it.uuid + '/', {credentials: 'include'}).then(r => r.json()).then(d => [it, d])));
    for (const [it, d] of ds) {
      const k = want[await sha(d.prompt || '')];
      if (!k || out[k]) continue;
      const o = d.response.overall;
      const n = (d.prompt || '').replace(/\n{2,}/g, '\n');  // window indexes count a blank line as one newline
      const words = w => { const s = n.slice(w.start_index, w.end_index).trim(); return s.startsWith((w.text || '').trim().slice(0, 30)) ? s : (w.text || '').trim() + '…'; };
      out[k] = [o.headline, Math.round(o.avg_ai_likelihood * 100) / 100, o.word_count,
                (o.windows || []).map(w => w.label + ', ' + w.confidence + ', ' + w.word_count).join('; '),
                new Date(it.timestamp).toISOString().slice(11, 19), '/' + it.uuid,
                (o.windows || []).filter(w => w.label !== 'Human').map(w => w.label + ' (' + w.word_count + ' words): ' + words(w))];
    }
    url = l.next;
  }
  return out;
};
'helpers defined';

window.__readIdx = async (items, maxPages) => {
  const want = {}; for (const [k, t, h] of items) want[h] = k;
  const sha = async t => Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(t)))).map(b => b.toString(16).padStart(2, '0')).join('');
  const out = {};
  let url = 'https://web.pangram.com/api/history-list/?limit=20&offset=0';
  for (let p = 0; url && p < (maxPages || 4) && Object.keys(out).length < Object.keys(want).length; p++) {
    const l = await fetch(url, {credentials: 'include'}).then(r => r.json());
    const ds = await Promise.all((l.results || []).map(it => fetch('https://web.pangram.com/api/history/' + it.uuid + '/', {credentials: 'include'}).then(r => r.json()).then(d => [it, d])));
    for (const [it, d] of ds) {
      const k = want[await sha(d.prompt || '')];
      if (!k || out[k]) continue;
      const o = d.response.overall;
      out[k] = {uuid: it.uuid, at: new Date(it.timestamp).toISOString().slice(0, 19) + 'Z', headline: o.headline, ai: o.avg_ai_likelihood, words: o.word_count,
                windows: (o.windows || []).map(w => [w.label, w.confidence, w.word_count, w.start_index, w.end_index])};
    }
    url = l.next;
  }
  return out;
};
'readIdx defined';

window.ITEMS_1201a=[["pair-036-037", "The Problem: Glutamate is the brain's main excitatory neurotransmitter, the signal that tells neurons to fire. Stress floods your brain with it, and your neurons fire too much, kind of like a voltage spike that makes a CPU overheat. This protocol calls a flood like that a \"Glutamate Storm\".\n\nThe Mechanism: When glutamate floods into the neuron, it jams open the NMDA \"doors\" (receptors), which allows calcium to flood in. Calcium at such high levels caused by stress can injure the neurons. Possibly as a protective mechanism, those neurons have been observed (in rats) to pull back their complex interactions with other neurons for up to two weeks after a stressful event (Bonifacino, et al, 2023). It's theorized that chronic stress on neurons also makes them more vulnerable to other toxic insults (Conrad, 2008), which is kind of common sense. What does all that feel like? Although popular neuroscience doesn't communicate this well, neurotransmitters affect different brain regions differently. Under chronic stress, glutamate rises in the part of the amygdala that flags threats (Wilson, 2015), producing anxiety, rage, all that good stuff. Block the NMDA receptors there, and anxious behaviour drops in animals (Boyle, 2013).", "6a3ac23b5a63caf534bac69dcc95aeaa085188f56de5d751117f5792ec562972"], ["b039", "D-serine may also help therapy work, since the learning that therapy depends on needs the NMDA receptor, and that receptor can only open once D-serine (or glycine) fills a spot on it (Wolosker, et al, 1999). The drug that's been tested with therapy, though, is a different one, D-cycloserine (DCS), which works on that same spot. Added to exposure therapy, where you face what you fear a little at a time, DCS gave the therapy a small boost across 21 trials with over 1,000 patients (Mataix-Cols, et al, 2017). Since DCS seems to strengthen whatever you learn in a session, ending the session with the fear down and some sense of mastery lets it (and maybe D-serine) help that new learning stick, while a session that overwhelms you or ends badly can lock in the fear instead (Smits, et al, 2013). That's why the D-Serine Sessions below wait until you can stay under the red line through a session.", "f9869934622aa86f688fdcc375b41beb070e1f1e490e15d402809c47c3ad5e37"], ["b040", "The Fix: The Brake (NAC): NAC (N-acetylcysteine) is meant to turn down how much glutamate gets released into the synapse, in a way that sounds backwards. It gives your brain's support cells cystine, an amino acid they take in by pushing glutamate out in exchange. In rats, that glutamate stays outside the synapse, where it switches on receptors that brake glutamate release (Moran, et al, 2005).", "a3a0bb2b3d762ba664d09ac1ad083ce67f899ad240fa778f62251068c4abda1d"], ["b041", "The Lock (Zinc/Magnesium): These two cut how much calcium gets in through the NMDA doors. Magnesium sits in the doorway and blocks it until the cell gets excited enough to push the magnesium out (Jalali-Yazdi, et al, 2018), so it takes a harder push before calcium gets through. Zinc works differently, mostly by making the door open less often (Amico-Ruvio, et al, 2011).", "4a4525873275d7567a43d82901b332ecdabdfd3216715bfdcc2c2f7ae489851a"], ["b043", "The Governor (Agmatine): Agmatine is the optional \"voltage governor\", since it partly brakes the NMDA doors themselves. It may help when the trouble is more than too much glutamate, with the doors overreacting to it. That's the kind of Glutamate Storm that feels hot, itchy and reactive, often with pain or rumination in it. NAC, zinc, magnesium and L-serine are your daily basics, while agmatine is for when you're going through storms like that, and its cycle rule in Part 3's Glutamate Shield says when to stop.", "c598a30ab486d743f4076391a5d07a328fd8fea5b7ae4fed2cb625f1d9011666"], ["b044", "Important conflict: agmatine and D-serine (or DCS) work against each other. D-serine and DCS are there to help the NMDA receptor do the learning that exposure or EMDR work depends on, and agmatine partly brakes that same receptor. So use agmatine to calm a storm, and keep it away from a D-serine or DCS session, or any session where you're reopening a memory on purpose to change it (the Glutamate Shield's timing rule says how far away).", "d9147071493277bdc54d96056087103d0d4b7688288dc07a912a1a8b4ab8e0c1"]];
window.__run("b1201a", window.ITEMS_1201a); "started " + window.ITEMS_1201a.length;
