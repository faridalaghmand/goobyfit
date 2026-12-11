"""Normalize Windows ZIP permissions after extraction on shared Linux hosting."""
from pathlib import Path
import os

root = Path(__file__).resolve().parent
if os.name != 'posix':
    raise SystemExit('This preparation step is only needed on Linux hosting.')

files = [p for p in root.iterdir() if p.is_file() and p.suffix in {'.py', '.md', '.txt'}]
for folder in ('static', 'templates', 'tests'):
    base = root / folder
    if not base.is_dir() or base.is_symlink():
        continue
    base.chmod(0o755)
    for path in base.rglob('*'):
        if path.is_symlink() or not path.resolve().is_relative_to(root):
            continue
        path.chmod(0o755 if path.is_dir() else 0o644)
for path in files:
    if not path.is_symlink():
        path.chmod(0o644)
print('Application files: 0644; application asset directories: 0755.')
