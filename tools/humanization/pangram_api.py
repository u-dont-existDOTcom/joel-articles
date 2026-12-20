#!/usr/bin/env python3
"""pangram_api.py - Pangram checks through Joel's API key, run on his laptop.

Joel, 2026-10-03 04:03 UTC: "i have a new pangram key you can use for api:
/mnt/hdd/storage/joel/SSD-offload/Documents/api keys/pangram.txt". That night the dashboard's monthly credits had
run out ("Your monthly credits will refill in 15 days"). Another session was checking on the same account at the
same time, and the dashboard had started showing stale results (`docs/HUMANIZATION-GATE.md`, step 8).

Usage (on the laptop, with Desktop Commander, from the lane folder /home/joel/ai-work/claude-dangerous-lane):
  python3 pangram_api.py probe
  python3 pangram_api.py check TEXTS.json OUTDIR [--ledger FILE] [--names a,b,c] [--expect 4.1] [--windows] [--public] [--article-words N]

`probe` checks the key without creating a billable task. TEXTS.json maps names to texts, as plain text the way
Pangram should see them. A new submission requires its open prediction and final reading
in --ledger FILE (default pangram-ledger.jsonl beside TEXTS.json). Keep the ledger and
reader modules beside this script. For each name, `check` does the following:
- If OUTDIR/cache/<sha256>.json already holds a result for exactly this text, it reuses that result instead of
  paying again.
- Otherwise it POSTs once (model "pangram-4") and saves the task id (OUTDIR/cache/<sha256>.pending.json) before
  polling. A rerun resumes that task instead of posting again. A POST that fails in a way that leaves it unclear
  whether Pangram took it is never retried automatically.
- It polls until the task finishes and saves the whole result, whatever version answered. With --expect, a result of
  another version stops the run after it is saved (so it is never paid for twice). Until 2026-10-22 the tool required
  4.0; the Inner Child lane's gate is 4.1 (Joel's Substack check), and turn 97's first call is there to see which
  version the API answers with.
- It appends one summary line to OUTDIR/results.jsonl: name, sha256 of the text, local word count, the headline,
  fraction_ai, fraction_ai_assisted, fraction_human, version, task id and UTC time.

With --public it asks Pangram for a public page of each result (public_dashboard_link) and puts its link in the summary:
Joel, 2026-10-23 02:29 UTC: "public pangram links are ok." That is the link he gets for a stretch he should look at (E214).
It prints only those summaries; with --windows each line also lists the result's windows (label, confidence, words,
start and end, and the window's text), which is what a reader needs to see what was flagged. The key is read from the
file each run and is never printed, copied or logged.

What may go through the API (Joel, 2026-10-23, E218): "you can check paras or sections with API, not more than like
5-6 paras at a time in general (not half an  article)". A half or a whole article goes through a temporary Substack draft
and its secret preview link, which costs no credits (docs/PANGRAM-PRODUCTION-BUDGET-20261020.md). On 2026-11-02 four halves
of the hypnosis guide and the whole neuro de-armoring article went through the API anyway, about 69,000 words, and Joel
asked: "how are you cehcking the whole guide? that should be done the free way to not waste my pangram credits. which you
said requires my help. why did you forget this?" (gate E325).

Rules audit 2026-11-28, card C07 (approved): "in general" was never a hard count, so more than about six paragraphs or 1,200
words is now a warning (printed to stderr, the check still goes), and `check` refuses, before any POST, only a text that is
half an article or more: with --article-words N (the article's length) a text of N/2 words or more, and when the tool can't
know the article's length (no --article-words) a text of more than 3,000 words. A refusal names the free route; --paid-ok
with his words still lets one through.

The protocol is pangram-humanization-lab's (`src/pangram_lab/pangram4.py`, proven 2026-08-12): x-api-key, an
explicit model, a version check, no automatic POST retry, the task id checkpointed before polling, and a cache
keyed on the text's bytes.

Two keys (Joel, 2026-11-28 21:36 UTC: "i have two pangram api keys, both have credits, so use the one you have now and then
when that runs out you switch to" the second). The key files are tried in order: --key-file PATH (repeatable), else the
lines of --key-files-from FILE (blank lines and # comments skipped), else PANGRAM_KEY_FILES (paths joined by the system's
path separator), else PANGRAM_KEY_FILE or the old default. A POST answered HTTP 402 (no credits; nothing was created)
moves to the next key and sends the same text again with it, once per key; a task is polled with the key that posted it
(its checkpoint names the key's number). Results say which key by number ("key": 2), never its file or its value. The
second key's path stays on his laptop (a --key-files-from file there), since this repository is public.
"""
import argparse, datetime, hashlib, json, os, pathlib, sys, time, urllib.error, urllib.request

