"""Check archived Git blobs without depending on checkout line endings."""
import hashlib
import re
import subprocess
from pathlib import Path

root = Path(__file__).resolve().parents[2]
for batch in ('joint-c049f1f', 'joint-a9a1a49'):
    folder = 'records/sprint-1/' + batch + '/'
    def blob(name):
        return subprocess.check_output(['git', 'show', 'HEAD:' + folder + name], cwd=root)
    lines = blob('SHA256SUMS.txt').decode().splitlines()
    if not lines:
        raise SystemExit('Empty manifest: ' + batch)
    for line in lines:
        expected, name = line.split('  ', 1)
        if hashlib.sha256(blob(name)).hexdigest() != expected:
            raise SystemExit('Mismatch: ' + name)
    print(batch, len(lines), 'OK')
for file in Path(__file__).resolve().parent.glob('*.md'):
    for link in re.findall(r'\]\(([^)]+)\)', file.read_text(encoding='utf-8')):
        if '://' not in link and not (file.parent / link.split('#')[0]).exists():
            raise SystemExit(f'Missing: {file.name} -> {link}')
print('Links OK')
