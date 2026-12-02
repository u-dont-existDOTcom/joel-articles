#!/usr/bin/env python3
"""run.py - the scaled rewrite test, end to end on the laptop, with no Claude in the loop (2026-12-02).

1. Codex collects 200 pre-2021 Stack Exchange paragraphs (BRIEF-COLLECT.md) unless out/se-paragraphs.json exists.
2. They are split into batches of 20; each batch is rewritten three ways by fresh Codex runs (briefs/plain.md,
   briefs/rules.md, briefs/told.md), each in its own folder so no arm sees another's brief.
3. Each batch's originals and rewrites are checked by themselves through the Pangram API (../pangram_api.py), as soon
   as the batch's three arms are written. Two batches run at a time.
4. DONE is written at the end. Every step skips work already done, so running it again resumes.
"""
import concurrent.futures as cf, json, pathlib, subprocess, sys

W = pathlib.Path(__file__).resolve().parent
API = W.parent / 'pangram_api.py'
KEYS = '/home/joel/ai-work/claude-dangerous-lane/pangram-key-files.txt'
CODEX = ['codex', 'exec', '--skip-git-repo-check', '-s', 'workspace-write', '-c', 'model_reasoning_effort=medium']
ARMS = {'plain': 'P-', 'rules': 'C-', 'told': 'CT-'}


def log(*a):
    print(*a, flush=True)


def codex(folder, brief, net=False):
    cmd = CODEX + (['-c', 'sandbox_workspace_write.network_access=true'] if net else []) + ['-C', str(folder), '-o', str(folder / 'last.md'), '-']
    with open(brief, 'rb') as f, open(folder / 'codex.log', 'wb') as out:
        return subprocess.run(cmd, stdin=f, stdout=out, stderr=subprocess.STDOUT, timeout=3600).returncode


def batch(b):
    paras = json.loads((b / 'paragraphs.json').read_text())
    for arm in ARMS:
        d = b / arm
        d.mkdir(exist_ok=True)
        (d / 'paragraphs.json').write_text(json.dumps(paras, ensure_ascii=False, indent=1))
        (d / 'BRIEF.md').write_text((W / 'briefs' / (arm + '.md')).read_text())
    todo = [a for a in ARMS if not (b / a / 'rewrites.json').exists()]
    with cf.ThreadPoolExecutor(3) as ex:
        list(ex.map(lambda a: codex(b / a, b / a / 'BRIEF.md'), todo))
    texts = dict(paras)
    for arm, p in ARMS.items():
        f = b / arm / 'rewrites.json'
        if not f.exists():
            log(b.name, arm, 'no rewrites.json; skipped')
            continue
        for k, v in json.loads(f.read_text()).items():
            if k in paras:
                texts[p + k] = v
    (b / 'TEXTS.json').write_text(json.dumps(texts, ensure_ascii=False, indent=1))
    if not (b / 'CHECK.done').exists():
        with open(b / 'CHECK.log', 'wb') as out:
            rc = subprocess.run([sys.executable, str(API), 'check', str(b / 'TEXTS.json'), str(b / 'out'), '--expect', '4.1',
                                 '--windows', '--public', '--key-files-from', KEYS], stdout=out, stderr=subprocess.STDOUT).returncode
        if rc == 0:
            (b / 'CHECK.done').write_text('ok\n')
        log(b.name, 'checked, exit', rc)


def main():
    if not (W / 'out' / 'se-paragraphs.json').exists():
        (W / 'out').mkdir(exist_ok=True)
        log('collect: exit', codex(W, W / 'BRIEF-COLLECT.md', net=True))
    rows = json.loads((W / 'out' / 'se-paragraphs.json').read_text())
    bs = []
    for i in range(0, len(rows), 20):
        b = W / 'batches' / ('b%02d' % (i // 20 + 1))
        b.mkdir(parents=True, exist_ok=True)
        if not (b / 'paragraphs.json').exists():
            (b / 'paragraphs.json').write_text(json.dumps({r['id']: r['text'] for r in rows[i:i + 20]}, ensure_ascii=False, indent=1))
        bs.append(b)
    with cf.ThreadPoolExecutor(2) as ex:
        list(ex.map(batch, bs))
    (W / 'DONE').write_text('done\n')
    log('DONE')


if __name__ == '__main__':
    main()