BASE = 'https://text.external-api.pangram.com'
MODEL = 'pangram-4'
KEY_FILE = os.environ.get('PANGRAM_KEY_FILE', '/mnt/hdd/storage/joel/SSD-offload/Documents/api keys/pangram.txt')
KEY_FILES = [p for p in os.environ.get('PANGRAM_KEY_FILES', '').split(os.pathsep) if p.strip()] or [KEY_FILE]
KEY_I = 0   # the key in use: an index into KEY_FILES


def key_files_from(path):
    """The key files listed in PATH, one a line, blank lines and # comments skipped."""
    out = []
    for line in pathlib.Path(path).expanduser().read_text(encoding='utf-8').splitlines():
        line = line.strip()
        if line and not line.startswith('#'):
            out.append(line)
    if not out:
        sys.exit('%s lists no key files' % path)
    return out


def key(i=None):
    k = pathlib.Path(KEY_FILES[KEY_I if i is None else i]).expanduser().read_text(encoding='utf-8').strip()
    if not k:
        sys.exit('pangram key file %d of %d is empty' % ((KEY_I if i is None else i) + 1, len(KEY_FILES)))
    return k


def next_key(why):
    """Move to the next key file, saying so on stderr; False when there is none."""
    global KEY_I
    if KEY_I + 1 >= len(KEY_FILES):
        return False
    KEY_I += 1
    print('NOTE: key %d of %d %s; switching to key %d' % (KEY_I, len(KEY_FILES), why, KEY_I + 1), file=sys.stderr, flush=True)
    return True


def request(method, url, body=None, timeout=60, key_i=None):
    data = json.dumps(body, ensure_ascii=False).encode('utf-8') if body is not None else None
    headers = {'x-api-key': key(key_i), 'Accept': 'application/json'}
    if body is not None:
        headers['Content-Type'] = 'application/json'
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            raw = r.read().decode('utf-8')
            return r.status, (json.loads(raw) if raw else {})
    except urllib.error.HTTPError as e:
        raw = e.read().decode('utf-8', errors='replace')
        try:
            return e.code, (json.loads(raw) if raw else {})
        except json.JSONDecodeError:
            return e.code, {'raw': raw[:500]}


def probe():
    """Each key in order: accepted, rejected or out of credits (a GET of no task, which costs nothing)."""
    ok = True
    for i in range(len(KEY_FILES)):
        status, obj = request('GET', BASE + '/task/00000000-0000-0000-0000-000000000000', key_i=i)
        meaning = {200: 'key accepted', 403: 'key accepted (task not ours)', 404: 'key accepted (no such task)',
                   401: 'KEY REJECTED', 402: 'NO CREDITS'}.get(status, 'unexpected')
        print(json.dumps({'key': i + 1, 'of': len(KEY_FILES), 'probe_http': status, 'meaning': meaning}))
        ok = ok and status in (200, 403, 404)
    return ok


def poll(task_id, timeout=300, key_i=None):
    end = time.monotonic() + timeout
    delay = 1.0
    while True:
        status, obj = request('GET', '%s/task/%s' % (BASE, task_id), key_i=key_i)
        if status in (429, 500, 502, 503, 504):
            time.sleep(delay); delay = min(8.0, delay * 2)
        elif status != 200:
            raise RuntimeError('poll HTTP %s: %s' % (status, obj))
        else:
            stage = obj.get('stage') or ''
            if stage == 'STAGE_SUCCESS':
                return obj
            if stage == 'STAGE_FAILED':
                raise RuntimeError('task %s failed: %s' % (task_id, obj))
            time.sleep(2.0)
        if time.monotonic() > end:
            raise RuntimeError('task %s not done after %ss; rerun to resume it (no new POST)' % (task_id, timeout))


MAX_PARAGRAPHS, MAX_WORDS = 6, 1200
# Rules audit 2026-11-28, card C07 (approved), his words (gate E218): "not more than like 5-6 paras at a time in general (not
# half an article)". Six paragraphs or 1,200 words only warns; a refusal is for half an article or more
UNKNOWN_LENGTH_REFUSAL_WORDS = 3000


