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
    for suffix in ('.log', '-output.txt', '.txt'):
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
    shell = shutil.which('pwsh') or shutil.which('powershell.exe')
    if not shell:
        raise SystemExit('PowerShell with Add-Type is required for the C# step.')
    with tempfile.TemporaryDirectory(prefix='rc46-') as d:
        folder = Path(d)
        for stem, args in (('flags46', []), ('cores46', ['data.txt']),
                           ('census46', ['data.txt'])):
            out = capture([sys.executable, '-B', '-I', '-X', 'utf8',
                           str(ROOT / (stem+'.py')), *args], folder)
            require(out == reference(stem), stem)
        rows = (folder/'data.txt').read_bytes()
        require(rows == (ROOT/'cores46.txt').read_bytes(), 'all internal cores')
        print('cores sha256', hashlib.sha256(rows).hexdigest(), flush=True)
        shutil.copyfile(ROOT / 'Colors46.cs', folder / 'Colors46.cs')
        command = ("$ErrorActionPreference='Stop'; "
                   "if ($PSVersionTable.PSVersion.Major -ge 7) { "
                   "Add-Type -Path (Resolve-Path 'Colors46.cs').Path -CompilerOptions '/optimize' "
                   "} else { Add-Type -Path (Resolve-Path 'Colors46.cs').Path }; "
                   "[Colors46]::Run((Resolve-Path 'data.txt').Path,6,$true)")
        out = capture([shell, '-NoProfile', '-NonInteractive', '-Command', command], folder)
        require(out == reference('Colors46'), 'both coefficient algorithms')
        print(out)
        print('Finished finite checks only.')


if __name__ == '__main__':
    main()
