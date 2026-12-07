#!/usr/bin/env python3
"""Push the lane in one step (turn 76; Joel, 2026-10-19 00:55 UTC: "it took you 14m to put one line in... def need
to fix that right?").

  python3 tools/humanization/lane_push.py "Commit subject" --mailbox "2026-11-01 22:27" [--article inner-child-therapy]
                                           [--add PATH ...] [--pr "Pull request title" --pr-body FILE] [--unread-ok "why"]
  python3 tools/humanization/lane_push.py --lesson-id gut     the next free lesson name for the lane today, such as
                                                              gut-2026-11-06e (docs/lessons/README.md)

1. registers the article's artifacts (scripts/register_article_artifacts.py --write), stages the article folder,
   articles/INDEX.json and any --add paths, and commits with the subject, adding the trailer lines in
   $LANE_COMMIT_TRAILERS (one per line) when it's set;
2. drops INDEX entries for article files that no longer exist (the pre-push hook refuses them), registers again,
   sets the article's CURRENT-STATE.md hash, and commits that as "INDEX hash" when anything changed;
3. runs CI's checks first (.github/workflows/content-integrity.yml) with CI's bare Python (`-S`: no installed packages),
   the unit tests whenever tests/, tools/ or scripts/ changed, and stops before the push when one fails;
4. pushes HEAD to origin (the pre-push hook runs as usual);
5. with --pr, opens a pull request into main when none is open for the branch, or names the open one;
6. says whether the branch's open pull request can merge, and when main has moved past it with a conflict, says so
   (Joel, 2026-10-22 21:41 UTC: "the pr has conflicts"; main had taken another lane's pull request after the merge).

Before any of that, the mailbox (AGENTS.md, "Suggested fixes from other projects"; Joel, 2026-10-31: "can we make sure
you always check what is addressed to you in each turn? like checking ur mailbox? every lane should have its mailbox
checked right"): --mailbox names the turn by its first clock reading, and tools/humanization/lane_mailbox.py must have a
complete check of that turn on record (every place read, or unreachable with what failed and when it will be retried, and
every new item with an outcome or a next step). Without it nothing is committed or pushed. A place that can't be read
never stops a push once it is recorded that way.

Then the comparison gate (gate E284): for every COMPARE-GATE.json in the article's folder, every paragraph
of the article must be his as published, his own words, or read beside his text by a comparative read at its present
words, and every finding of severity 2 or 3 still in it needs a fate (tools/humanization/compare_read.py gate). On a
failure nothing is committed or pushed, unless --unread-ok "reason" is given; the reason goes into the commit message.
Joel, 2026-10-28 16:05 UTC, after the hypnosis guide had become "too incomprehensible" through rewrites nobody read
beside his text: "let's repair the process durably so that can't happen again also". An article with a lane folder of
rewritten text (a HUMANIZED-*.md) and no COMPARE-GATE.json gets a warning.

Then the lane's integration with main (gate E339; Joel, 2026-11-03 22:02 UTC: "i want to make sure each lane is feeding
into and reading from the same place so i don't duplicate work", and 2026-11-04 00:37 UTC: "make sure no other lane can
make the same mistake you made next time"). The gut lane had branched from main, never merged it again, pushed with
plain `git push`, opened no pull request, and changed a shared test that the bad-trips lane's open pull request had
changed the same day. So, before anything is committed:
  - main must be merged: `origin/main` (fetched now) has to be in HEAD's history, or nothing is pushed;
  - the branch needs a pull request: one open already, or --pr TITLE --pr-body FILE to open it;
  - a shared file this branch changes (tools/, docs/, tests/, scripts/, .github/, AGENTS.md, SKILL.md) that another
    open pull request also changes stops the push until --overlap-ok "how this builds on theirs" says how the two fit
    (read their change first: gh api repos/OWNER/REPO/pulls/N/files);
  - the pre-push hook is installed if it isn't (tools/humanization/git-hooks/pre-push), and the push carries
    LANE_PUSH=1, so a plain `git push` from a lane is refused by the hook.
A place GitHub can't be reached for prints what failed and doesn't stop the push (as the mailbox does).

Lessons go to main the turn they are made (Joel, 2026-11-05 15:15 UTC: "make sure you merge lessons with main branch so
everyone is sharing always"). A lesson that waits in an open pull request is shared with nobody: the bad trips lane's
E360, E361, docs/MAKING-SENSE.md and O68 sat in its pull request #280 for a day while other lanes worked without them. So
a branch that changes a shared file against main (tools/, docs/, tests/, scripts/, .github/, AGENTS.md, SKILL.md) is
pushed with --merge: after the push, once its pull request's checks on the pushed commit have finished green, it is
merged into main (a merge commit, as Joel merges), and every lane takes it at its next turn's merge of main (E339).
--no-merge "why" pushes without merging, for a change that must wait (its tests fail, or it needs Joel's decision); the
reason is printed and goes in the commit message. A branch with no shared change needs neither: article work waits for
Joel's merge as before.

It prints the pushed commit, which the browser's raw.githubusercontent.com fetches use.
"""
import argparse
import hashlib
import json
import os
import pathlib
import re
import subprocess
import sys
import time

REPO = pathlib.Path(__file__).resolve().parents[2]


def run(cmd, check=True, timeout=600):
    r = subprocess.run(cmd, cwd=REPO, capture_output=True, text=True, timeout=timeout)
    if check and r.returncode:
        sys.exit('failed (%d): %s\n%s%s' % (r.returncode, ' '.join(cmd), r.stdout[-3000:], r.stderr[-3000:]))
    return r


def register(article):
    run([sys.executable, 'scripts/register_article_artifacts.py', '--article', article, '--write'], timeout=300)