def _counts(text):
    paras = [p for p in text.split('\n\n') if len(p.split()) >= 8]   # a heading or a list number isn't one
    return len(paras), len(text.split())


def size_warning(text):
    """A warning when TEXT is more than about six paragraphs of eight words or more, or 1,200 words, else None. It never
    stops a check (card C07)."""
    paras, words = _counts(text)
    if paras > MAX_PARAGRAPHS or words > MAX_WORDS:
        return ('%d paragraphs, %d words: more than the usual 5-6 paragraphs or about %d words at a time (Joel, E218: "not '
                'more than like 5-6 paras at a time in general (not half an  article)"); it goes, but check whether a '
                'smaller piece would teach more' % (paras, words, MAX_WORDS))
    return None


def too_big(text, article_words=None):
    """Why TEXT may not go through the API (E218, E325), or None: half an article or more. With ARTICLE_WORDS (the
    article's length) that is N/2 words or more, provided it is also past the warning size; without it, more than 3,000
    words (card C07)."""
    paras, words = _counts(text)
    if article_words:
        half = words * 2 >= article_words and (paras > MAX_PARAGRAPHS or words > MAX_WORDS)
        why = 'half of an article of %d words or more' % article_words
    else:
        half = words > UNKNOWN_LENGTH_REFUSAL_WORDS
        why = "more than %d words, and the article's length isn't known (give --article-words)" % UNKNOWN_LENGTH_REFUSAL_WORDS
    if half:
        return ('%d paragraphs, %d words: %s (Joel, E218: "not more than like 5-6 paras at a time in general (not half an  '
                'article)"). Check it free in a temporary Substack draft and its secret preview link '
                '(docs/PANGRAM-PRODUCTION-BUDGET-20261020.md; E325), or give --paid-ok with his words allowing this one'
                % (paras, words, why))
    return None


