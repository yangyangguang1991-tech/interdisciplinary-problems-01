"""Export one self-contained entry with its study programs and source material."""
import argparse
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import zipfile


def digest(data):
    return hashlib.sha256(data).hexdigest()


def manifest(files):
    lines = (digest(data) + "  " + name + "\n"
             for name, data in sorted(files.items()) if name != "SHA256SUMS")
    return "".join(lines).encode("ascii")


def contents(files, key, pdf=None):
    folder = "entries/" + key + "/"
    obj = json.loads(files[folder + "ENTRY.json"])
    if obj["id"] != key:
        raise ValueError("Entry identifier mismatch")
    study, = [n.rsplit("/", 1)[0] for n in files if n.endswith("/ARTICLE.json")
              and any(c["entry_id"] == key for c in json.loads(files[n])["contributions"])]
    entry = {n[len(folder):]: b for n, b in files.items() if n.startswith(folder)}
    programs = study + "/code/"
    entry.update({"replication/" + n[len(programs):]: b
                  for n, b in files.items() if n.startswith(programs)})
    for name in ("article.tex", "article.pdf", "references.bib", "CITATION.cff"):
        entry["study/" + name] = files[study + "/" + name]
    entry["study/README.md"] = (
        "# Companion study\n\nThe source and PDF include the definitions shared by "
        "related results. The [entry](../README.md) determines the precise scope of "
        "the claim. See the [programs and inputs](../replication/README.md) and "
        "[source bibliography](references.bib).\n").encode()
    links = "[Study PDF](study/article.pdf) / [Programs, inputs and expected output](replication/README.md)"
    if pdf is not None:
        entry["article.pdf"] = pdf
        links = "[Entry PDF](article.pdf) / " + links
    entry["README.md"] = entry["README.md"].replace(b"\n\n", b"\n\n" + links.encode() + b"\n\n", 1)
    entry["SHA256SUMS"] = manifest(entry)
    return entry


def archive(files, key, pdf=None, method=zipfile.ZIP_DEFLATED):
    stream = io.BytesIO()
    with zipfile.ZipFile(stream, "w", compression=method) as out:
        for name, data in sorted(contents(files, key, pdf).items()):
            path = PurePosixPath(key, name)
            if path.is_absolute() or ".." in path.parts:
                raise ValueError(name)
            info = zipfile.ZipInfo(path.as_posix())
            info.compress_type = method
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            out.writestr(info, data)
    return stream.getvalue()


def read_tree(root):
    files = {}
    for row in (root/"SHA256SUMS").read_text("ascii").splitlines():
        expected, name = row.split("  ", 1)
        item = (root/name).resolve()
        if not item.is_relative_to(root) or name in files:
            raise ValueError(name)
        data = item.read_bytes()
        if digest(data) != expected:
            raise ValueError("Digest mismatch for " + name)
        files[name] = data
    return files



def typeset(files, key):
    """Build the actual entry manuscript without reading another entry or study."""
    import subprocess
    import tempfile
    with tempfile.TemporaryDirectory(prefix="idp-paper-") as td:
        folder = Path(td)
        (folder/"article.tex").write_bytes(files["entries/"+key+"/article.tex"])
        command = ["pdflatex", "-no-shell-escape", "-interaction=nonstopmode",
                   "-halt-on-error", "article.tex"]
        for _ in range(2):
            result = subprocess.run(command, cwd=folder, stdout=subprocess.PIPE,
                                    stderr=subprocess.STDOUT, check=False)
            if result.returncode:
                raise RuntimeError(key + "\n" + result.stdout[-1800:].decode("utf8", "replace"))
        log = (folder/"article.log").read_bytes()
        if any(s in log for s in (b"Overfull", b"undefined references", b"Missing character:")):
            raise RuntimeError("Typesetting diagnostics for " + key)
        pdf = (folder/"article.pdf").read_bytes()
        if not pdf.startswith(b"%PDF-"):
            raise ValueError("PDF generation failed for " + key)
        return pdf


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("entries", nargs="+", help="Numbers from 1 to 466, full entry IDs or all")
    parser.add_argument("--out", type=Path, default=Path("exports"))
    parser.add_argument("--pdf", action="store_true",
                        help="Build and include the individual PDF with pdfLaTeX")
    args = parser.parse_args()
    files = read_tree(Path(__file__).resolve().parent)
    available = sorted(n.split("/")[1] for n in files if n.endswith("/ENTRY.json"))
    selected = available if args.entries == ["all"] else [
        f"PC-IDP-01-{int(k):03d}" if k.isdigit() else k for k in args.entries]
    if not set(selected).issubset(available) or len(set(selected)) != len(selected):
        parser.error("Unknown or duplicate entry")
    args.out.mkdir(parents=True, exist_ok=True)
    outputs = [args.out/(k+".zip") for k in selected]
    if any(f.exists() for f in outputs):
        parser.error("Output exists. Choose an empty directory with --out.")
    for key, path in zip(selected, outputs):
        pdf = typeset(files, key) if args.pdf else None
        data = archive(files, key, pdf)
        with path.open("xb") as out:
            out.write(data)
        print(key, digest(data))


if __name__ == "__main__":
    main()
