"""Rebuild the study finite checks in a temporary directory."""
import hashlib
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent


def capture(args, folder):
    p = subprocess.run(args, cwd=folder, check=True, stdout=subprocess.PIPE)
    return p.stdout.decode('utf8').replace('\r\n', '\n').strip()


def reference(stem):
    for suffix in ('.log', '.txt'):
        file = ROOT / (stem + suffix)
        if file.is_file():
            return file.read_text('utf8').strip()
    raise FileNotFoundError(stem)


def require(ok, label):
    if not ok:
        raise ValueError('Mismatch in '+label)
    print('OK', label, flush=True)


def main():
    if sys.version_info < (3, 10):
        raise SystemExit('Use Python 3.10 or later.')
    if sys.byteorder != 'little':
        raise SystemExit('C# digest expects a little-endian system.')
    shell = shutil.which('pwsh') or shutil.which('powershell.exe')
    if not shell:
        raise SystemExit('PowerShell with Add-Type is required for the C# step.')
    with tempfile.TemporaryDirectory(prefix='rc45-') as d:
        folder = Path(d)
        for stem, args in (('corners45', []), ('gen45', ['14', 'rows.txt']),
                           ('core-counts', ['rows.txt', 'sample.txt'])):
            out = capture([sys.executable, '-B', '-I', '-X', 'utf8',
                           str(ROOT / (stem+'.py')), *args], folder)
            require(out == reference(stem), stem)
        rows = (folder/'rows.txt').read_bytes()
        require(rows == (ROOT/'all45.txt').read_bytes(), 'all rows')
        print('rows sha256', hashlib.sha256(rows).hexdigest(), flush=True)
        shutil.copyfile(ROOT / 'Colors45.cs', folder / 'Colors45.cs')
        command = ("$ErrorActionPreference='Stop'; "
                   "Add-Type -Path (Resolve-Path 'Colors45.cs').Path; "
                   "[Colors45]::Run((Resolve-Path 'rows.txt').Path,0,1); "
                   "[Colors45]::Run((Resolve-Path 'sample.txt').Path,0,1)")
        out = capture([shell, '-NoProfile', '-NonInteractive', '-Command', command], folder)
        full, check = out.split('\ngraphs 62 tasks 62 ', 1)
        require(full == reference('Colors45'), 'all C# tests')
        require(check.split()[-1] == reference('core-counts').split()[-1], '62 Python vs C# cases')
        print(full)
        print('Finished finite checks only.')


if __name__ == '__main__':
    main()
