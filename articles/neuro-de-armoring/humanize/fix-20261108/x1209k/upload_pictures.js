// upload_pictures.js: the round's new pictures into his Substack, through the image endpoint the editor itself calls
// (POST /api/v1/image with the post's id; the inner child lane's t127 and the bad trips lane's turn 132 did the same).
// Run in a tab of his publication in the desktop app's browser pane, with
//   window.__pics = {post: 181671197, files: [{name, url, sha256}]}
// where each url is the picture in the repository at a pushed commit (raw.githubusercontent.com). Each file's SHA-256
// is checked before it goes up, and the uploaded file is read back from its address and checked again. It changes no
// post: the pictures go into the post only with update.js.
await (async () => {
  const P = window.__pics;
  const hex = async (buf) => [...new Uint8Array(await crypto.subtle.digest('SHA-256', buf))].map((x) => x.toString(16).padStart(2, '0')).join('');
  const out = [];
  for (const f of P.files) {
    const buf = await (await fetch(f.url, {cache: 'no-store'})).arrayBuffer();
    const sha = await hex(buf);
    if (sha !== f.sha256) { out.push({name: f.name, ok: false, why: 'SHA-256 ' + sha}); continue; }
    const dataUrl = await new Promise((res) => { const r = new FileReader(); r.onload = () => res(r.result); r.readAsDataURL(new Blob([buf], {type: 'image/png'})); });
    const resp = await fetch('/api/v1/image', {method: 'POST', credentials: 'include', headers: {'Content-Type': 'application/json'},
                                               body: JSON.stringify({image: dataUrl, postId: P.post})});
    const j = await resp.json().catch(() => ({}));
    if (!resp.ok || !j.url) { out.push({name: f.name, ok: false, status: resp.status, body: JSON.stringify(j).slice(0, 200)}); continue; }
    let back = null;
    try { back = await hex(await (await fetch(j.url, {cache: 'no-store'})).arrayBuffer()); } catch (e) { back = 'unreadable: ' + String(e).slice(0, 60); }
    out.push({name: f.name, ok: true, sha256: sha, bytes: buf.byteLength, url: j.url, width: j.imageWidth, height: j.imageHeight,
              type: j.contentType, uploaded_sha256: back, same: back === sha});
  }
  window.__picsOut = out;
  return out;
})()
