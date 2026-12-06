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
window.ITEMS_1206a = [["d1", "Dose: Take about 400 mg a day, earlier in the day. Why 400 mg? Because that's the only dose that blunted the cortisol response in the stress studies, which used a PS complex rather than plain PS. More wasn't better, since 600 and 800 mg didn't blunt it (Hellhammer, et al, 2004), and 200 mg did nothing either (Hellhammer, et al, 2014).", "f21a18cb7970b755e2940c2bce4687aa6a3cdebb518a62eedae1b72b8ddc4682"], ["dpc1", "Dose: Take about 400 mg a day, earlier in the day. Why 400 mg? Because that's the only dose that blunted the cortisol response in the stress studies, which used a PS complex rather than plain PS. More wasn't better, since 600 and 800 mg didn't blunt it (Hellhammer, et al, 2004), and 200 mg did nothing either (Hellhammer, et al, 2014). When you buy PS, check the label, because phosphatidylcholine (PC) has nearly the same name and it's easy to pick up the wrong bottle. PC is in this protocol too, but as a source of choline (see the uridine section below), so it isn't what we're using to lower cortisol.", "fe85572fd20b2718bbff31dbcafb29b66601a23b576163df8bbb28e73bc7d796"], ["dpf1", "Dose: Take about 400 mg a day, earlier in the day. Why 400 mg? Because that's the only dose that blunted the cortisol response in the stress studies, which used a PS complex rather than plain PS. More wasn't better, since 600 and 800 mg didn't blunt it (Hellhammer, et al, 2004), and 200 mg did nothing either (Hellhammer, et al, 2014). When you buy PS, check the label, because phosphatidylcholine (PC) has nearly the same name and it's easy to pick up the wrong bottle. PC is in this protocol too, but as a source of choline (see the uridine section below), so it isn't what we're using to lower cortisol.\n\nFood instead of capsules: If you'd rather not take capsules, this is one of the few supplements you can get enough of from eating fish. Atlantic mackerel has the most (~480 mg/100g), then herring (~360 mg), with tuna lower (~194 mg). That means a 200g mackerel fillet has roughly 960 mg of PS in it, more than the 400 mg that worked, although it's harder to compare when the PS comes in food and isn't isolated. (Just don't make tuna your daily source, because of the mercury.)", "8cd86211df49b3c002cebeedd2bd4dbf8f77622ff68446f727300a23e3965731"], ["tb1", "Don't mix up PS with phosphatidylcholine (PC) when you're buying supplements, since the names are nearly the same. PS is the one for high cortisol, while PC is one of the protocol's safer nutrients that we use as a source of choline (see the uridine section below). Agmatine is a different tool again, a brake on NMDA/glutamate signaling, which is why it's kept for the Glutamate Shield section and isn't a replacement for either of these.", "cf39ae9db5bfb32c2f32f8fdba7ef16d11ce2fc37cae9ead58185ba17b999b2e"], ["c1", "⚠️ The catch, again: what if your cortisol isn't actually high? Then PS probably won't do much for you. In the main trial, 400 mg calmed the cortisol response to stress in chronically stressed men, but did nothing in men who weren't very stressed, and no group's cortisol went too low (Hellhammer, et al, 2014). Still, the trials mostly didn't check for feeling flat, numb or losing your drive, so if PS does that to you, stop taking it rather than pushing through with a higher dose, since the higher doses didn't work in the earlier study.", "ecd8c370b26d2c9444213febe4c4bbb18cb300632b5b9577abba7ceb0e9b016e"]];
window.__run('b1206a', window.ITEMS_1206a); 'started ' + window.ITEMS_1206a.length;