def check(texts_path, outdir, names=None, expect=None, show_windows=False, public=False, paid_ok=None, article_words=None, ledger=None):
    texts = json.loads(pathlib.Path(texts_path).read_text(encoding='utf-8'))
    for n in (names or list(texts)):
        w = size_warning(texts[n])
        if w:
            print('NOTE %s: %s' % (n, w), file=sys.stderr)   # a note, not a refusal (rules audit 2026-11-28, card C07)
    big = {n: too_big(texts[n], article_words) for n in (names or list(texts))}
    big = {n: why for n, why in big.items() if why}
    if big and not (paid_ok or '').strip():
        sys.exit('REFUSED, nothing sent:\n' + '\n'.join('  %s: %s' % (n, why) for n, why in big.items()))
    import pangram_ledger
    out = pathlib.Path(outdir)
    cache = out / 'cache'
    fresh = {}
    for name in (names or list(texts)):
        digest = hashlib.sha256(texts[name].encode('utf-8')).hexdigest()
        if not any((cache / (digest + ext)).exists() for ext in ('.json', '.pending.json', '.ambiguous.json')):
            fresh[name] = texts[name]
    pangram_ledger.require_reviews(fresh, ledger, texts_path)
    cache.mkdir(parents=True, exist_ok=True)
    for name in (names or list(texts)):
        text = texts[name]
        sha = hashlib.sha256(text.encode('utf-8')).hexdigest()
        done, pending, ambiguous = cache / (sha + '.json'), cache / (sha + '.pending.json'), cache / (sha + '.ambiguous.json')
        source = 'cache'
        used = None
        if done.exists():
            saved = json.loads(done.read_text(encoding='utf-8'))
            result, used = saved['result'], (int(saved['key']) - 1 if saved.get('key') else None)
        else:
            if ambiguous.exists():
                sys.exit('%s: an earlier POST for this text ended ambiguously (%s); check the account before any new POST' % (name, ambiguous))
            if pending.exists():
                pend = json.loads(pending.read_text(encoding='utf-8'))
                task_id, used = pend['task_id'], int(pend.get('key', 1)) - 1; source = 'resumed'
            else:
                if name not in fresh:
                    sys.exit('cache state changed. Recheck the batch before sending.')
                while True:
                    try:
                        status, obj = request('POST', BASE + '/task', {'text': text, 'public_dashboard_link': bool(public), 'model': MODEL})
                    except (OSError, urllib.error.URLError) as e:
                        ambiguous.write_text(json.dumps({'name': name, 'error': str(e)}), encoding='utf-8')
                        sys.exit('%s: POST failed ambiguously (%s); not retried' % (name, e))
                    if status == 402 and next_key('has no credits left (HTTP 402, nothing created)'):
                        continue   # 402 creates no task, so the same text goes again with the next key
                    break
                if status in (429, 500, 502, 503, 504):
                    ambiguous.write_text(json.dumps({'name': name, 'http': status, 'body': obj}), encoding='utf-8')
                    sys.exit('%s: POST HTTP %s; not retried' % (name, status))
                if status == 402:
                    sys.exit('%s: POST HTTP 402: no credits left on key %d of %d, the last one; nothing was created'
                             % (name, KEY_I + 1, len(KEY_FILES)))
                if status != 200 or not obj.get('task_id'):
                    sys.exit('%s: POST HTTP %s: %s' % (name, status, obj))
                task_id, used = obj['task_id'], KEY_I; source = 'new'
                pending.write_text(json.dumps({'name': name, 'task_id': task_id, 'model': MODEL, 'key': used + 1,
                                               'dashboard_link': obj.get('dashboard_link')}), encoding='utf-8')
            result = poll(task_id, key_i=used)
            if not result.get('dashboard_link'):  # the link may come with the POST's answer rather than the result
                link = json.loads(pending.read_text(encoding='utf-8')).get('dashboard_link')
                if link:
                    result['dashboard_link'] = link
            done.write_text(json.dumps({'name': name, 'task_id': task_id, 'key': used + 1, 'result': result}, ensure_ascii=False),
                            encoding='utf-8')
            pending.unlink()
        line = {'name': name, 'sha256': sha, 'words': len(text.split()), 'headline': result.get('headline'),
                'prediction_short': result.get('prediction_short'), 'fraction_ai': result.get('fraction_ai'),
                'fraction_ai_assisted': result.get('fraction_ai_assisted'), 'fraction_human': result.get('fraction_human'),
                'version': result.get('version'), 'source': source, 'dashboard_link': result.get('dashboard_link'),
                'utc': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}
        if used is not None:
            line['key'] = used + 1
        with open(out / 'results.jsonl', 'a', encoding='utf-8') as f:
            f.write(json.dumps(line, ensure_ascii=False) + '\n')
        if show_windows:
            line['windows'] = [[w.get('label'), w.get('confidence'), w.get('word_count'), w.get('start_index'),
                                w.get('end_index'), w.get('text')] for w in result.get('windows') or []]
        print(json.dumps(line, ensure_ascii=False), flush=True)
        if expect and str(result.get('version')) != expect:
            sys.exit('%s: version %r, expected %s; the result is saved in %s, and nothing after it was sent'
                     % (name, result.get('version'), expect, done))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    pr = sub.add_parser('probe')
    c = sub.add_parser('check'); c.add_argument('texts'); c.add_argument('outdir'); c.add_argument('--names')
    c.add_argument('--ledger', help='open predictions and final reviews for new submissions')
    c.add_argument('--expect', help='stop after a result of another version (it is saved first)')
    c.add_argument('--windows', action='store_true', help="add each result's windows to its printed line")
    c.add_argument('--public', action='store_true', help="ask for a public Pangram page of each new result (its link is printed)")
    c.add_argument('--paid-ok', help="Joel's words allowing a text of half an article or more through the API (E218, E325); "
                   "without them such a text is refused before anything is sent. More than six paragraphs or 1,200 words "
                   "only warns")
    c.add_argument('--article-words', type=int, help="the article's length in words, so half an article can be told; "
                   "without it a text over 3,000 words is refused and one over six paragraphs or 1,200 words warns")
    for sp in (pr, c):
        sp.add_argument('--key-file', action='append', default=[], help='a key file to use, in order (repeatable); the next '
                        'one is used when a POST is answered HTTP 402 (no credits)')
        sp.add_argument('--key-files-from', help='a file listing the key files in order, one a line (kept on his laptop)')
    a = ap.parse_args()
    global KEY_FILES, KEY_I
    if a.key_file or a.key_files_from:
        KEY_FILES, KEY_I = (list(a.key_file) or key_files_from(a.key_files_from)), 0
    if a.cmd == 'probe':
        sys.exit(0 if probe() else 1)
    check(a.texts, a.outdir, a.names.split(',') if a.names else None, a.expect, a.windows, a.public, a.paid_ok, a.article_words, a.ledger)


if __name__ == '__main__':
    main()
