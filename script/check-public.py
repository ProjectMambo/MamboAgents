#!/usr/bin/env python3
"""Check the explicit public tree and Git objects without displaying content."""
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
PATTERNS = [
    r"/(?:home|Users)/[\w.-]+/",
    r"[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}",
    r"(?:gh[pousr]_|github_pat_)[A-Za-z0-9_]{20,}",
    r"(?:sk|xox[baprs])-[-A-Za-z0-9_]{20,}",
    r"-----BEGIN (?:RSA |OPENSSH |EC )?PRIVATE KEY-----",
    r"discord(?:app)?\.com/api/webhooks/",
    r"(?<!\d)\d{17,20}(?!\d)",
    r"(?:orca_session_id|ctx|task)_[A-Za-z0-9]{10,}",
]
FORBIDDEN = re.compile('|'.join(PATTERNS), re.IGNORECASE)


def git(*args):
    return subprocess.check_output(['git', '-C', str(ROOT), *args])


def scan(label, data):
    if FORBIDDEN.search(data.decode('utf-8', errors='replace')):
        raise ValueError(f'private pattern detected in {label}')


def allowed_path(name, allowed):
    if name not in allowed:
        raise ValueError(f'file outside public allowlist: {name}')


def self_test():
    for sample in ['/home/' + 'example/private/', 'a'*8+'-'+'b'*4+'-'+'c'*4+'-'+'d'*4+'-'+'e'*12,
                   'gh'+'p_'+'a'*30, 'discord.com/api/'+'webhooks/example', '1'*18]:
        assert FORBIDDEN.search(sample), 'missed private-pattern fixture'
    assert not FORBIDDEN.search('ProjectMambo/MamboAgents templates/Worker.md')
    try:
        allowed_path('runtime.json', {'README.md'})
    except ValueError:
        pass
    else:
        raise AssertionError('allowlist did not reject fixture')
    print('Public checker self-test passed')


def check():
    entries = (ROOT/'PUBLIC-FILES.txt').read_text().splitlines()
    allowed = set(entries)
    if len(entries) != len(allowed) or entries != sorted(allowed):
        raise ValueError('allowlist must be sorted and unique')
    actual = set()
    for path in ROOT.rglob('*'):
        name = path.relative_to(ROOT).as_posix()
        if name == '.git' or name.startswith('.git/'):
            continue
        if path.is_symlink():
            raise ValueError(f'symlink is not public content: {name}')
        if path.is_file():
            actual.add(name)
            allowed_path(name, allowed)
            scan(name, path.read_bytes())
    if actual != allowed:
        raise ValueError('missing allowlisted files: '+', '.join(sorted(allowed-actual)))
    tracked = git('ls-files', '-z').decode().split('\0')[:-1]
    if set(tracked) != allowed:
        raise ValueError('index does not match public allowlist; stage only reviewed files')
    for name in tracked:
        scan('index:'+name, git('show', ':'+name))
    commits = git('rev-list', '--all').decode().splitlines()
    for revision in commits:
        tree = git('ls-tree', '-rz', revision).split(b'\0')
        for entry in filter(None, tree):
            metadata, name = entry.split(b'\t', 1)
            allowed_path(name.decode(), allowed)
            if metadata.split()[0] not in (b'100644', b'100755'):
                raise ValueError(f'non-regular history entry at {revision}')
    # Include unreachable local objects so an earlier discarded secret is visible.
    objects = git('cat-file', '--batch-all-objects', '--batch-check=%(objectname) %(objecttype)').decode().splitlines()
    checked = 0
    for item in objects:
        oid, kind = item.split()
        if kind in ('blob', 'commit', 'tag'):
            scan(f'{kind}:{oid}', git('cat-file', kind, oid))
            checked += 1
    print(f'Public check passed: {len(allowed)} files, {len(commits)} commits, {checked} content objects')


if __name__ == '__main__':
    try:
        if sys.argv[1:] == ['--self-test']:
            self_test()
        elif not sys.argv[1:]:
            check()
        else:
            raise ValueError('usage: python3 script/check-public.py [--self-test]')
    except (ValueError, subprocess.CalledProcessError) as error:
        print(f'Public check failed: {error}', file=sys.stderr)
        sys.exit(1)
