// Pangram web-app page helpers (2026-10-18). Paste into the dashboard tab (https://www.pangram.com/dashboard) after any
// reload or navigation, which clears them. window.__run(name, payload) types each item's text into the check box, checks its
// SHA-256, clicks "Check for AI" and logs to window[name]; window.__readC(items, maxPages) reads the results back from the
// history by SHA-256 in the compact form the lane's fill_preds.py takes:
//   [headline, ai likelihood (2 decimals), words, "label, confidence, words; ...", "HH:MM:SS" UTC, "/uuid", [flagged windows]]
// For submission, generate a reviewed payload with pangram_ledger.py prepare; raw arrays are refused.
// The read-only history helpers still accept arrays. __run is based on the source the page held on 2026-10-17; __readC is
// rebuilt from bNNN-read.js and checked against batch 427g's saved results.
// The page runs its timers only while a script call is waiting on it (2026-12-06: a batch left alone had clicked two of
// five texts minutes later). Start __run without awaiting it, then poll window[name] with calls that wait, e.g.
// `await new Promise(r => setTimeout(r, 30000)); JSON.stringify(window[name])`, until it ends with 'end'.
// The web app takes no text under 50 words ("Minimum 50 words required for accurate detection."): its button stays
// disabled and __run logs 'button not ready' (2026-12-07: texts of 43 and 40 words). Count the words before predicting.
// Validate the whole admitted batch before touching the page. A hash only binds
// the bytes; the Python ledger gate checks the editorial evidence. This is an
// accidental-bypass guard, not a signature or a browser-wide permission system.
window.__admittedItems = async function(payload) {
  if (!payload || payload.schema !== 'joel-reviewed-browser-v1' ||
      !Array.isArray(payload.items) || !payload.items.length) {
    throw new Error('run pangram_ledger.py prepare; raw/unchecked browser inputs are refused');
  }
  const seen = new Set();
  const items = [];
  for (const row of payload.items) {
    if (!Array.isArray(row) || row.length !== 4 ||
        row.some(v => typeof v !== 'string' || !v.trim()) ||
        !/^[a-f0-9]{64}$/.test(row[2]) || seen.has(row[0])) {
      throw new Error('invalid reviewed payload row');
    }
    const [key, text, hash, prediction] = row;
    const actual = Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',
      new TextEncoder().encode(text)))).map(b => b.toString(16).padStart(2, '0')).join('');
    if (actual !== hash) throw new Error('reviewed payload hash mismatch: ' + key);
    seen.add(key);
    items.push([key, text, hash, prediction]);
  }
  return items;
};
window.__run = async function(name, payload) {
  window[name] = [];
  const log = m => window[name].push(m);
  let items;
  try { items = await window.__admittedItems(payload); }
  catch (e) { log('REFUSED: ' + e.message); log('end'); return; }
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

// __readF: as __readC, and also returns, for each result, the windows that are not Human High with their words (added
// 2026-12-07; it was defined only in the page until then, so a reload lost it). Result per key:
// [headline, AI likelihood, words, "label, confidence, words; ...", "ISO time Z", "/uuid", [windows below Human High]].
window.__readF = async (items, maxPages) => {
  const want = {}; for (const [k, t, h] of items) want[h] = k;
  const sha = async t => Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(t)))).map(b => b.toString(16).padStart(2, '0')).join('');
  const out = {};
  let url = 'https://web.pangram.com/api/history-list/?limit=20&offset=0';
  for (let p = 0; url && p < (maxPages || 3) && Object.keys(out).length < Object.keys(want).length; p++) {
    const l = await fetch(url, {credentials: 'include'}).then(r => r.json());
    const ds = await Promise.all((l.results || []).map(it => fetch('https://web.pangram.com/api/history/' + it.uuid + '/', {credentials: 'include'}).then(r => r.json()).then(d => [it, d])));
    for (const [it, d] of ds) {
      const k = want[await sha(d.prompt || '')];
      if (!k || out[k]) continue;
      const o = d.response.overall;
      const n = (d.prompt || '').replace(/\n{2,}/g, '\n');
      const words = w => { const s = n.slice(w.start_index, w.end_index).trim(); const x = s.startsWith((w.text || '').trim().slice(0, 30)) ? s : (w.text || '').trim() + '…'; return x.length > 170 ? x.slice(0, 120) + ' ... ' + x.slice(-40) : x; };
      out[k] = [o.headline, Math.round(o.avg_ai_likelihood * 100) / 100, o.word_count,
                (o.windows || []).map(w => w.label + ', ' + w.confidence + ', ' + w.word_count).join('; '),
                new Date(it.timestamp).toISOString().slice(0, 19) + 'Z', '/' + it.uuid,
                (o.windows || []).filter(w => !(w.label === 'Human' && w.confidence === 'High')).map(w => w.label + ' ' + w.confidence + ' (' + w.word_count + ' words): ' + words(w))];
    }
    url = l.next;
  }
  return out;
};

// __runNet (2026-12-08): __run with its waits paced by small network requests instead of timers. When the Browser pane is
// hidden (the owner has an artifact or a file open in the side panel), the page is a background page and its timers
// fire about once a minute: __run then clicks one text a minute and a waiting call times out (a batch of three stalled
// after its first click). Network callbacks are not held back, so this version keeps its pace, and it goes on running
// after the call that started it returns. Start it without awaiting it and poll window[name] with plain reads.
// Never pace the waits on Pangram's own API (web.pangram.com/api/...): a wait that polled the history list was answered
// 429, "Request was throttled", after a few seconds. The site's icon is a static file and is not rate-limited.
// The page can also fetch a batch's texts from the repository's raw files on main (raw.githubusercontent.com allows it),
// so a pushed TEXTS-BATCH.json need not be pasted into the call.
window.__sleepNet = async (ms) => {
  const t = Date.now();
  while (Date.now() - t < ms) { try { await fetch('https://www.pangram.com/favicon.ico?x=' + Math.random(), {cache: 'no-store'}); } catch (e) { await null; } }
};
window.__runNet = async function(name, payload) {
  window[name] = [];
  const log = m => window[name].push(m);
  let items;
  try { items = await window.__admittedItems(payload); }
  catch (e) { log('REFUSED: ' + e.message); log('end'); return; }
  const setter = Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype, 'value').set;
  const sha = async t => Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(t)))).map(b => b.toString(16).padStart(2, '0')).join('');
  const button = () => [...document.querySelectorAll('button[type=submit]')].find(b => /check for ai/i.test(b.innerText));
  const wait = window.__sleepNet;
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