def prune(article):
    """Drop registered files of ARTICLE that are gone, register again, and set its CURRENT-STATE.md hash."""
    ip = REPO / 'articles/INDEX.json'
    pre = 'articles/%s/' % article
    index = json.loads(ip.read_text(encoding='utf-8'))
    gone = 0
    for a in index['articles']:
        arts = a.get('additional_artifacts')
        if isinstance(arts, list):
            keep = []
            for x in arts:
                path = x.get('path') if isinstance(x, dict) else x
                if path and path.startswith(pre) and not (REPO / path).exists():
                    gone += 1
                    continue
                keep.append(x)
            a['additional_artifacts'] = keep
    ip.write_text(json.dumps(index, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    register(article)
    index = json.loads(ip.read_text(encoding='utf-8'))
    for a in index['articles']:
        cs = (a.get('authority') or {}).get('current_state') or {}
        if cs.get('path') == pre + 'CURRENT-STATE.md':
            cs['sha256'] = hashlib.sha256((REPO / cs['path']).read_bytes()).hexdigest()
    ip.write_text(json.dumps(index, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    return gone


def compare_gate(article, unread_ok=None):
    """Run every COMPARE-GATE.json of ARTICLE's folder (compare_read.py gate); stop on a failure unless UNREAD_OK gives a
    reason. Returns the note for the commit message, or ''."""
    folder = REPO / 'articles' / article
    configs = sorted(folder.rglob('COMPARE-GATE.json'))
    if not configs:
        if any(folder.rglob('HUMANIZED-*.md')):
            print('warning: articles/%s has rewritten text (HUMANIZED-*.md) and no COMPARE-GATE.json, so nothing checks '
                  'that every rewritten paragraph was read beside his text (docs/FIXING-AN-ARTICLE.md section 5)' % article)
        return ''
    failed = []
    for c in configs:
        r = run([sys.executable, 'tools/humanization/compare_read.py', 'gate', '--config', str(c.relative_to(REPO))],
                check=False, timeout=300)
        print(r.stdout.strip()[-3000:])
        if r.returncode:
            failed.append(str(c.relative_to(REPO)))
    if failed and not unread_ok:
        sys.exit('not committed or pushed: the comparison gate failed for %s. Read the unread paragraphs beside his text '
                 '(compare_read.py) and give every open finding a fate, or push anyway with --unread-ok "why"'
                 % ', '.join(failed))
    return ('Unread-ok (the comparison gate failed for %s): %s' % (', '.join(failed), unread_ok)) if failed else ''


def trailer_note(env):
    """Lesson bad-trips-2026-11-24v: a line to print when a Claude session commits without its trailer lines. The bad
    trips lane's commits of turns 63 to 66 went out without them: the variable had been set in an earlier command, and a
    shell command's environment doesn't carry to the next one. '' when the trailers are set or no Claude session runs this."""
    if env.get('LANE_COMMIT_TRAILERS', '').strip():
        return ''
    if env.get('CLAUDE_CODE_SESSION_ID') or env.get('CLAUDECODE'):
        return ('NO TRAILERS: this commit has no attribution lines. Set LANE_COMMIT_TRAILERS in the same command as '
                'lane_push.py (LANE_COMMIT_TRAILERS=$\'line one\\nline two\' python3 tools/humanization/lane_push.py ...); '
                'a variable exported in an earlier command is gone (lesson bad-trips-2026-11-24v)')
    return ''


def commit(subject, paths, note=''):
    run(['git', 'add', '-A'] + paths)
    if run(['git', 'diff', '--cached', '--quiet'], check=False).returncode == 0:
        return False
    msg = subject + ('\n\n' + note if note else '')
    trailers = os.environ.get('LANE_COMMIT_TRAILERS', '').strip()
    if trailer_note(os.environ):
        print(trailer_note(os.environ))
    if trailers:
        msg += '\n\n' + trailers
    run(['git', 'commit', '-q', '-m', msg])
    return True


def preflight():
    """CI's checks with CI's bare Python, so a push that would fail there stops here. On 2026-10-22 a new test needed
    BeautifulSoup, which the workflow doesn't install; it passed here and failed only in CI.

    The checks run on the working tree, so a change to tools/, tests/ or scripts/ left out of the commit would pass here
    and fail in CI (2026-10-23: a test went in without the tool change it tests). Such a change stops the push."""
    left = run(['git', 'status', '--porcelain', '--', 'tools', 'tests', 'scripts']).stdout.strip()
    if left:
        sys.exit('not pushed: tools/, tests/ or scripts/ have changes the commit leaves out, which the checks would run '
                 'against:\n%s\nadd them with --add, or set them aside' % left)
    branch = run(['git', 'rev-parse', '--abbrev-ref', 'HEAD']).stdout.strip()
    base = next((b for b in ('origin/' + branch, 'origin/main')
                 if run(['git', 'rev-parse', '--verify', '-q', b], check=False).returncode == 0), None)
    changed = run(['git', 'diff', '--name-only', base, 'HEAD']).stdout.split() if base else ['tests/']
    py = [sys.executable, '-S']
    if any(p.startswith(('tests/', 'tools/', 'scripts/')) for p in changed):
        run(py + ['-m', 'unittest', 'discover', '-s', 'tests'], timeout=900)
    for cmd in (['scripts/validate_content_repository.py', '--root', '.'],
                ['scripts/validate_article_architecture_maps.py', '--root', '.'],
                ['scripts/audit_codex_github.py', '--root', '.', '--fail-on', 'error']):
        run(py + cmd, timeout=300)


def mergeable(tries=6):
    """The open pull request's state for this branch: GitHub works out mergeability after a push, so ask a few times."""
    branch = run(['git', 'rev-parse', '--abbrev-ref', 'HEAD']).stdout.strip()
    owner, repo = owner_repo()
    r = run(['gh', 'api', 'repos/%s/%s/pulls?state=open&head=%s:%s' % (owner, repo, owner, branch),
             '--jq', '.[0].number // empty'], check=False)
    num = r.stdout.strip()
    if not num:
        return 'no open pull request for ' + branch
    state = ''
    for i in range(tries):
        state = run(['gh', 'api', 'repos/%s/%s/pulls/%s' % (owner, repo, num), '--jq',
                     '(.mergeable|tostring) + " " + .mergeable_state + " " + .html_url'], check=False).stdout.strip()
        if state and not state.startswith('null'):
            break
        time.sleep(5)
    if state.startswith('false'):
        return 'pull request %s CANNOT MERGE (%s): merge origin/main into the branch and push again' % (num, state)
    return 'pull request %s: mergeable %s' % (num, state)


def owner_repo():
    url = run(['git', 'remote', 'get-url', 'origin']).stdout.strip()
    m = re.search(r'github\.com[:/]+([^/]+)/([^/]+?)(?:\.git)?/?$', url) or re.search(r'/([^/]+)/([^/]+?)(?:\.git)?/?$', url)
    return m.group(1), m.group(2)


def pull_request(title, body_file):
    branch = run(['git', 'rev-parse', '--abbrev-ref', 'HEAD']).stdout.strip()
    owner, repo = owner_repo()
    r = run(['gh', 'api', 'repos/%s/%s/pulls?state=open&head=%s:%s' % (owner, repo, owner, branch),
             '--jq', '.[] | (.number|tostring) + " " + .html_url'])
    if r.stdout.strip():
        return 'open already: ' + r.stdout.strip().split('\n')[0]
    r = run(['gh', 'api', 'repos/%s/%s/pulls' % (owner, repo), '-f', 'title=' + title, '-f', 'head=' + branch,
             '-f', 'base=main', '-F', 'body=@' + str(pathlib.Path(body_file).resolve()),
             '--jq', '(.number|tostring) + " " + .html_url'])
    return 'opened: ' + r.stdout.strip()


SHARED_PREFIXES = ('tools/', 'docs/', 'tests/', 'scripts/', '.github/')
SHARED_FILES = ('AGENTS.md', 'SKILL.md', 'articles/AGENTS.md', 'articles/BUILT-ON.json', 'ARTICLE-META-MAP.md')
NOT_SHARED = ('state/MAILBOX.json', 'articles/INDEX.json')   # every lane writes these; their merges are mechanical
HOOK = REPO / 'tools' / 'humanization' / 'git-hooks' / 'pre-push'


BUILT_ON = REPO / 'articles' / 'BUILT-ON.json'


def built_on_lines(article, path=None):
    """What the pushed article is built on, and what is built on it (articles/BUILT-ON.json), printed at every push so
    neither side's lane has to be told (lesson toc-2026-11-24b; Joel, 2026-11-24 21:05 UTC: "whenever i change those
    you should also think to merge the changes into this one (and i shouldn't have to tell you this either, right?)")."""
    try:
        edges = json.loads(pathlib.Path(path or BUILT_ON).read_text(encoding='utf-8')).get('edges', [])
    except (OSError, ValueError, AttributeError):
        return []
    out = []
    for e in edges:
        src, dst = e.get('source'), e.get('built_on_it')
        last = e.get('last_brought_in_line')
        last = (last.get('what') if isinstance(last, dict) else last) or 'never recorded'
        where = (e.get('sections') or {}).get('ids') or 'sections not listed yet'
        if article == src:
            out.append('%s is built on %s%s: carry this turn\'s changes to %s into it, or put them to Joel '
                       '(docs/FIXING-AN-ARTICLE.md, section 1, item 6; articles/BUILT-ON.json)'
                       % (dst, src, '' if e.get('registered', True) else ' (not registered here yet)', src))
        elif article == dst:
            out.append('%s is built on %s (%s); last brought in line: %s. Before its next edit, bring in what changed in %s '
                       'since then (docs/FIXING-AN-ARTICLE.md, section 1, item 6; articles/BUILT-ON.json)'
                       % (dst, src, where, last, src))
    return out


def shared(paths):
    """The paths every lane reads from: the shared rules and tools, not an article's own folder."""
    return sorted({p for p in paths if p not in NOT_SHARED and (p.startswith(SHARED_PREFIXES) or p in SHARED_FILES)})


def overlaps(mine, others):
    """{pr number: [shared files both change]} for the other open pull requests; others is {number: (branch, files)}."""
    mine = set(shared(mine))
    out = {}
    for num, (_, files) in sorted(others.items()):
        both = sorted(mine & set(shared(files)))
        if both:
            out[num] = both
    return out


MAILBOX_DRIVER = 'python3 tools/humanization/mailbox_merge.py %O %A %B'


def install_merge_driver():
    """The mailbox's merge driver in this clone's config (.gitattributes names it): every lane appends to
    state/MAILBOX.json, and every merge conflicted there until 2026-11-04. Returns what was done, or ''."""
    have = run(['git', 'config', '--get', 'merge.lane-mailbox.driver'], check=False).stdout.strip()
    if have == MAILBOX_DRIVER:
        return ''
    run(['git', 'config', 'merge.lane-mailbox.name', 'the union of the lanes\' mailbox records'], check=False)
    run(['git', 'config', 'merge.lane-mailbox.driver', MAILBOX_DRIVER], check=False)
    return 'set the mailbox merge driver (tools/humanization/mailbox_merge.py)'


def install_hook():
    """The pre-push hook and the mailbox merge driver, set in this clone when they aren't. Returns what was done, or ''."""
    return '; '.join(x for x in (link_hook(), install_merge_driver()) if x)


def link_hook():
    """The pre-push hook, linked into this clone's hooks folder when it isn't there (E158 asked for it once per clone,
    and the gut lane's clone never had it, 2026-11-03). Returns what was done, or ''."""
    gd = run(['git', 'rev-parse', '--git-common-dir'], check=False).stdout.strip()
    if not gd:
        return ''
    hooks = (REPO / gd if not pathlib.Path(gd).is_absolute() else pathlib.Path(gd)) / 'hooks'
    target = hooks / 'pre-push'
    if target.exists() and target.resolve() == HOOK.resolve():
        return ''
    hooks.mkdir(parents=True, exist_ok=True)
    if target.exists() or target.is_symlink():
        target.rename(target.with_name('pre-push.before-lane-push'))
    target.symlink_to(HOOK.resolve())
    return 'installed the pre-push hook in %s' % hooks


def main_gate():
    """Refuse unless origin/main, fetched now, is merged into HEAD. Returns a warning when main can't be fetched.
    The fetch names its destination: a clone whose fetch refspec covers only its lane branch (the Inner Child lane's
    laptop clone, 2026-11-04) took "git fetch origin main" into FETCH_HEAD alone and kept an origin/main weeks old, so
    this gate passed against that old main and the overlap check counted every shared file main had changed since as
    this branch's own (pull requests #109 and #280, neither touched by the branch)."""
    f = run(['git', 'fetch', '-q', 'origin', '+refs/heads/main:refs/remotes/origin/main'], check=False, timeout=180)
    if f.returncode:
        return 'warning: origin/main could not be fetched (%s); main is checked again on the next push' % f.stderr.strip()[-200:]
    if run(['git', 'merge-base', '--is-ancestor', 'origin/main', 'HEAD'], check=False).returncode == 0:
        return ''
    behind = run(['git', 'log', '--oneline', 'HEAD..origin/main'], check=False).stdout.strip().split('\n')
    files = shared(run(['git', 'diff', '--name-only', 'HEAD...origin/main'], check=False).stdout.split())
    sys.exit('refused: main has %d commit(s) this branch doesn\'t (gate E339). Merge it first, before any other work:\n'
             '  git merge origin/main\nthen read what it changed in the shared rules and tools%s' % (
                 len(behind), (':\n  ' + '\n  '.join(files)) if files else ' (none this time)'))


def pull_files(owner, repo, num):
    """The files an open pull request changes, or None when they can't be read. Pages are fetched by number:
    `gh api --paginate` follows GitHub's next-page links, which name the repository by its numeric id, and the session
    proxy refuses those (2026-11-04: pull requests 199 and 200, over 100 files each, blinded the whole check)."""
    files = []
    for page in range(1, 31):  # GitHub lists at most 3000 files for a pull request
        f = run(['gh', 'api', 'repos/%s/%s/pulls/%s/files?per_page=100&page=%d' % (owner, repo, num, page),
                 '--jq', '.[].filename'], check=False)
        if f.returncode:
            return None
        got = f.stdout.split()
        files += got
        if len(got) < 100:
            break
    return files


def open_pulls():
    """{number: (branch, files)} for every open pull request, or None when the list can't be read. A pull request whose
    files can't be read has files None, and the gate names it rather than going blind to the others."""
    owner, repo = owner_repo()
    r = run(['gh', 'api', 'repos/%s/%s/pulls?state=open&per_page=100' % (owner, repo), '--jq',
             '.[] | (.number|tostring) + " " + .head.ref'], check=False)
    if r.returncode:
        return None
    out = {}
    for line in r.stdout.strip().split('\n'):
        if not line.strip():
            continue
        num, branch = line.split(' ', 1)
        out[int(num)] = (branch, pull_files(owner, repo, num))
    return out


def integration_gate(a, extra_paths=()):
    """Main merged, a pull request for the branch, and no shared file changed beside another lane's open change."""
    notes = []
    w = main_gate()
    if w:
        notes.append(w)
    branch = run(['git', 'rev-parse', '--abbrev-ref', 'HEAD']).stdout.strip()
    pulls = open_pulls()
    if pulls is None:
        notes.append('warning: the open pull requests could not be read; their overlap and this branch\'s own pull request '
                     'are checked again on the next push')
        return notes
    mine_open = [n for n, (b, _) in pulls.items() if b == branch]
    if not mine_open and not a.pr:
        sys.exit('refused: %s has no open pull request (gate E339). A lane\'s pull request is how its shared changes reach '
                 'main and the other lanes: push with --pr "TITLE" --pr-body FILE.' % branch)
    changed = run(['git', 'diff', '--name-only', 'origin/main...HEAD'], check=False).stdout.split()
    changed += run(['git', 'diff', '--name-only', 'HEAD'], check=False).stdout.split() + list(extra_paths)
    others = {n: v for n, v in pulls.items() if v[0] != branch and v[1] is not None}
    unread = sorted(n for n, v in pulls.items() if v[0] != branch and v[1] is None)
    if unread and shared(changed):
        notes.append('warning: the files of open pull request(s) %s could not be read, so their overlap with this push\'s '
                     'shared files is checked again on the next push' % ', '.join('#%d' % n for n in unread))
    both = overlaps(changed, others)
    # the reason names each pull request it answers for: a reason written for #280 said nothing about #285, which
    # opened an hour later on the same file, and the push went through on it (2026-11-04)
    named = set(int(n) for n in re.findall(r'#(\d+)', a.overlap_ok or ''))
    missing = [n for n in both if n not in named]
    if missing:
        sys.exit('refused: other open pull requests change the same shared files (gate E339). Read each one\'s change, build '
                 'on it rather than beside it, then push with --overlap-ok "how this builds on theirs", naming each one '
                 '(#N) it answers for%s:\n  ' % (' (not named yet: %s)' % ', '.join('#%d' % n for n in missing)
                                                  if a.overlap_ok else '') +
                 '\n  '.join('#%d (%s): %s' % (n, others[n][0], ', '.join(f)) for n, f in both.items() if n in missing))
    if both:
        notes.append('shared files also changed by open pull requests %s: %s' % (
            ', '.join('#%d' % n for n in both), a.overlap_ok))
    return notes


def parser():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('subject')
    ap.add_argument('--article', default='inner-child-therapy')
    # 2026-10-23: with nargs='*' alone, a second --add replaced the first, so "--add TOOL --add TEST" committed the test
    # without the tool it tests; each --add now adds to the list
    ap.add_argument('--add', nargs='*', action='extend', default=[], help='more paths to stage (tools, tests, docs)')
    ap.add_argument('--pr', help='open a pull request with this title when none is open for the branch')
    ap.add_argument('--pr-body', help='the pull request body (a file)')
    ap.add_argument('--unread-ok', help='push although the comparison gate fails, and say why in the commit message')
    ap.add_argument('--overlap-ok', help='another open pull request changes a shared file this one does: say how this '
                                          'builds on theirs (gate E339)')
    ap.add_argument('--merge', action='store_true',
                    help='merge the pull request into main once its checks pass: required when the branch changes shared '
                         'rules or tools, so every lane has them at its next turn (Joel, 2026-11-05)')
    ap.add_argument('--no-merge', help='push a branch with shared changes without merging it: why it must wait')
    ap.add_argument('--boundary', help='what ends the turn with this turn\'s checks still below Human High: the card he '
                                        'answers next, the budget spent, a gate, or "mid-turn save" (lesson '
                                        'bad-trips-2026-11-14b)')
    ap.add_argument('--no-page', help='push a questions page with new choices about the article\'s text although no '
                    'marking page goes out with it, and say why (lesson bad-trips-2026-12-06l)')
    ap.add_argument('--links-ok', help='push although a changed page has a Pangram link no check on record returned, and '
                                        'say why in the commit message (lesson bad-trips-2026-12-06d)')
    ap.add_argument('--mailbox', metavar='TURN',
                    help='the turn\'s first clock reading ("2026-11-01 22:27", UTC): its mailbox check must be on record '
                         '(tools/humanization/lane_mailbox.py record); required')
    return ap


def mailbox_gate(turn):
    """Stop unless this turn's mailbox check is recorded and complete (tools/humanization/lane_mailbox.py)."""
    sys.path.insert(0, str(REPO / 'tools' / 'humanization'))
    import lane_mailbox as mb
    if not turn:
        sys.exit('refused: --mailbox "<the turn\'s first clock reading, UTC>" is required. Check the mailbox first '
                 '(AGENTS.md, "Suggested fixes from other projects": the lane in universal-dev-architecture, issues, pull '
                 'requests, comments and reviews here, edits others made to the handoff notes and questions pages, and the '
                 'runtime\'s queued messages), record it with tools/humanization/lane_mailbox.py record, then push again.')
    try:
        probs = mb.check(turn)
    except ValueError as e:
        sys.exit('refused: %s' % e)
    if probs:
        sys.exit('refused: the mailbox check of this turn is not complete:\n  ' + '\n  '.join(probs))


def shared_changes():
    """The shared files this branch changes against origin/main (fetched by main_gate)."""
    return shared(run(['git', 'diff', '--name-only', 'origin/main...HEAD'], check=False).stdout.split())


ROBOT = '.github/workflows/lane-automerge.yml'
GATE_DOC = 'docs/HUMANIZATION-GATE.md'


def new_duplicate_lessons(branch_text, main_text):
    """Lesson numbers that the branch's gate uses twice and main's doesn't: two lanes took the same next number in the
    same hour (2026-11-06: the neuro lane's E374 and the gut lane's, which became E378, and then E379 when the bad trips
    lane gave out E378 first). Older shared numbers, already cited with their lane, stay as they are."""
    def dups(text):
        nums = re.findall(r'^- \*\*E(\d+)\. ', text or '', re.M)
        return {n for n in nums if nums.count(n) > 1}, nums
    mine, nums = dups(branch_text)
    old, _ = dups(main_text)
    return sorted(mine - old, key=int), max(map(int, nums)) + 1 if nums else None


LESSONS_DIR = 'docs/lessons'


def lesson_texts(ref=None):
    """The gate and every lesson file (gut-2026-11-06d: from 2026-11-06 a lane's lessons from one message of Joel's go
    in a file of their own, docs/lessons/<date>-<HHMM>-<lane>.md), as one text: from the working tree, or at REF."""
    if ref is None:
        files = [REPO / GATE_DOC] + sorted((REPO / LESSONS_DIR).glob('*.md'))
        return '\n'.join(f.read_text(encoding='utf-8') for f in files if f.exists())
    names = run(['git', 'ls-tree', '--name-only', ref, LESSONS_DIR + '/'], check=False).stdout.split()
    return '\n'.join(run(['git', 'show', '%s:%s' % (ref, n)], check=False).stdout
                     for n in [GATE_DOC] + sorted(x for x in names if x.endswith('.md')))


def next_lesson_id(lane, date, text):
    """The next free name for a lesson of LANE written on DATE (YYYY-MM-DD): <lane>-<date><letter>, a to z, after the
    names TEXT already has (gut-2026-11-06d). Named lessons can't collide between lanes, so none is renumbered."""
    stem = '%s-%s' % (lane, date)
    used = set(re.findall(r'\*\*%s([a-z])\. ' % re.escape(stem), text or ''))
    for c in 'abcdefghijklmnopqrstuvwxyz':
        if c not in used:
            return stem + c
    sys.exit('%s has 26 lessons already: start the next with %s-<a later date>' % (stem, lane))


def lesson_numbers_gate():
    """Refuse a push whose gate or lesson files give a new lesson a number main already gave another (gate E379)."""
    new, nxt = new_duplicate_lessons(lesson_texts(), lesson_texts('origin/main'))
    if new:
        sys.exit('refused: two lessons are numbered %s. Main gave the number out first: name yours instead, in a file of '
                 'its own (%s/README.md; `lane_push.py --lesson-id <lane>`), in every file that cites it (gates E379 and '
                 'gut-2026-11-06d).' % (', '.join('E' + n for n in new), LESSONS_DIR))


def robot_on_main():
    """Whether main has the lane auto-merge workflow (gate E379), which merges a lane's pull request once its checks
    pass and it has no conflicts."""
    return run(['git', 'cat-file', '-e', 'origin/main:' + ROBOT], check=False).returncode == 0


REFUSED_MERGE = re.compile(r'permission|refus|denied|not allowed|classifier|without review|auto mode', re.I)


def merge_gate(a, pending, robot=None):
    """Refuse a push of shared changes that says neither --merge nor --no-merge (Joel, 2026-11-05: "make sure you merge
    lessons with main branch so everyone is sharing always"), unless main has the lane auto-merge workflow, which merges
    the pull request itself once its checks pass (gate E379; Joel, 2026-11-06: every lane's pull request merges
    itself)."""
    if robot is None:
        robot = robot_on_main()
    if pending and not (a.merge or a.no_merge) and robot:
        return
    if pending and not (a.merge or a.no_merge):
        sys.exit('refused: this branch changes shared rules or tools (%s), and lessons go to main the turn they are made '
                 '(Joel, 2026-11-05 15:15 UTC: "make sure you merge lessons with main branch so everyone is sharing '
                 'always"). Push again with --merge, or with --no-merge "why it must wait".' % ', '.join(pending[:6]))
    if a.merge and a.no_merge:
        sys.exit('refused: --merge and --no-merge together')
    if a.no_merge and robot and REFUSED_MERGE.search(a.no_merge):
        sys.exit('refused: --no-merge labels the pull request "hold", so the lane auto-merge workflow leaves it for Joel; a '
                 'merge this session was not allowed to make is no reason to hold it (lesson bad-trips-2026-11-14a; Joel, '
                 '2026-11-14 22:08 UTC, after merging a pull request held that way: "i merged, and that should happen '
                 'automatically"). Push again with neither --merge nor --no-merge: the workflow merges it once its checks '
                 'pass and it has no conflicts (E379). --no-merge is for a change that must wait: failing tests, or his '
                 'decision.')


BUDGET = 6   # tests per paragraph, docs/PANGRAM-PRODUCTION-BUDGET-20261020.md


def open_work(ledger, since):
    """Lineages checked this turn (predictions from SINCE, the turn's mailbox time) whose last result reads below Human
    High in some window: [(lineage, tries, last verdict and windows)]. Lesson bad-trips-2026-11-14b: the turn goes on
    while one has a next step that is safe and mine (another try after a diagnosis, or his teaching card once the tries
    are spent), and ends only at a boundary it names."""
    path = pathlib.Path(ledger)
    if not path.exists() or not since:
        return []
    since = since.strip().replace(' ', 'T')
    recs = [json.loads(x) for x in path.read_text(encoding='utf-8').splitlines() if x.strip()]
    voided = {r.get('prediction') for r in recs if r.get('type') == 'void'}
    results = {}
    for r in recs:
        if r.get('type') == 'result':
            results[r.get('prediction')] = r
    lines = {}
    for r in recs:
        if r.get('type') != 'prediction' or r.get('id') in voided:
            continue
        lines.setdefault(r.get('lineage'), []).append(r)
    out = []
    for lin, preds in lines.items():
        if not any(str(p.get('at', '')) >= since for p in preds):
            continue
        done = [p for p in preds if p.get('id') in results]
        if not done:
            continue
        last = results[done[-1]['id']]
        ws = [w for w in last.get('windows') or [] if isinstance(w, dict)]
        # a window's label is "Human" from the web app's reader and "Human Written" from the API (pangram_api.py), as the
        # ledger's own checks allow (startswith); turn 63's two High checks through the API were counted open
        if ws and all(str(w.get('label') or '').startswith('Human') and w.get('confidence') == 'High' for w in ws):
            continue
        shown = '%s (%s)' % (last.get('headline') or last.get('verdict'),
                             ', '.join('%s %s' % (w.get('label'), w.get('confidence')) for w in ws))
        out.append((lin, len(preds), shown))
    return out


LINKS_REFUSE_FROM = '2026-12-08'   # until this UTC day the links gate only warns (Joel, 2026-12-06: "3. yes")


def links_check(ledger, files, links_ok=None, today=None):
    """What the links gate does with these files: ('pass', ''), ('warn', text), ('ok', text) when --links-ok says why,
    or ('refuse', text). A Pangram history link counts when a check on record returned it
    (tools/humanization/pangram_links_real.py: the article's ledger, its RESULTS-*.json, his own messages and answers)."""
    import contextlib, io
    import pangram_links_real
    files = [str(f) for f in files]
    if not files or not pathlib.Path(ledger).exists():
        return 'pass', ''
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        bad = pangram_links_real.main(['--ledger', str(ledger)] + files)
    if not bad:
        return 'pass', ''
    text = buf.getvalue().strip()
    if links_ok:
        return 'ok', text
    today = today or time.strftime('%Y-%m-%d', time.gmtime())
    return ('warn' if today < LINKS_REFUSE_FROM else 'refuse'), text


def changed_pages(article):
    """The Markdown pages this push changes against main, in the article's folder and docs/lessons/: the pages he reads."""
    names = set(run(['git', 'diff', '--name-only', 'origin/main'], check=False).stdout.split('\n'))
    names |= set(run(['git', 'ls-files', '--others', '--exclude-standard'], check=False).stdout.split('\n'))
    return sorted(REPO / n for n in names if n.endswith('.md') and (REPO / n).is_file()
                  and (n.startswith('articles/%s/' % article) or n.startswith('docs/lessons/')))


def links_gate(a):
    """Every Pangram link on a page this push changes is one a check returned (lesson bad-trips-2026-12-06d; Joel,
    2026-12-06 15:24 local, to "Should every lane's push check its Pangram links? ... I recommend yes, with one turn where
    it only warns": "3. yes"). In turn 94 this lane completed shortened ids from memory and sent him eleven links that
    opened no check. Returns a line for the commit message when --links-ok passes one."""
    if not a.article:
        return ''
    ledger = REPO / 'articles' / a.article / 'humanize' / 'pangram-ledger.jsonl'
    what, text = links_check(ledger, changed_pages(a.article), a.links_ok)
    if what == 'pass':
        return ''
    if what == 'ok':
        print('PANGRAM LINKS not on record, pushed with --links-ok: %s\n%s' % (a.links_ok, text))
        return 'Pangram links not on record, pushed anyway: ' + a.links_ok
    if what == 'warn':
        print('PANGRAM LINKS (a warning until %s, a refusal from then): a page this push changes has a link no check on '
              'record returned. Fix each from the result it names, never from memory:\n%s' % (LINKS_REFUSE_FROM, text))
        return ''
    sys.exit('refused: a page this push changes has a Pangram link no check on record returned (lesson '
             'bad-trips-2026-12-06d). Copy each link from the result it names (the ledger or a RESULTS-*.json), never from '
             'memory:\n%s\nA link that is real but not in this article\'s records (his own check, another lane\'s) passes '
             'with --links-ok "where it comes from".' % text)


CHOICE = re.compile(r'\*\*\d+[a-z]\*\*|^\s*- [a-z]\) \S')   # "**12a** cut it; **12b** keep it", or a "- a) Yes" line:
# a lettered choice on a questions page. The second form is the one render_questions.py lays out ("**🟣 85. Title**" and
# "- a) ..." under it); the gate missed it until 2026-12-07 (lesson neuro-2026-12-07b; Joel, 2026-12-07 21:32 UTC: "i
# also don't know why you aren't showing me the cards in context of the whole article").


def page_check(article, added_lines, changed_names, no_page=None):
    """('pass'|'ok'|'refuse', text). A question to him about the article's text goes out on a marking page, the whole
    article with the card where the words are, the same turn (rule R-marking-page; gate E265). The bad trips lane put 16
    such questions on OWNER-QUESTIONS.md as numbered items with lettered choices from turn 74 to turn 107 and built no
    page; Joel, 2026-12-06 23:15 local: "can you give me cards like you used to in context? what happened to that rule?"
    and "pls show me things in context as before" (lesson bad-trips-2026-12-06l). ADDED_LINES are the lines this push
    adds to the article's OWNER-QUESTIONS.md; CHANGED_NAMES the repository paths it changes or adds."""
    asked = [l.strip() for l in added_lines if CHOICE.search(l)]
    if not asked:
        return 'pass', ''
    # the round's page: review/rN/REVIEW-RN.* (the bad trips lane), or a REVIEW-*.{md,html,json} anywhere in the
    # article's folder (the neuro lane builds its pages in its fix rounds, e.g. humanize/fix-20261108/dmso/REVIEW-X1113A)
    page = re.compile(r'^articles/%s/(?:.+/)?REVIEW-[A-Z0-9-]+\.(md|html|json)$' % re.escape(article))
    if any(page.match(n) for n in changed_names):
        return 'pass', ''
    text = '\n'.join('  ' + l[:160] for l in asked[:6])
    if no_page and len(no_page.split()) >= 4:
        return 'ok', text
    return 'refuse', text


def page_gate(a):
    """Refuse a push whose questions page gains choices about the article's text with no marking page beside it."""
    if not a.article:
        return ''
    # wherever the lane keeps its questions page: articles/X/OWNER-QUESTIONS.md, or one folder down (the neuro, nibbana,
    # inner signal and communities lanes); the gate read only the first and missed the neuro lane's 80 to 87
    qs = [str(f.relative_to(REPO)) for f in sorted((REPO / 'articles' / a.article).glob('**/OWNER-QUESTIONS.md'))
          if len(f.relative_to(REPO / 'articles' / a.article).parts) <= 3]
    diff = run(['git', 'diff', 'origin/main', '--'] + (qs or ['articles/%s/OWNER-QUESTIONS.md' % a.article]),
               check=False).stdout.split('\n')
    added = [l[1:] for l in diff if l.startswith('+') and not l.startswith('+++')]
    names = set(run(['git', 'diff', '--name-only', 'origin/main'], check=False).stdout.split('\n'))
    names |= set(run(['git', 'ls-files', '--others', '--exclude-standard'], check=False).stdout.split('\n'))
    what, text = page_check(a.article, added, names, a.no_page)
    if what == 'pass':
        return ''
    if what == 'ok':
        print('QUESTIONS with no marking page, pushed with --no-page: %s\n%s' % (a.no_page, text))
        return 'Questions with no marking page, pushed anyway: ' + a.no_page
    sys.exit('refused: this push adds choices about the article\'s text to his questions page and no marking page goes '
             'out with it (lesson bad-trips-2026-12-06l; Joel: "pls show me things in context as before"):\n%s\nBuild '
             'the round\'s page (articles/%s/review/rN/, the whole article with each card where its words are), publish '
             'it, and push again. A question that is not about the article\'s text passes with --no-page "why".'
             % (text, a.article))


def boundary_gate(a):
    """Refuse a push that ends a turn with this turn's checks below Human High unless --boundary says what ends it."""
    if not a.article:
        return
    left = open_work(REPO / 'articles' / a.article / 'humanize' / 'pangram-ledger.jsonl', a.mailbox)
    if not left or a.boundary:
        if left:
            print('open at this push (lesson bad-trips-2026-11-14b): %s; boundary: %s' % (
                '; '.join('%s, try %d of %d, %s' % (l, n, BUDGET, w) for l, n, w in left), a.boundary))
        return
    sys.exit('refused: this turn checked texts that still read below Human High:\n  ' + '\n  '.join(
        '%s: try %d of %d, last %s' % (l, n, BUDGET, w) for l, n, w in left) + '\n'
        'The turn goes on while a next step is safe and yours: another try after a named diagnosis, or, once the tries are '
        'spent or the next has nothing new to try, the paragraph on his marking page as a teaching card with your best '
        'tested tries (lesson bad-trips-2026-11-14b; Joel, 2026-11-14 22:08 UTC: "didn\'t understand why you gave me no '
        'cards and quit working tho"; lesson bad-trips-2026-11-06b). Push again with --boundary "what ends the turn '
        'here" naming it: the card he answers next (its round), the budget spent, a gate, or "mid-turn save" when the '
        'work goes on after this push.')


def merge_now(wait=600):
    """Merge the branch's open pull request into main once the check runs on the pushed commit have all finished
    green. Returns what happened."""
    branch = run(['git', 'rev-parse', '--abbrev-ref', 'HEAD']).stdout.strip()
    head = run(['git', 'rev-parse', 'HEAD']).stdout.strip()
    owner, repo = owner_repo()
    num = run(['gh', 'api', 'repos/%s/%s/pulls?state=open&head=%s:%s' % (owner, repo, owner, branch),
               '--jq', '.[0].number // empty'], check=False).stdout.strip()
    if not num:
        return 'NOT MERGED: no open pull request for %s (open one with --pr)' % branch
    start = time.time()
    end = start + wait
    runs, dispatched = [], False
    while time.time() < end:
        if not runs and not dispatched and time.time() - start > 300:
            # GitHub sometimes never starts the pull_request run for a push (the Substack system lane, 2026-12-02: no
            # run for three pushes to pull request 620 in an hour, while other lanes' runs went). Content integrity
            # also runs on workflow_dispatch; its run on the same commit is a check this wait reads, so start it once.
            d = run(['gh', 'api', '-X', 'POST', 'repos/%s/%s/actions/workflows/content-integrity.yml/dispatches' % (owner, repo),
                     '-f', 'ref=' + branch], check=False)
            dispatched = True
            print('no check had started on %s after 5 minutes: started Content integrity by hand (%s)' % (
                head[:8], 'ok' if not d.returncode else (d.stderr or d.stdout).strip()[-120:]))
        r = run(['gh', 'api', 'repos/%s/%s/commits/%s/check-runs' % (owner, repo, head), '--jq',
                 '.check_runs[] | .name + "\t" + .status + "\t" + (.conclusion // "")'], check=False)
        # pad each row to three fields: stripping the output drops the last row's empty conclusion (2026-12-02)
        runs = [(x.split('\t') + ['', ''])[:3] for x in r.stdout.strip().split('\n') if x.strip()]
        if runs and all(x[1] == 'completed' for x in runs):
            break
        time.sleep(15)
    bad = [x for x in runs if x[1] != 'completed' or x[2] not in ('success', 'neutral', 'skipped')]
    if not runs:
        return 'NOT MERGED: no checks ran on %s within %ds; merge it once they have: pull request %s' % (head[:8], wait, num)
    if bad:
        return 'NOT MERGED: checks not green on %s (%s): pull request %s waits' % (
            head[:8], '; '.join('%s %s %s' % tuple(x[:3]) for x in bad), num)
    r = run(['gh', 'api', '-X', 'PUT', 'repos/%s/%s/pulls/%s/merge' % (owner, repo, num), '-f', 'merge_method=merge',
             '-f', 'sha=' + head, '--jq', '.sha'], check=False)
    if r.returncode:
        return 'NOT MERGED: GitHub refused the merge of pull request %s: %s' % (num, (r.stderr or r.stdout).strip()[-300:])
    return 'merged pull request %s into main (%s): every lane takes it at its next merge of main' % (num, r.stdout.strip()[:12])


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if argv[:1] == ['--lesson-id']:
        # the next free lesson name for a lane, today (UTC), from the working tree and main (gut-2026-11-06d)
        if len(argv) != 2:
            sys.exit('usage: lane_push.py --lesson-id <lane>')
        run(['git', 'fetch', '-q', 'origin', '+refs/heads/main:refs/remotes/origin/main'], check=False, timeout=180)
        today = time.strftime('%Y-%m-%d', time.gmtime())
        print(next_lesson_id(argv[1], today, lesson_texts() + '\n' + lesson_texts('origin/main')))
        return 0
    ap = parser()
    a = ap.parse_args(argv)
    if a.pr and not a.pr_body:
        ap.error('--pr needs --pr-body')
    sys.path.insert(0, str(REPO / 'tools' / 'humanization'))
    import lane_mailbox as mb
    own = mb.lane_record()          # the lane's own mailbox file (state/mailbox/<branch>.json), so lanes don't conflict
    moved = mb.settle()             # and the shared history file exactly as main has it (Joel, 2026-11-04 14:28 UTC)
    if moved:
        print('mailbox: %s moved from state/MAILBOX.json to %s' % (', '.join(moved), own.relative_to(REPO)))
    paths = ['articles/%s' % a.article, 'articles/INDEX.json', 'state/MAILBOX.json'] + \
        ([str(own.relative_to(REPO))] if own != mb.LEGACY and own.exists() else []) + a.add
    mailbox_gate(a.mailbox)
    for line in [install_hook()] + integration_gate(a, a.add):
        if line:
            print(line)
    pending = sorted(set(shared_changes()) | set(shared(a.add)))
    merge_gate(a, pending)
    boundary_gate(a)
    lesson_numbers_gate()
    links_note = links_gate(a)
    page_note = page_gate(a)
    note = compare_gate(a.article, a.unread_ok)
    if links_note:
        note = ((note + '\n\n') if note else '') + links_note
    if page_note:
        note = ((note + '\n\n') if note else '') + page_note
    if pending and a.no_merge:
        note = ((note + '\n\n') if note else '') + 'Shared changes not merged into main this turn: ' + a.no_merge
    register(a.article)
    made = commit(a.subject, paths, note)
    gone = prune(a.article)
    fixed = commit('INDEX hash', paths)
    preflight()
    os.environ['LANE_PUSH'] = '1'   # the pre-push hook refuses a lane's push that doesn't come through here (E339)
    r = run(['git', 'push', '-q', 'origin', 'HEAD'], timeout=600)
    head = run(['git', 'rev-parse', 'HEAD']).stdout.strip()
    print('pushed %s (%s%s%s)' % (head, 'committed' if made else 'nothing new to commit',
                                   ', %d gone from the index' % gone if gone else '', ', index hash commit' if fixed else ''))
    if r.stderr.strip():
        print(r.stderr.strip()[-1500:])
    for line in built_on_lines(a.article):
        print('BUILT ON: ' + line)
    try:   # passages other posts take from the ones this push changed (articles/DEPENDS.json; a notice, never a refusal)
        import depends
        for line in depends.notice_lines(base='origin/main'):
            print('DEPENDS: ' + line)
    except Exception as e:   # the notice must never stop a push
        print('DEPENDS: not read (%s)' % str(e)[:200])
    try:   # links inside a post to its own sections that still load the page again (toc-2026-11-25c; a notice only)
        import section_links
        for line in section_links.notice_lines('.'):
            print('SECTION LINKS: ' + line)
    except Exception as e:
        print('SECTION LINKS: not read (%s)' % str(e)[:200])
    if a.pr:
        print('pull request', pull_request(a.pr, a.pr_body))
    print(mergeable())
    if a.merge:
        print(merge_now())
    elif a.no_merge and robot_on_main():
        print(hold(a.no_merge))
    elif robot_on_main():
        print('the lane auto-merge workflow merges this pull request once its checks pass and it has no conflicts (E379)')
    elif pending:
        print('shared changes NOT merged into main: %s' % a.no_merge)
    return 0


def hold(why):
    """--no-merge with the lane auto-merge workflow on main: label the pull request "hold", so the workflow leaves it
    for Joel (gate E379), and say why on it."""
    branch = run(['git', 'rev-parse', '--abbrev-ref', 'HEAD']).stdout.strip()
    owner, repo = owner_repo()
    num = run(['gh', 'api', 'repos/%s/%s/pulls?state=open&head=%s:%s' % (owner, repo, owner, branch),
               '--jq', '.[0].number // empty'], check=False).stdout.strip()
    if not num:
        return 'NOT HELD: no open pull request for %s' % branch
    r = run(['gh', 'api', '-X', 'POST', 'repos/%s/%s/issues/%s/labels' % (owner, repo, num), '-f', 'labels[]=hold'],
            check=False)
    if r.returncode:
        return 'NOT HELD: GitHub refused the "hold" label on pull request %s: %s' % (num, (r.stderr or r.stdout).strip()[-300:])
    return 'pull request %s labelled "hold", so the lane auto-merge workflow leaves it: %s' % (num, why)


if __name__ == '__main__':
    sys.exit(main())
